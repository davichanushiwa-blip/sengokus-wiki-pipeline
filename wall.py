import sys, os
from PIL import Image, ImageDraw, ImageFont
slugs=sys.argv[2:]; out=sys.argv[1]
W,H=520,292
cols=2; rows=(len(slugs)+1)//2
sheet=Image.new('RGB',(W*cols, (H+18)*rows),(20,20,20))
d=ImageDraw.Draw(sheet)
for i,s in enumerate(slugs):
    im=Image.open(f'covers/ready/{s}.webp').resize((W,H),Image.LANCZOS)
    x=(i%cols)*W; y=(i//cols)*(H+18)
    sheet.paste(im,(x,y))
    d.text((x+6,y+H+3), s, fill=(255,220,120))
sheet.save(out, quality=92)
print(out, sheet.size)
