# Who Loves You, Little One? (was Big Love, Little One): build all delivery files (done by Claude Duet acting as Book Designer)
import sys,os,io,zipfile,uuid,datetime,html
sys.path.insert(0,os.path.dirname(__file__))
import bl_render as R, bl_texts as T
from PIL import Image, ImageDraw
FIN="/home/claude/wlyo/final"; os.makedirs(FIN,exist_ok=True)
N="Who-Loves-You-Little-One"; IN=R.IN; PT=R.PT; F=R.F; INK=R.INK; CHALK=R.CHALK; MID=R.MID
LOCK_H="/home/claude/lantern-publishing/hq/brand/companies/little-ones/acacia-lantern-little-ones-horizontal.png"
LOCK_S="/home/claude/lantern-publishing/hq/brand/companies/little-ones/acacia-lantern-little-ones-stacked.png"
os.environ["BL_LOCKUP"]=LOCK_S
pages=R.book()
def trim(p,im): x0,y0,x1,y1=R.trim_box(p); return im.crop((x0,y0,x1,y1))
# ---------- front cover (8.5 x 8.5 trim, built with bleed on top/bottom/outside) ----------
def lockup(path,w):
    L=Image.open(path).convert("RGBA"); return L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
def front(w,h,bleed_out,bt):
    im=R.cover_crop(Image.open(os.path.join(R.ART,"BLLO-COVER.png")).convert("RGB"),w,h,anchor=0.5)
    tx0=0; tx1=w-bleed_out; ty0=bt; ty1=h-bt; cx=(tx0+tx1)/2
    f=F(800,72); d=ImageDraw.Draw(im)
    l1,l2="Who Loves You,","Little One?"; ww=max(f.getlength(l1),f.getlength(l2))
    y1=ty0+IN(0.375)+IN(0.25)+PT(72); y2=y1+PT(80); y3=y2+PT(40)
    sub=T.SUB; fs=F(500,22)
    box=(int(cx-ww/2-IN(0.4)),int(y1-PT(84)-IN(0.2)),int(cx+ww/2+IN(0.4)),int(y3+IN(0.3)))
    R.paper_piece(im,box,seed=101); d=ImageDraw.Draw(im)
    for t,y in ((l1,y1),(l2,y2)): d.text((cx,y),t,font=f,fill=INK,anchor="ms")
    d.text((cx,y3),sub,font=fs,fill=INK,anchor="ms")
    L=lockup(LOCK_H,IN(45/25.4)); lx=int(cx-L.width/2); ly=int(ty1-IN(0.45)-L.height)
    R.paper_piece(im,(lx-IN(0.15),ly-IN(0.1),lx+L.width+IN(0.15),ly+L.height+IN(0.1)),seed=102)
    im.paste(L,(lx,ly),L); return im
BACK_BLURB=["Who keeps a penguin chick warm?","Who carries a kangaroo joey close?","Seven real animal families, one simple","action each, and a refrain to say together:","Big love, little one.","Then a big hug, and a quiet goodnight."]
def back(w,h,bleed_out,bt):
    im=Image.new("RGB",(w,h),MID); s=R.cover_crop(Image.open(os.path.join(R.ART,"BLLO-S22.png")).convert("RGB").transpose(Image.FLIP_LEFT_RIGHT),w,int(h*0.42),anchor=0.45)
    im.paste(s,(0,h-s.height))
    tx0=bleed_out; tx1=w; ty0=bt; ty1=h-bt
    x=tx0+IN(0.75); y=ty0+IN(1.0); fb=F(400,17); lh=PT(24)
    box=(x-IN(0.3),y-PT(17)-IN(0.25),x+IN(5.6),y+lh*(len(BACK_BLURB)+1)+IN(0.35))
    R.paper_piece(im,tuple(map(int,box)),seed=103); d=ImageDraw.Draw(im)
    for i,t in enumerate(BACK_BLURB): d.text((x,y+i*lh),t,font=F(700,17) if t.startswith("Big love") else fb,fill=INK,anchor="ls")
    d.text((x,y+len(BACK_BLURB)*lh+PT(6)),"For reading together. Ages 0 to 3.",font=F(500,12),fill=INK,anchor="ls")
    # barcode area: clear Chalk box 2.0 x 1.2 in, 0.25 in from trim bottom and spine fold (lower right)
    bx1=tx1-IN(0.25); by1=ty1-IN(0.25); d.rectangle((bx1-IN(2.0),by1-IN(1.2),bx1,by1),fill=CHALK)
    L=lockup(LOCK_H,IN(40/25.4)); lx=x; ly=int(by1-L.height)
    R.paper_piece(im,(lx-IN(0.15),ly-IN(0.1),lx+L.width+IN(0.15),ly+L.height+IN(0.1)),seed=104); im.paste(L,(lx,ly),L)
    return im, (bx1-IN(2.0),by1-IN(1.2),bx1,by1)
