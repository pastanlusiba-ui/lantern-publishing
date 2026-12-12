"""Export Acacia Lantern logo files (mark + lockups) as SVG and PNG.

Usage: python3 tools/make_logo.py <alegreya-sc-latin-500-normal.woff2> <outdir>
       python3 tools/make_logo.py <font.woff2> <outdir> --label "Acacia Lantern Picture Books" --slug picture-books
  With --label (and --slug for the file names), writes only that lockup pair:
  acacia-lantern-<slug>-horizontal and -stacked, SVG + PNG. Without it, the group files as before.
Needs: pip install fonttools brotli cairosvg. Font: npm @fontsource/alegreya-sc (SIL OFL).
"""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
args=sys.argv[1:]; opts={}
for k in ("--label","--slug"):
    if k in args:
        i=args.index(k); opts[k]=args[i+1]; del args[i:i+2]
fontpath, outdir = args[0], args[1]
if "--label" in opts:
    lab=opts["--label"]
    sl=opts.get("--slug") or lab.lower().replace("acacia lantern","").strip().replace(" ","-")
    LOCKUPS=((lab,sl),)
else:
    LOCKUPS=(("Acacia Lantern Publishing","publishing"),("Acacia Lantern Books","books"))
INK="#2F2A25"
LANTERN_INNER='''<g fill="none" stroke="#5B4636" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="30" cy="8" r="5"/><path d="M24 15h12l6 8H18z"/><rect x="17" y="23" width="26" height="44" rx="3" fill="#F6E9CC"/><path d="M24 23v44M36 23v44"/><path d="M13 67h34l-4 10H17z"/></g><path d="M30 33c-6 9-5 19 0 22 5-3 6-13 0-22z" fill="#E2A13A"/><path d="M30 41c-2.5 4-2 9 0 10 2-1 2.5-6 0-10z" fill="#F8D27A"/>'''
f=TTFont(fontpath); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f["head"].unitsPerEm
asc=f["OS/2"].sCapHeight or 700
def text_path(s, size, spacing=0.08):
    sc=size/upm; x=0; parts=[]
    for ch in s:
        gn=cmap.get(ord(ch)); 
        if gn is None:
            print(f"warning: no glyph for {ch!r} in {s!r}", file=sys.stderr); continue
        pen=SVGPathPen(gs)
        gs[gn].draw(TransformPen(pen,(sc,0,0,-sc,x,0)))
        d=pen.getCommands()
        if d: parts.append(d)
        x+=gs[gn].width*sc + spacing*size
    return " ".join(parts), x-spacing*size, asc*sc
def save(name, svg, w, h):
    p=os.path.join(outdir,name)
    open(p+".svg","w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=p+".png", output_width=int(w*20/ (h/100)) if h<100 else None, output_height=None if h<100 else 1200)
# 1. mark alone (viewBox 0 0 60 100, the stroke extends to ~1.2 beyond)
pad=2
mark=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{11-pad} {1.8-pad} {38+2*pad} {77+2*pad}" width="{(38+2*pad)*10}" height="{(77+2*pad)*10}">{LANTERN_INNER}</svg>'
os.makedirs(outdir, exist_ok=True)
if "--label" not in opts:
    open(os.path.join(outdir,"acacia-lantern-mark.svg"),"w").write(mark)
    cairosvg.svg2png(bytestring=mark.encode(), write_to=os.path.join(outdir,"acacia-lantern-mark.png"), output_height=1200)
for label,slug in LOCKUPS:
    # horizontal, as on covers: lantern 0.43in tall, text 13pt, gap 0.1in  (1in=72 units)
    size=13; lh=0.43*72; lw=lh*0.6; gap=0.1*72
    d,tw,ch=text_path(label,size)
    H=lh+4; W=lw+gap+tw+4
    ty=(H+ch)/2
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" width="{W*10:.0f}" height="{H*10:.0f}">'
         f'<svg x="2" y="2" width="{lw:.2f}" height="{lh:.2f}" viewBox="0 0 60 100">{LANTERN_INNER}</svg>'
         f'<path transform="translate({2+lw+gap:.2f},{ty:.2f})" fill="{INK}" d="{d}"/></svg>')
    open(os.path.join(outdir,f"acacia-lantern-{slug}-horizontal.svg"),"w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(outdir,f"acacia-lantern-{slug}-horizontal.png"), output_width=2400)
    # stacked, as on title pages: lantern .7in tall above text 13pt, gap .06in
    lh2=0.7*72; lw2=lh2*0.6; gap2=0.06*72+4
    W2=max(tw,lw2)+8; H2=lh2+gap2+ch+8
    svg2=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2:.2f} {H2:.2f}" width="{W2*10:.0f}" height="{H2*10:.0f}">'
          f'<svg x="{(W2-lw2)/2:.2f}" y="4" width="{lw2:.2f}" height="{lh2:.2f}" viewBox="0 0 60 100">{LANTERN_INNER}</svg>'
          f'<path transform="translate({(W2-tw)/2:.2f},{4+lh2+gap2+ch:.2f})" fill="{INK}" d="{d}"/></svg>')
    open(os.path.join(outdir,f"acacia-lantern-{slug}-stacked.svg"),"w").write(svg2)
    cairosvg.svg2png(bytestring=svg2.encode(), write_to=os.path.join(outdir,f"acacia-lantern-{slug}-stacked.png"), output_width=1600)
print("ok")
