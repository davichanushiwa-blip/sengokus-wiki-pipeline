import os, glob, sys, subprocess
base='generated-images/v37'
slugs=sorted([d for d in os.listdir(base) if os.path.isdir(os.path.join(base,d))])
done=[]
for s in slugs:
    out=f'covers/ready/{s}.webp'
    if os.path.exists(out): continue
    pngs=sorted(glob.glob(f'{base}/{s}/*.png'))
    if not pngs: print('no png', s); continue
    subprocess.run(['python3','gen_cover.py','finish',s,pngs[-1]],check=True)
    done.append(s)
print('finished:',len(done), done)