def wrap():
    B=R.BLEED; spine=IN(0.0563); W=2*B+2*IN(8.5)+spine; H=IN(8.75); bt=(H-IN(8.5))//2
    bk,bc=back(B+IN(8.5),H,B,bt); fr=front(IN(8.5)+B,H,B,bt)
    im=Image.new("RGB",(W,H),MID); im.paste(bk,(0,0)); im.paste(fr,(W-fr.width,0))
    sx=B+IN(8.5); im.paste(im.crop((sx-1,0,sx,H)).resize((spine,H)),(sx,0))
    return im
# ---------- outputs ----------
def save_pdf(imgs,path,res,q=92):
    imgs[0].save(path,save_all=True,append_images=imgs[1:],resolution=res,quality=q)
    return round(os.path.getsize(path)/1e6,2)
out={}
out["interior"]=save_pdf(pages,f"{FIN}/{N}_Paperback-Interior_KDP.pdf",300)
W=wrap(); W.save(f"{FIN}/_wrap.png"); out["wrap"]=save_pdf([W],f"{FIN}/{N}_Paperback-Cover_KDP.pdf",300)
fc=front(IN(8.5),IN(8.5),0,0)                       # front at trim, for Kindle cover
fc.resize((2560,2560),Image.LANCZOS).save(f"{FIN}/{N}_Kindle-Cover_2560.jpg",quality=90); out["kcover"]=round(os.path.getsize(f"{FIN}/{N}_Kindle-Cover_2560.jpg")/1e6,2)
sq=[fc]+[trim(p,pages[p-1]) for p in range(1,25)]   # cover + 24 trimmed pages
phone=[s.resize((1600,1600),Image.LANCZOS) for s in sq]
out["phone"]=save_pdf(phone,f"{FIN}/{N}_Phone-PDF.pdf",188,q=80)
A4=(1654,2339); side=1496; a4=[]   # 200 dpi so the file stays under 7 MB
for s in sq:
    sh=Image.new("RGB",A4,"white"); x=(A4[0]-side)//2; y=(A4[1]-side)//2; sh.paste(s.resize((side,side),Image.LANCZOS),(x,y))
    ImageDraw.Draw(sh).rectangle([x-1,y-1,x+side,y+side],outline=(205,205,205),width=2); a4.append(sh)
out["a4"]=save_pdf(a4,f"{FIN}/{N}_Print-at-Home_A4.pdf",200,q=78)
# ---------- EPUBs ----------
E=html.escape
def page_alt(i):
    if i==0: return "Cover: Who Loves You, Little One? A polar bear mother curled around her cub outside a snowy den at night."
    p=i; txt=" ".join(t for t,_ in T.STORY.get(p,[]))
    if p==1: txt=f"{T.TITLE}{'' if T.TITLE[-1] in '?!.' else '.'} {T.SUB}. {T.PUB}."
    if p==2: txt=T.PARENT_NOTE+" "+" ".join(T.COPY)
    alt=T.ALT.get(p) or T.ALT.get(p-1,"")
    return (txt+" "+alt).strip()
