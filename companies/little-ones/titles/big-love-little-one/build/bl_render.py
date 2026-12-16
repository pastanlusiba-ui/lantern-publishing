import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import bl_texts as T
DPI=300; IN=lambda x: int(round(x*DPI)); PT=lambda p: p*DPI/72
BLEED=IN(0.125); TW,TH=IN(8.5),IN(8.5)
PW,PH=TW+BLEED, TH+BLEED+37         # page with bleed (outside, top 37, bottom 38): 2588 x 2625
BT=37
CHALK=(250,247,240); INK=(47,42,37); MID=(27,35,64); SKY=(143,193,227)
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
ART=os.environ.get("BL_ART",os.path.join(ROOT,"art")); FONTS=os.path.join(ROOT,"fonts")
F=lambda w,s,it=False: ImageFont.truetype(os.path.join(FONTS,f"alegreya-latin-{w}-{'italic' if it else 'normal'}.ttf"),int(round(PT(s))))
STY={"body":(F(400,30),0),"whisper":(F(400,26),0),"refrain":(F(700,30),0),"prompt":(F(500,28),0),"count":(F(400,30),0),"sound":(F(400,30),40)}
COLW=[IN(1.03)]; COL=IN(1.03); CG=IN(0.167)
LOG=[]
def is_right(p): return p%2==1
def trim_box(p):  # x0,y0,x1,y1 of trim inside page canvas
    return (0,BT,TW,BT+TH) if is_right(p) else (BLEED,BT,PW,BT+TH)
def baseline_y(n): return BT+TH-IN(1.083+(12-n)*(40/72))
def col_x(p,c):  # left x of column c (1-6) in reading order from the text-side edge
    x0,_,x1,_=trim_box(p)
    if is_right(p): return x0+IN(0.75)+(c-1)*(COL+CG)       # from fold
    return x0+IN(0.75)+(c-1)*(COL+CG)                       # from outside trim
def art(id_):
    f=os.path.join(ART,f"BLLO-{id_}.png")
    if os.path.exists(f): return Image.open(f).convert("RGB")
    LOG.append(f"PLACEHOLDER art {id_}")
    im=Image.new("RGB",(1536,1024),(214,228,236)); d=ImageDraw.Draw(im)
    d.text((40,40),f"ART {id_} PENDING",fill=(120,130,140),font=F(500,40)); return im
def cover_crop(im,w,h,anchor=0.5):
    r=w/h; iw,ih=im.size
    if iw/ih>r: nw=int(ih*r); x=int((iw-nw)*anchor); im=im.crop((x,0,x+nw,ih))
    else: nh=int(iw/r); y=int((ih-nh)*anchor); im=im.crop((0,y,iw,y+nh))
    return im.resize((w,h),Image.LANCZOS)
_spread={}
PAD={"S04":"R","S06":"L","S08":"R","S10":"L","S12":"R","S14":"L","S16":"R","S18":"Ls","S20":"Bs","S22":"Bs"}
def fit_spread(im,pad):
    W,H=2*PW,PH; iw,ih=im.size; nw=int(round(iw*H/ih)); im=im.resize((nw,H),Image.LANCZOS)
    if nw>=W: return cover_crop(im,W,H)
    out=Image.new("RGB",(W,H)); need=W-nw
    stretch=pad.endswith("s"); pad=pad[0]
    def mirror_strip(src,w,from_right):
        if stretch:  # repeat the outermost 4 px column: flat wall/floor, no mirrored figures
            col=src.crop((src.width-4,0,src.width,H)) if from_right else src.crop((0,0,4,H))
            return col.resize((w,H),Image.BILINEAR)
        w=min(w,src.width); st=src.crop((src.width-w,0,src.width,H)) if from_right else src.crop((0,0,w,H))
        return st.transpose(Image.FLIP_LEFT_RIGHT)
    if pad=="R": out.paste(im,(0,0)); out.paste(mirror_strip(im,need,True),(nw,0))
    elif pad=="L": out.paste(mirror_strip(im,need,False),(0,0)); out.paste(im,(need,0))
    else:
        l=need//2; r=need-l; out.paste(mirror_strip(im,l,False),(0,0)); out.paste(im,(l,0)); out.paste(mirror_strip(im,r,True),(l+nw,0))
    return out
