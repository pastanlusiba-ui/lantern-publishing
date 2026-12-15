import sys,os; sys.path.insert(0,os.path.dirname(__file__))
import bl_render as R
from PIL import Image, ImageDraw, ImageOps
p4,p5=R.page(4),R.page(5)
w=900; h=int(w*R.PH/R.PW)
sp=Image.new('RGB',(2*w,h)); sp.paste(p4.resize((w,h)),(0,0)); sp.paste(p5.resize((w,h)),(w,0))
grey=ImageOps.grayscale(sp).convert('RGB').resize((w,h//2))
fam=Image.open('/home/claude/blbuild/art/BLLO-MS-family.png').convert('RGB')
heads=fam.crop((40,40,1240,260)).resize((w,int(w*220/1200)))
tex=Image.open('/home/claude/blbuild/art/BLLO-S16.png').convert('RGB').crop((600,300,1000,700)).resize((300,300))
H=h+40+max(grey.height,heads.height+tex.height+40)+60
out=Image.new('RGB',(2*w+60,H),(255,255,255)); d=ImageDraw.Draw(out)
d.text((30,8),"Big Love, Little One - G4 style frame: spread 4-5 (colour), greyscale value test, family heads, paper texture",fill=(0,0,0))
out.paste(sp,(30,30))
y=h+60
d.text((30,y-18),"Greyscale value test",fill=(0,0,0)); out.paste(grey,(30,y))
d.text((w+60,y-18),"Family heads (MS-family)",fill=(0,0,0)); out.paste(heads,(w+60,y))
ty=y+heads.height+40
d.text((w+60,ty-18),"Paper texture (S16 crop)",fill=(0,0,0)); out.paste(tex,(w+60,ty))
out.save('/home/claude/blbuild/final/G4-style-frame.png'); print(out.size)