def epub(path,px,q,kindle):
    imgs=[]
    for s in sq:
        b=io.BytesIO(); s.resize((px,px),Image.LANCZOS).save(b,"JPEG",quality=q,optimize=True); imgs.append(b.getvalue())
    uid="urn:uuid:"+str(uuid.uuid5(uuid.NAMESPACE_URL,"acacialantern/who-loves-you-little-one"+("-kindle" if kindle else "")))
    now=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    z=zipfile.ZipFile(path,"w"); z.writestr("mimetype","application/epub+zip",compress_type=zipfile.ZIP_STORED)
    Z=lambda n,d: z.writestr(n,d,compress_type=zipfile.ZIP_DEFLATED)
    Z("META-INF/container.xml",'<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    man=[];spine=[]
    for i,im in enumerate(imgs):
        Z(f"OEBPS/img/p{i:02d}.jpg",im)
        lab="Cover" if i==0 else f"Page {i}"
        Z(f"OEBPS/p{i:02d}.xhtml",f'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="UTF-8"/><title>{E(T.TITLE)}: {lab}</title><meta name="viewport" content="width={px}, height={px}"/><style>html,body{{margin:0;padding:0;width:{px}px;height:{px}px;overflow:hidden}}img{{display:block;width:{px}px;height:{px}px}}</style></head><body><img src="img/p{i:02d}.jpg" alt="{E(page_alt(i))}"/></body></html>')
        props=' properties="cover-image"' if i==0 else ''
        man.append(f'<item id="i{i:02d}" href="img/p{i:02d}.jpg" media-type="image/jpeg"{props}/><item id="p{i:02d}" href="p{i:02d}.xhtml" media-type="application/xhtml+xml"/>')
        side="center" if (kindle or i<2) else ("right" if i%2 else "left")
        spine.append(f'<itemref idref="p{i:02d}" properties="rendition:page-spread-{side}"/>')
    Z("OEBPS/nav.xhtml",'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="UTF-8"/><title>Contents</title></head><body><nav epub:type="toc" id="toc"><h1>Contents</h1><ol><li><a href="p00.xhtml">Cover</a></li><li><a href="p01.xhtml">Title page</a></li><li><a href="p03.xhtml">Story</a></li></ol></nav><nav epub:type="landmarks" hidden=""><ol><li><a epub:type="cover" href="p00.xhtml">Cover</a></li><li><a epub:type="bodymatter" href="p03.xhtml">Story</a></li></ol></nav><nav epub:type="page-list" hidden=""><ol>'+"".join(f'<li><a href="p{i:02d}.xhtml">{i}</a></li>' for i in range(1,25))+'</ol></nav></body></html>')
    km=f'<meta name="cover" content="i00"/><meta name="original-resolution" content="{px}x{px}"/><meta name="fixed-layout" content="true"/><meta name="book-type" content="children"/>' if kindle else '<meta name="cover" content="i00"/>'
    desc="Seven real animal families from around the world, one simple action each, and a refrain to say together: Big love, little one. A read-together picture book for ages 0 to 3."
    opf=f'''<?xml version="1.0" encoding="UTF-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en" prefix="rendition: http://www.idpf.org/vocab/rendition/#"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{E(T.TITLE)}</dc:title><dc:creator>{E(T.PUB)}</dc:creator><dc:publisher>{E(T.PUB)}</dc:publisher><dc:language>en</dc:language><dc:date>2026</dc:date><dc:rights>Copyright © 2026 Acacia Lantern Publishing. All rights reserved.</dc:rights><dc:description>{E(desc)}</dc:description>
<meta property="dcterms:modified">{now}</meta><meta property="rendition:layout">pre-paginated</meta><meta property="rendition:orientation">auto</meta><meta property="rendition:spread">{"none" if kindle else "landscape"}</meta>{km}
<meta property="schema:accessMode">visual</meta><meta property="schema:accessMode">textual</meta><meta property="schema:accessModeSufficient">textual</meta><meta property="schema:accessibilityFeature">alternativeText</meta><meta property="schema:accessibilityFeature">printPageNumbers</meta><meta property="schema:accessibilityHazard">none</meta><meta property="schema:accessibilitySummary">Fixed-layout picture book. Every page is an image; each image has alternative text with the full page text and a description of the picture.</meta>
</metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>{"".join(man)}</manifest><spine>{"".join(spine)}</spine></package>'''
    Z("OEBPS/content.opf",opf); z.close(); return round(os.path.getsize(path)/1e6,2)
out["kindle_epub"]=epub(f"{FIN}/{N}_Kindle-FXL.epub",1400,68,True)
out["epub3"]=epub(f"{FIN}/{N}_EPUB3-FXL.epub",1400,68,False)
print(out, R.LOG)
# exact KDP page sizes (pixel rounding leaves 8.627 in): rescale media boxes
from pypdf import PdfReader, PdfWriter
def fix(path,w_in,h_in):
    r=PdfReader(path); w=PdfWriter()
    for pg in r.pages: pg.scale_to(w_in*72,h_in*72); w.add_page(pg)
    w.write(path)
fix(f"{FIN}/{N}_Paperback-Interior_KDP.pdf",8.625,8.75)
fix(f"{FIN}/{N}_Paperback-Cover_KDP.pdf",17.306,8.75)
print("sizes fixed")
