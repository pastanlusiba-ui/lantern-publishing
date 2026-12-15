import sys,os; sys.path.insert(0,os.path.dirname(__file__))
import bl_render as R
from PIL import Image, ImageDraw
pages=R.book()
os.makedirs('/home/claude/blbuild/out',exist_ok=True)
tw=300; th=int(tw*R.PH/R.PW)
sheet=Image.new('RGB',(tw*4+50,(th+30)*7),(255,255,255))
# spreads: p1 alone right, then pairs (2,3),(4,5)...(22,23), 24 alone left
pos=[(None,1)]+[(p,p+1) for p in range(2,24,2)]+[(24,None)]
for i,(l,r) in enumerate(pos):
    row,col=divmod(i,2)
    for j,p in enumerate((l,r)):
        if p is None: continue
        sheet.paste(pages[p-1].resize((tw,th)),(col*(2*tw+30)+j*tw,row*(th+30)))
        ImageDraw.Draw(sheet).text((col*(2*tw+30)+j*tw+5,row*(th+30)+th+3),str(p),fill=(0,0,0))
sheet.save('/home/claude/blbuild/out/contact.png')
for p in (5,18,19,22): pages[p-1].resize((900,int(900*R.PH/R.PW))).save(f'/home/claude/blbuild/out/p{p}.png')
print(R.LOG)
