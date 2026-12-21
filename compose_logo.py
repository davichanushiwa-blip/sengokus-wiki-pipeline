#!/usr/bin/env python3
"""把標準白色透明 logo 合成到封面左上角，覆蓋 AI 畫的舊 logo。
用法: python3 compose_logo.py <封面webp> [--out 輸出檔]
logo 唯一來源: covers/final/LOGO-white-transparent.png
"""
import sys, os
from PIL import Image, ImageDraw
import numpy as np
import cv2

LOGO = 'covers/final/LOGO-white-transparent.png'

def build_logo(target_w):
    """載入 logo，去掉底部裝飾線，縮放到目標寬度，回傳 RGBA"""
    im = Image.open(LOGO).convert('RGBA')
    a = np.array(im)
    # 去掉底部橫線：找最後一個「有大量非透明像素」的行群組，裝飾線在文字下方、間隔一段空白
    alpha = a[...,3]
    row_has = (alpha > 40).sum(axis=1)
    active = np.where(row_has > 5)[0]
    # 分成連續區段
    segs=[]
    if len(active):
        s=active[0]; prev=active[0]
        for y in active[1:]:
            if y-prev>8:
                segs.append((s,prev)); s=y
            prev=y
        segs.append((s,prev))
    # 最後一段若是「細橫線」（高度很小且寬度很寬），剔除
    if len(segs)>=2:
        ls,le=segs[-1]
        lw=row_has[ls:le+1].max()
        if (le-ls)<=12 and lw > a.shape[1]*0.5:
            a=a[:ls,:,:]
            im=Image.fromarray(a,'RGBA')
    h=round(im.height*target_w/im.width)
    return im.resize((target_w,h),Image.LANCZOS)

def compose(cover_path, out_path=None, erase=None):
    cover=Image.open(cover_path).convert('RGB')
    W,H=cover.size
    arr=np.array(cover)

    # 舊 logo 區域（以 1280x720 為基準的比例）
    # 2026-12-10 二次擴充：AI 常把「戰國魂攻城團」畫成橫排寬版，右緣可達 0.34，
    # 故抹除區拉到 x 0.345／y 0.108；logo 尺寸仍固定 0.110 寬、位置 (0.020,0.018)，
    # 與既有封面像素級一致。主標自 y≈0.16 起，不受影響。
    ex0,ey0,ex1,ey1 = 0.018,0.004,0.345,0.108
    # 單張封面若 AI 把舊 logo 畫得更高／更寬（例如三人版 route-chugoku），
    # 可用 erase=(x0,y0,x1,y1) 覆蓋抹除區，不必改全域預設、不影響其他封面。
    if erase:
        ex0,ey0,ex1,ey1 = erase
    x0,y0 = int(W*0.020),int(H*0.018)
    tw = int(W*0.110)

    # 用 OpenCV inpaint 抹掉舊 logo 周圍（避免舊白字透出新 logo 透明處）
    bgr=cv2.cvtColor(arr,cv2.COLOR_RGB2BGR)
    mask=np.zeros((H,W),np.uint8)
    cv2.rectangle(mask,(int(W*ex0)-4,int(H*ey0)-4),(int(W*ex1)+4,int(H*ey1)+4),255,-1)
    cleaned=cv2.inpaint(bgr,mask,7,cv2.INPAINT_TELEA)
    base=Image.fromarray(cv2.cvtColor(cleaned,cv2.COLOR_BGR2RGB),'RGB').convert('RGBA')

    # 新 logo 固定尺寸，貼回原位
    logo=build_logo(tw)
    lx,ly=x0,y0
    base.alpha_composite(logo,(lx,ly))
    result=base.convert('RGB')

    out=out_path or cover_path
    # 若原地覆蓋 webp，先存臨時 png 再轉
    result.save(out,'WEBP',quality=92,method=6)
    print(f'合成完成: {out} ({W}x{H}), logo {logo.size} @ ({lx},{ly}), erase=({ex0},{ey0},{ex1},{ey1})')

if __name__=='__main__':
    if len(sys.argv)<2:
        print(__doc__); sys.exit(1)
    src=sys.argv[1]
    out=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else None
    erase=None
    if '--erase' in sys.argv:
        erase=tuple(float(x) for x in sys.argv[sys.argv.index('--erase')+1].split(','))
    compose(src,out,erase)