def spread_half(id_,side):
    if id_ not in _spread: _spread[id_]=fit_spread(art(id_),PAD.get(id_,"B"))
    s=_spread[id_]; return s.crop((0,0,PW,PH)) if side=="L" else s.crop((PW,0,2*PW,PH))
def torn_poly(x0,y0,x1,y1,seed,amp=IN(0.03),step=IN(0.06)):
    rnd=random.Random(seed); pts=[]
    def edge(ax,ay,bx,by):
        L=math.hypot(bx-ax,by-ay); n=max(2,int(L/step))
        for i in range(n):
            t=i/n; pts.append((ax+(bx-ax)*t+rnd.uniform(-amp,amp)*(by!=ay), ay+(by-ay)*t+rnd.uniform(-amp,amp)*(bx!=ax)))
    edge(x0,y0,x1,y0); edge(x1,y0,x1,y1); edge(x1,y1,x0,y1); edge(x0,y1,x0,y0); return pts
def paper_piece(page,box,seed,color=CHALK):
    x0,y0,x1,y1=box; pts=torn_poly(x0,y0,x1,y1,seed)
    sh=Image.new("L",page.size,0); ImageDraw.Draw(sh).polygon([(x+5,y+5) for x,y in pts],fill=110)
    page.paste((20,24,40),(0,0),sh)                     # hard offset shadow (no blur)
    m=Image.new("L",page.size,0); ImageDraw.Draw(m).polygon(pts,fill=255)
    tex=Image.effect_noise(page.size,10).point(lambda v: 248+ (v-128)//24 if True else v)
    fill=Image.new("RGB",page.size,color); fill=Image.composite(fill,Image.merge("RGB",[tex.point(lambda v,c=c: max(0,min(255,c+(v-248))))for c in color]),Image.new("L",page.size,200))
    page.paste(fill,(0,0),m)
def text_w(t,st):
    f,tr=STY[st]; w=f.getlength(t); return w+tr/1000*PT(30)*max(0,len(t)-1)
def draw_line(d,x,yb,t,st):
    f,tr=STY[st]
    if not tr: d.text((x,yb),t,font=f,fill=INK,anchor="ls"); return
    for ch in t: d.text((x,yb),ch,font=f,fill=INK,anchor="ls"); x+=f.getlength(ch)+tr/1000*PT(30)
picto_cache={}
def picto(key):
    if key in picto_cache: return picto_cache[key]
    f=os.path.join(ART,"BLLO-PICTO.png"); sz=IN(1.0)
    if os.path.exists(f):
        im=Image.open(f).convert("RGB"); W,H=im.size; i=T.PICTO_ORDER.index(key); r,c=divmod(i,3)
        cell=im.crop((c*W//3,r*H//3,(c+1)*W//3,(r+1)*H//3)); out=cover_crop(cell,sz,sz)
    else:
        LOG.append(f"PLACEHOLDER picto {key}"); out=Image.new("RGB",(sz,sz),(230,236,220)); ImageDraw.Draw(out).text((20,120),key,fill=(110,120,100),font=F(500,14))
    picto_cache[key]=out; return out
def text_page(page,p):
    lines=T.STORY[p]; n0,c0,pk=T.LAYOUT[p]; d=ImageDraw.Draw(page)
    story=[l for l in lines if l[1] not in("refrain","prompt","count")]; group=[l for l in lines if l[1] in("refrain","prompt","count")]
    if p==24: story,group=[],lines
    if p in T.COMPACT: story,group=lines,[]   # one block at the top, clear of the figures
    x=col_x(p,c0); placed=[]
    for i,(t,st) in enumerate(story): placed.append((x,baseline_y(n0+i),t,st))
    gn={"refrain":10,"prompt":11,"count":12}
    for i,(t,st) in enumerate(group): placed.append((x,baseline_y(10+i if p==24 else gn[st]),t,st))
    if story and group and n0+len(story)>9: LOG.append(f"p{p}: story runs into n=9 gap")
    # box around everything + pictogram
    xs=[a for a,_,_,_ in placed]; xe=[a+text_w(t,s) for a,_,t,s in placed]; ys=[b for _,b,_,_ in placed]
    bx0=min(xs)-IN(0.3); bx1=max(xe)+IN(0.3); by0=min(ys)-PT(30)-IN(0.25); by1=max(ys)+IN(0.35)
    pbox=None
    if pk:
        x0,_,x1,_=trim_box(p); s=IN(1.0); py1=BT+TH-IN(0.875); py0=py1-s
        px=x1-IN(0.75)-s if is_right(p) else x0+IN(0.75); pbox=(px,py0,px+s,py1)
        bx0=min(bx0,px-IN(0.2)); bx1=max(bx1,px+s+IN(0.2)); by1=max(by1,py1+IN(0.2))
    # live-area checks
    x0,y0,x1,y1=trim_box(p)
    live=(x0+IN(0.75),y0+IN(0.75),x1-IN(0.75),y1-IN(0.875))
    for a,b,t,s in placed:
        if a<live[0]-1 or a+text_w(t,s)>live[2]+1: LOG.append(f"p{p}: '{t}' outside live width")
    paper_piece(page,(int(bx0),int(by0),int(bx1),int(by1)),seed=p)
    d=ImageDraw.Draw(page)
    for a,b,t,s in placed: draw_line(d,a,b,t,s)
    if pbox: page.paste(picto(pk),(int(pbox[0]),int(pbox[1])))
    return placed
def page(p):
    id_,part=T.ART[p]
    if part in("L","R"): im=spread_half(id_,part)
    else:
        im=Image.new("RGB",(PW,PH),CHALK)
        if p not in(1,2): a=cover_crop(art(id_),PW,PH); im=a
    if p==1: title_page(im)
    elif p==2: copyright_page(im)
    elif p==3: center_text(im,p)
    elif p in T.STORY: text_page(im,p)
    return im
def center_text(im,p):
    d=ImageDraw.Draw(im); lines=T.STORY[p]; x0,y0,x1,y1=trim_box(p); cx=(x0+x1)/2
    ys=[baseline_y(5),baseline_y(6)]; ws=[text_w(t,s) for t,s in lines]
    paper_piece(im,(int(cx-max(ws)/2-IN(0.35)),int(ys[0]-PT(30)-IN(0.25)),int(cx+max(ws)/2+IN(0.35)),int(ys[1]+IN(0.3))),seed=3)
    d=ImageDraw.Draw(im)
    for (t,s),y,w in zip(lines,ys,ws): draw_line(d,cx-w/2,y,t,s)
def title_page(im):
    x0,y0,x1,y1=trim_box(1); d=ImageDraw.Draw(im); cx=(x0+x1)/2
    s=54
    while F(800,s).getlength(T.TITLE)>TW-IN(1.5): s-=2
    f=F(800,s)
    d.text((cx,y0+IN(1.9)),T.TITLE,font=f,fill=INK,anchor="ms")
    d.text((cx,y0+IN(2.45)),T.SUB,font=F(500,20),fill=INK,anchor="ms")
    a=art("P01"); a=cover_crop(a,IN(3.2),IN(3.2)); im.paste(a,(int(cx-IN(1.6)),int(y0+IN(2.9))))
    lk=os.environ.get("BL_LOCKUP")
    if lk and os.path.exists(lk):
        L=Image.open(lk).convert("RGBA"); w=IN(40/25.4); L=L.resize((w,int(L.height*w/L.width)),Image.LANCZOS)
        im.paste(L,(int(cx-w/2),int(y1-IN(0.75)-L.height)),L)
    else: d.text((cx,y1-IN(0.9)),T.PUB,font=F(500,14),fill=INK,anchor="ms")
def copyright_page(im):
    x0,y0,x1,y1=trim_box(2); d=ImageDraw.Draw(im)
    m=art("MAP"); mw=TW-IN(1.5); mh=int(mw*0.62); m=cover_crop(m,mw,mh); im.paste(m,(x0+IN(0.75),y0+IN(0.75)))
    y=y0+IN(0.75)+mh+IN(0.45)
    d.text((x0+IN(0.75),y),T.PARENT_NOTE,font=F(400,13,True),fill=INK,anchor="ls"); y+=IN(0.45)
    for l in T.COPY: d.text((x0+IN(0.75),y),l,font=F(400,9),fill=INK,anchor="ls"); y+=PT(13)
    return im
def book():
    return [page(p) for p in range(1,25)]
