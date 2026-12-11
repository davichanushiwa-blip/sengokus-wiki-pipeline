#!/usr/bin/env python3
"""封面產製工具（v3.2 版式）：讀 cover-v32-prompts.json 取 ImageGen prompt；
去水印 + 1280x720 + 標準 logo 程式合成 + WebP，直接寫入排程取用庫 covers/ready/。

用法：
  python3 gen_cover.py prompt <slug>        # 輸出該篇的 v3.2 ImageGen prompt
  python3 gen_cover.py prompts-all          # 匯出全部 v3.2 prompt 到 cover-prompts.txt
  python3 gen_cover.py finish <slug> <png>  # 後處理：去水印→1280x720→合成標準logo→covers/ready/<slug>.webp

注意：v2.0 的 cover-manifest.json / cover-scenes*.json 已 deprecated，
不再作為 prompt 來源，也不再回退舊模板（避免產出舊版式封面）。
"""
import json, sys, os
from PIL import Image, ImageFilter, ImageDraw

V32_PROMPTS = "cover-v32-prompts.json"
READY_DIR = "covers/ready"
# v3.2（2026-12-10）：版式鎖死三處變量（主標細字／中間人物／右側配圖），
# prompt 一律取自 cover-v32-prompts.json（由 cover-v32-casting.json 選角生成）。
# 舊版 v2.0 模板已移除，避免任何路徑再產出舊版式封面。
def get_prompt(slug):
    if not os.path.exists(V32_PROMPTS):
        sys.exit(f"[X] 找不到 {V32_PROMPTS}，無法產出 v3.2 封面。")
    data = json.load(open(V32_PROMPTS, encoding="utf-8"))
    prompt = (data.get(slug) or "").strip()
    if not prompt:
        sys.exit(
            f"[X] {slug} 尚無 v3.2 prompt。\n"
            f"    請先依 cover-style-v3-spec.md 選角（城郭→該城武將／合戰→該役武將／事件→該事件武將／"
            f"天下大事→群像），寫入 {V32_PROMPTS} 後重跑；不得回退舊模板。"
        )
    return prompt


def finish(slug, png_path):
    im = Image.open(png_path).convert("RGB")
    w, h = im.size
    # 1) 去水印：右下角邻域镜像覆盖 + 羽化（按原图比例定位）
    bx0, by0 = int(w * 0.684), int(h * 0.863)
    src = im.crop((bx0 - (w - bx0), by0, bx0, h)).transpose(Image.FLIP_LEFT_RIGHT)
    mask = Image.new("L", (w - bx0, h - by0), 255)
    d = ImageDraw.Draw(mask)
    for i in range(14):
        d.rectangle([i, i, mask.width - 1 - i, mask.height - 1 - i],
                    outline=int(255 * (i + 1) / 14))
    im.paste(src.filter(ImageFilter.GaussianBlur(0.5)), (bx0, by0), mask)
    # 2) 非等比压缩到 1280x720（保住三段文字不裁切）
    im = im.resize((1280, 720), Image.LANCZOS)
    # 3) 标准 logo 程序合成（覆盖 AI 画的 logo，保证 32 张像素级一致）
    os.makedirs(READY_DIR, exist_ok=True)
    tmp = f"{READY_DIR}/.tmp-{slug}.png"
    im.save(tmp)
    try:
        from compose_logo import compose
        out = f"{READY_DIR}/{slug}.webp"
        compose(tmp, out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    print(f"{out} | {os.path.getsize(out)} bytes | 已入 ready 取用庫")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prompt":
        print(get_prompt(sys.argv[2]))
    elif cmd == "prompts-all":
        data = json.load(open(V32_PROMPTS, encoding="utf-8"))
        lines = [f"### {s}\n{p}\n" for s, p in data.items()]
        open("cover-prompts.txt", "w", encoding="utf-8").write("\n".join(lines))
        print(f"cover-prompts.txt: {len(lines)} v3.2 prompts")
    elif cmd == "finish":
        finish(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
