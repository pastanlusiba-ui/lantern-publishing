# Our Solar System, Planet by Planet: build all delivery files
# (done by Claude Duet acting as lantern-discover-book-designer). Pattern from the Hippo build (hb.py).
import os, sys, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0); ROOT = os.path.dirname(W0)
import ms
ART = os.path.join(ROOT, "art"); FIN = os.path.join(ROOT, "final"); PRE = os.path.join(ROOT, "preview"); CACHE = os.path.join(ROOT, "cache")
for d in (FIN, PRE, CACHE): os.makedirs(d, exist_ok=True)
FONTS = "/home/user/fonts"
BRAND = "/home/claude/lantern-publishing/hq/brand/companies/discover"
N = "Our-Solar-System-Planet-by-Planet"; TITLE = "Our Solar System, Planet by Planet"; PUB = "Acacia Lantern Publishing"
DPI = 300; IN = lambda x: int(round(x * DPI)); PT = lambda p: p * DPI / 72
PW, PH = IN(8.625), IN(8.75); SW = 2 * PW
INK = (47, 42, 37); DINK = (43, 43, 43); PAPER = (251, 246, 236); CREAM = (239, 227, 200); SPACE = (20, 22, 43)
RUST = (193, 80, 46); OCHRE = (217, 164, 65); ICE = (142, 195, 207)
LOG = []; PAGETXT = {}; CUR = [0]; RECTS = []   # placed rects for the overlap check: (tag, x0,y0,x1,y1) in inches
SPR = ms.parse()

def smart(t):
    out = []
    for i, ch in enumerate(t):
        prev = t[i - 1] if i else " "
        if ch == '"': out.append("\u201c" if prev in " (\n*" else "\u201d")
        elif ch == "'": out.append("\u2018" if prev in " (\n*" else "\u2019")
        else: out.append(ch)
    return "".join(out)
PGFIX = [0]
def cap(x, text):
    if PGFIX[0]: pg = PGFIX[0]
    elif CUR[0]: pg = 2 * CUR[0] + 2 + (0 if x < 8.625 else 1)
    else: return
    PAGETXT.setdefault(pg, []).append(text.replace("*", ""))
_fc = {}
def F(w=400, s=17, it=False):
    k = (w, s, it)
    if k not in _fc:
        f = ImageFont.truetype(os.path.join(FONTS, "Alegreya-Italic-VF.ttf" if it else "Alegreya[wght].ttf"), int(round(PT(s))))
        f.set_variation_by_axes([w]); _fc[k] = f
    return _fc[k]
_sc = {}
def SC(s):
    if s not in _sc: _sc[s] = ImageFont.truetype(os.path.join(FONTS, "AlegreyaSC-Medium.ttf"), int(round(PT(s))))
    return _sc[s]
def lum(c):
    def ch(v): v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c[:3]; return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
def contrast(a, b): la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
def wrap(text, font, width, bold=None):
    """wrap text with **bold** runs; width in px"""
    words = text.split(" "); lines = []; cur = ""
    def L(s):
        segs = s.split("**"); return sum((bold if i % 2 else font).getlength(sg) for i, sg in enumerate(segs))
    for wd in words:
        t = (cur + " " + wd).strip()
        if L(t) <= width or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    # keep ** balanced per line
    fixed = []; open_ = False
    for ln in lines:
        s = ("**" if open_ else "") + ln
        if s.count("**") % 2: s += "**"; open_ = True
        else: open_ = False if not (ln.count("**") % 2) else not open_
        fixed.append(s)
    return fixed
def bgcol(canvas, x0, y0, x1, y1):
    reg = canvas.crop((IN(x0), IN(y0), IN(x1), IN(y1))).resize((40, 16)).convert("RGB")
    a = np.asarray(reg).reshape(-1, 3); return tuple(int(v) for v in np.median(a, axis=0))
def pick(bg, light=CREAM, dark=INK):
    return dark if contrast(dark, bg) >= contrast(light, bg) else light
def rect(tag, x0, y0, x1, y1, kind="text"): RECTS.append((tag, kind, x0, y0, x1, y1))

# ---------- text drawing ----------
def draw_lines(d, x, y_top, lines, font, bold, lead, col, align="l", width=None):
    yy = IN(y_top)
    for ln in lines:
        yy += PT(lead); segs = ln.split("**")
        fonts = [bold if i % 2 else font for i in range(len(segs))]
        tw = sum(ff.getlength(sg) for sg, ff in zip(segs, fonts))
        xx = IN(x) if align == "l" else (IN(x + width) - tw if align == "r" else IN(x) + (IN(width) - tw) / 2)
        for sg, ff in zip(segs, fonts): d.text((xx, yy), sg, font=ff, fill=col, anchor="ls"); xx += ff.getlength(sg)
    return yy / DPI
def title(c, x, y, text, w=7.0, size=48, align="l"):
    d = ImageDraw.Draw(c); text = smart(text); cap(x, text)
    while size > 38 and SC(size).getlength(text) > IN(w): size -= 1
    f = SC(size); lines = wrap(text, f, IN(w)); h = len(lines) * 52 / 72 * size / 48 + 0.12
    if size < 48: LOG.append(f"S{CUR[0]:02d} title set at {size} pt to fit one line")
    col = pick(bgcol(c, x, y, x + w, y + h)); LOG.append(f"S{CUR[0]:02d} title {contrast(col, bgcol(c, x, y, x + w, y + h)):.1f}:1")
    yb = draw_lines(d, x, y - 0.06, lines, f, f, 52 * size / 48, col, align, w)
    tw = max(f.getlength(l) for l in lines) / DPI
    x0 = x if align == "l" else x + w - tw
    rect(f"S{CUR[0]:02d} title", x0, y, x0 + tw, yb + 0.12); return yb + 0.18
def text(c, x, y, paras, w=3.4, size=17, lead=24, gap=9, tag="main", align="l"):
    """paragraphs (list of str with **bold**) at top-left (x,y) inches; returns bottom y"""
    d = ImageDraw.Draw(c); f = F(400, size); fb = F(700, size)
    allines = []
    for i, p in enumerate(paras):
        p = smart(p); cap(x, p); ls = wrap(p, f, IN(w), fb); allines.append(ls)
    h = sum(len(l) for l in allines) * lead / 72 + (len(paras) - 1) * gap / 72 + 0.1
    bg = bgcol(c, x, y, x + w, y + h); col = pick(bg); LOG.append(f"S{CUR[0]:02d} {tag}: {contrast(col, bg):.1f}:1")
    yy = y
    for ls in allines:
        yy = draw_lines(d, x, yy, ls, f, fb, lead, col, align, w) + gap / 72
    maxw = max(sum((fb if i % 2 else f).getlength(sg) for i, sg in enumerate(l.split("**"))) for ls in allines for l in ls) / DPI
    x0 = x if align == "l" else x + w - maxw
    rect(f"S{CUR[0]:02d} {tag}", x0, y, x0 + maxw, yy - gap / 72 + 0.1); return yy - gap / 72 + 0.1
def label(c, x, y, t, size=10, anchor="ms", col=None, pill=False):
    d = ImageDraw.Draw(c); f = SC(size); t = smart(t); cap(x, t)
    tw = f.getlength(t) / DPI; hgt = size / 72
    x0 = x - tw / 2 if anchor[0] == "m" else (x - tw if anchor[0] == "r" else x)
    if pill:
        p = 0.06; d.rounded_rectangle((IN(x0 - p), IN(y - hgt - p * 0.6), IN(x0 + tw + p), IN(y + p)), radius=IN(0.05), fill=CREAM); col = INK
    if col is None:
        bg = bgcol(c, x0 - 0.05, y - hgt, x0 + tw + 0.05, y + 0.03); col = pick(bg); LOG.append(f"S{CUR[0]:02d} label {t}: {contrast(col, bg):.1f}:1")
    d.text((IN(x0), IN(y)), t, font=f, fill=col, anchor="ls")
    rect(f"S{CUR[0]:02d} label {t}", x0, y - hgt, x0 + tw, y + 0.03, "label")

# ---------- boxes ----------
def box_rows(rows, w, size=13, lead=17):
    """measure 'Label: value' rows; returns list of (label, [lines]) with hanging indent"""
    fl, fv = F(560, size), F(400, size); out = []
    for r in rows:
        r = smart(r)
        if ": " in r: lab, val = r.split(": ", 1); lab += ": "
        else: lab, val = "", r
        first_w = IN(w) - fl.getlength(lab)
        words = val.split(" "); lines = []; cur = ""; lim = first_w
        for wd in words:
            t = (cur + " " + wd).strip()
            if fv.getlength(t) <= lim or not cur: cur = t
            else: lines.append(cur); cur = wd; lim = IN(w) - IN(0.18)
        lines.append(cur); out.append((lab, lines))
    return out
def factbox(c, x, y, w, head, rows, fill=CREAM, size=13, lead=17, tag="fact", hs=12, yb=None):
    d = ImageDraw.Draw(c); pad = 0.14; iw = w - 2 * pad
    R = box_rows(rows, iw, size, lead); fl, fv = F(560, size), F(400, size)
    nl = sum(len(l) for _, l in R); h = pad + hs * 1.25 / 72 + 0.06 + nl * lead / 72 + (len(R) - 1) * 3 / 72 + pad
    if yb is not None: y = yb - h
    d.rounded_rectangle((IN(x), IN(y), IN(x + w), IN(y + h)), radius=IN(0.1), fill=fill, outline=DINK, width=max(1, int(PT(1.5))))
    yy = IN(y + pad) + PT(hs)
    d.text((IN(x + pad), yy), head, font=SC(hs), fill=INK, anchor="ls"); cap(x, head)
    yy += PT(4)
    for lab, lines in R:
        cap(x, lab + " ".join(lines))
        for j, ln in enumerate(lines):
            yy += PT(lead)
            if j == 0:
                d.text((IN(x + pad), yy), lab, font=fl, fill=INK, anchor="ls")
                d.text((IN(x + pad) + fl.getlength(lab), yy), ln, font=fv, fill=INK, anchor="ls")
            else: d.text((IN(x + pad + 0.18), yy), ln, font=fv, fill=INK, anchor="ls")
        yy += PT(3)
    LOG.append(f"S{CUR[0]:02d} {tag} box {w:.2f}x{h:.2f} in, Ink on {'Chart cream' if fill == CREAM else 'Paper'} {contrast(INK, fill):.1f}:1")
    rect(f"S{CUR[0]:02d} {tag}", x, y, x + w, y + h, "box"); return y + h
def table(c, x, y, cols, head, rows, colw, size=13, lead=17, pre=None, tag="table"):
    """table box: cols = header names, rows = list of lists, colw = widths in inches"""
    d = ImageDraw.Draw(c); pad = 0.14; w = sum(colw) + 2 * pad; fl, fv = F(560, size), F(400, size)
    # wrap each cell
    def cell(t, cw, f): return wrap(smart(t), f, IN(cw - 0.1))
    body = [[cell(t, cw, fv) for t, cw in zip(r, colw)] for r in rows]
    hdr = [cell(t, cw, fl) for t, cw in zip(cols, colw)]
    pre_l = [wrap(smart(p), fv, IN(sum(colw))) for p in (pre or [])]
    nl = sum(len(p) for p in pre_l) + max(len(h) for h in hdr) + sum(max(len(cl) for cl in r) for r in body)
    h = pad + 12 * 1.25 / 72 + 0.06 + nl * lead / 72 + len(body) * 3 / 72 + pad + 0.05
    d.rounded_rectangle((IN(x), IN(y), IN(x + w), IN(y + h)), radius=IN(0.1), fill=CREAM, outline=DINK, width=max(1, int(PT(1.5))))
    yy = IN(y + pad) + PT(12); d.text((IN(x + pad), yy), head, font=SC(12), fill=INK, anchor="ls"); cap(x, head); yy += PT(4)
    for p in pre_l:
        for ln in p: yy += PT(lead); d.text((IN(x + pad), yy), ln, font=fv, fill=INK, anchor="ls")
        cap(x, " ".join(p))
    def row(cells, f, rule=False):
        nonlocal yy
        top = yy; mx = max(len(cl) for cl in cells); xx = x + pad
        for cl, cw in zip(cells, colw):
            for j, ln in enumerate(cl): d.text((IN(xx), top + PT(lead) * (j + 1)), ln, font=f, fill=INK, anchor="ls")
            xx += cw
        yy = top + PT(lead) * mx + PT(3)
        if rule: d.line((IN(x + pad), yy + PT(1), IN(x + w - pad), yy + PT(1)), fill=DINK, width=max(1, int(PT(0.75))))
    row(hdr, fl, True)
    for r in body: row(r, fv); cap(x, " | ".join(" ".join(cl) for cl in r))
    LOG.append(f"S{CUR[0]:02d} {tag} {w:.2f}x{h:.2f} in")
    rect(f"S{CUR[0]:02d} {tag}", x, y, x + w, y + h, "box"); return y + h
def probe(d, cx, cy, s, col):
    """simple spacecraft pictogram (dish, body, two panels), s = size in px"""
    lw = max(2, int(s * 0.05))
    d.rectangle((cx - s * 0.12, cy - s * 0.15, cx + s * 0.12, cy + s * 0.15), outline=col, width=lw)
    for sgn in (-1, 1):
        d.line((cx + sgn * s * 0.12, cy, cx + sgn * s * 0.2, cy), fill=col, width=lw)
        x0 = cx + sgn * s * 0.2; x1 = cx + sgn * s * 0.48
        d.rectangle((min(x0, x1), cy - s * 0.1, max(x0, x1), cy + s * 0.1), outline=col, width=lw)
        d.line(((x0 + x1) / 2, cy - s * 0.1, (x0 + x1) / 2, cy + s * 0.1), fill=col, width=max(1, lw // 2))
    d.arc((cx - s * 0.2, cy - s * 0.5, cx + s * 0.2, cy - s * 0.22), 0, 180, fill=col, width=lw)
    d.line((cx, cy - s * 0.27, cx, cy - s * 0.15), fill=col, width=lw)
def panel(c, x, y, sentence, w=3.1, head="HOW DO WE KNOW?", picto=True, tag="how"):
    d = ImageDraw.Draw(c); pad = 0.12; pw = 0.8 if picto else 0
    f = F(400, 13); lines = wrap(smart(sentence), f, IN(w - 2 * pad - pw - (0.08 if picto else 0)))
    h = max(1.1 if picto else 0, pad + 12 * 1.25 / 72 + 0.04 + len(lines) * 17 / 72 + pad)
    d.rounded_rectangle((IN(x), IN(y), IN(x + w), IN(y + h)), radius=IN(0.1), fill=PAPER, outline=DINK, width=max(1, int(PT(1.0))))
    if picto: probe(d, IN(x + pad + pw / 2), IN(y + h / 2 + 0.05), IN(0.62), DINK)
    tx = x + pad + pw + (0.08 if picto else 0); yy = IN(y + pad) + PT(12)
    d.text((IN(tx), yy), head, font=SC(12), fill=INK, anchor="ls"); yy += PT(4)
    for ln in lines: yy += PT(17); d.text((IN(tx), yy), ln, font=f, fill=INK, anchor="ls")
    cap(x, head + " " + sentence)
    rect(f"S{CUR[0]:02d} {tag}", x, y, x + w, y + h, "box"); return y + h
# true diameters relative to Earth (NASA fact sheet)
REL = {"Mercury": 0.383, "Venus": 0.949, "Moon": 0.273, "Mars": 0.532, "Jupiter": 11.21, "Saturn": 9.45, "Uranus": 4.01, "Neptune": 3.88, "Pluto": 0.186}
PCOL = {"Mercury": (150, 140, 128), "Venus": (226, 196, 128), "Moon": (190, 186, 176), "Mars": RUST, "Jupiter": OCHRE, "Saturn": (226, 190, 112),
        "Uranus": ICE, "Neptune": (110, 165, 196), "Pluto": (205, 160, 120)}
def sizeicon(c, x, y, planet, s=1.0):
    """1 in box: Earth disc 0.3 in at left, planet to true scale (big planets show as an edge arc); caption under"""
    d = ImageDraw.Draw(c); box = Image.new("RGB", (IN(s), IN(s)), CREAM); bd = ImageDraw.Draw(box)
    e = IN(0.3); ex, ey = IN(0.08) + e // 2, IN(s) // 2
    bd.ellipse((ex - e // 2, ey - e // 2, ex + e // 2, ey + e // 2), fill=ICE, outline=DINK, width=2)
    bd.ellipse((ex - e // 4, ey - e // 3, ex + e // 8, ey + e // 6), fill=OCHRE)   # a land patch
    dia = REL[planet] * e
    if dia < IN(0.55): px = IN(0.66); py = ey
    else: px = IN(0.47) + dia / 2; py = ey
    bd.ellipse((px - dia / 2, py - dia / 2, px + dia / 2, py + dia / 2), fill=PCOL[planet], outline=DINK, width=2)
    c.paste(box, (IN(x), IN(y))); d.rectangle((IN(x), IN(y), IN(x + s), IN(y + s)), outline=DINK, width=max(1, int(PT(1.0))))
    cap_t = f"Earth and {'our Moon' if planet == 'Moon' else planet}, sizes to scale"
    f = SC(8); bg = bgcol(c, x, y + s + 0.03, x + s, y + s + 0.18); col = pick(bg)
    right = (x + s / 2) > (12.875 if x > 8.625 else 4.375)
    tx = x + s if right else x
    d.text((IN(tx), IN(y + s + 0.15)), cap_t, font=f, fill=col, anchor="rs" if right else "ls"); cap(x, cap_t)
    tw = f.getlength(cap_t) / DPI; x0 = tx - tw if right else tx
    rect(f"S{CUR[0]:02d} size", min(x, x0), y, max(x + s, x0 + tw), y + s + 0.18, "box")
def pagenum(c, n, side):
    f = F(400, 10); y = 8.625 - 0.4
    x = 0.125 + 0.4 if side == "L" else 17.125 - 0.4
    bg = bgcol(c, x - 0.15, y - 0.15, x + 0.15, y + 0.03); col = pick(bg)
    ImageDraw.Draw(c).text((IN(x), IN(y)), str(n), font=f, fill=col, anchor="ls" if side == "L" else "rs")

# ---------- art: crop to the spread ratio, fix S13/S15, upscale (free method: Lanczos + mild unsharp mask) ----------
def disc_mask(size, feather=1.5):
    m = Image.new("L", (size * 4, size * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    return m.resize((size, size), Image.LANCZOS).filter(ImageFilter.GaussianBlur(feather))
def fix15(im):
    """Jupiter shown at the soccer ball's size (both are 'model' objects in the same picture)"""
    a = np.asarray(im).astype(np.int16); rng = np.random.default_rng(15)
    cx, cy, r = 507, 480, 153
    jup = im.crop((cx - r, cy - r, cx + r, cy + r))
    yy, xx = np.mgrid[0:im.height, 0:im.width]; inside = (xx - cx) ** 2 + (yy - cy) ** 2 <= (r + 3) ** 2
    ring = ((xx - cx) ** 2 + (yy - cy) ** 2 > (r + 6) ** 2) & ((xx - cx) ** 2 + (yy - cy) ** 2 < (r + 30) ** 2) & (yy < 640)
    samp = a[ring]; med = np.median(samp, axis=0); sd = samp.std(axis=0).clip(0, 6)
    a[inside] = (med + rng.normal(0, 1, (inside.sum(), 3)) * sd).clip(0, 255)
    out = Image.fromarray(a.astype(np.uint8)); d = 200
    j = jup.resize((d, d), Image.LANCZOS); out.paste(j, (cx - d // 2, 505 - d // 2), disc_mask(d))
    return out
def fix13(im):
    """Moon disc +13%; Haumea long axis to 0.976 of Pluto (2,322 vs 2,380 km, Planetary Society; NASA gives Pluto 2,377)"""
    out = im.copy()
    # Haumea: blank its box with empty sky from just below, then paste it back at 0.94
    hx0, hy0, hx1, hy1 = 432, 660, 545, 719
    ha = im.crop((hx0, hy0, hx1, hy1)); out.paste(im.crop((hx0, 742, hx1, 742 + hy1 - hy0)), (hx0, hy0))
    m = Image.new("L", ha.size, 0); ImageDraw.Draw(m).ellipse((3, 3, ha.width - 4, ha.height - 4), fill=255); m = m.filter(ImageFilter.GaussianBlur(1.2))
    s = 0.94; hs = ha.resize((int(ha.width * s), int(ha.height * s)), Image.LANCZOS); ms_ = m.resize(hs.size, Image.LANCZOS)
    out.paste(hs, (488 - hs.width // 2, 689 - hs.height // 2), ms_)
    # Moon
    cx, cy, r = 121, 685, 68; moon = im.crop((cx - r, cy - r, cx + r, cy + r)); d = int(round(2 * r * 1.13))
    out.paste(moon.resize((d, d), Image.LANCZOS), (cx - d // 2 - 2, cy - d // 2), disc_mask(d))
    return out
# the Sun's lower edge is cut flat in S1 and S2: mirror its upper part about the centre line (inches: centre y, mirror from y, x width)
SUNFIX = {1: (6.0, 7.0, 1.35), 2: (4.6, 7.55, 5.2)}
def sunfix(im, cy, y0, xw):
    src_top = 2 * cy - PH / DPI; src_bot = 2 * cy - y0
    src = im.crop((0, IN(src_top), IN(xw), IN(src_bot))).transpose(Image.FLIP_TOP_BOTTOM)
    m = Image.new("L", src.size, 255); md = ImageDraw.Draw(m); f = IN(0.25)
    for i in range(f): md.line((0, i, src.width, i), fill=int(255 * i / f))
    for i in range(IN(0.15)): md.line((src.width - 1 - i, 0, src.width - 1 - i, src.height), fill=int(255 * i / IN(0.15)))
    im.paste(src, (0, IN(y0)), m); return im
def art(n, name=None):
    name = name or {1: "S1-v1", 3: "S3-v2", 7: "S7-v2", 10: "S10-v2", 14: "S14-v2", 15: "S15-v2", 16: "S16-v2"}.get(n, f"S{n}-v1")
    cp = os.path.join(CACHE, f"{name}.png")
    if os.path.exists(cp): return Image.open(cp).convert("RGB")
    im = Image.open(os.path.join(ART, f"solar-{name}.png")).convert("RGB")
    if n == 15: im = fix15(im)
    if n == 13: im = fix13(im)
    r = SW / PH; w, h = im.size
    if w / h > r: nw = h * r; box = ((w - nw) / 2, 0, (w + nw) / 2, h)
    else: nh = w / r; box = (0, (h - nh) / 2, w, (h + nh) / 2)
    im = im.crop(tuple(int(round(v)) for v in box)).resize((SW, PH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    if n in SUNFIX: im = sunfix(im, *SUNFIX[n])
    im.save(cp); return im
def A2S(n, x, y):
    """art pixel (original file) -> spread inches"""
    w, h = (1774, 887) if n in (1, 18) else (1536, 1024); r = 17.25 / 8.75
    if w / h > r: nw = h * r; ox, oy, sc = (w - nw) / 2, 0, h / 8.75
    else: nh = w / r; ox, oy, sc = 0, (h - nh) / 2, w / 17.25
    return (x - ox) / sc, (y - oy) / sc

# ---------- spreads ----------
B = lambda n, h: next(b for b in SPR[n]["boxes"] if b["head"].startswith(h))
def M(n, a, b=None): return SPR[n]["main"][a:b]
def how(n): return B(n, "HOW DO WE KNOW")["rows"][0]
def fb(n, h="FACT BOX"): b = B(n, h); return b["head"], b["rows"]
T = lambda n: SPR[n]["title"]
def S(n):
    CUR[0] = n; c = art(n)
    if n == 1:
        title(c, 0.75, 0.7, T(1)); text(c, 0.75, 1.55, M(1, 0, 2), w=4.6)
        text(c, 5.05, 5.95, M(1, 2, 3), w=2.95, tag="main-b")
        y = text(c, 9.45, 5.35, M(1, 3, 5), tag="main-c"); text(c, 9.45, y + 0.08, SPR[1]["notes"], tag="note")
        h, r = fb(1); factbox(c, 13.4, 6.75, 3.1, h, r, yb=8.1)
        for t, x, y in (("Sun", 0.62, 3.25), ("Mercury", 1.82, 5.95), ("Venus", 2.88, 5.75), ("Earth", 4.3, 5.52), ("Mars", 5.8, 5.22),
                        ("Asteroid belt", 6.85, 4.82), ("Jupiter", 10.52, 2.92), ("Saturn", 12.7, 4.62), ("Uranus", 14.5, 4.3), ("Neptune", 15.82, 3.88)):
            label(c, x, y, t, anchor="ls" if t == "Sun" else "ms")
        label(c, 16.6, 4.3, "Kuiper Belt", anchor="rs"); label(c, 0.62, 8.05, B(1, "MAP")["rows"][1], anchor="ls")
    elif n == 2:
        title(c, 5.25, 0.7, T(2), w=2.7); text(c, 5.25, 1.55, M(2, 0, 3), w=2.75)
        text(c, 9.45, 0.75, M(2, 3, 6), tag="main-b")
        h, r = fb(2); y = factbox(c, 13.4, 0.75, 3.1, h, r)
        factbox(c, 13.4, y + 0.15, 3.1, "KEEP YOUR EYES SAFE", B(2, "KEEP")["rows"], fill=PAPER, tag="safety")
        panel(c, 4.9, 6.9, how(2))
    elif n in (3, 4, 9):
        title(c, 0.75, 0.7, T(n)); y = text(c, 0.75, 1.55, M(n, 0))
        panel(c, 0.75, 6.9, how(n)); h, r = fb(n)
        if n == 3:
            factbox(c, 13.4, 5.95, 3.1, h, r, yb=8.1); label(c, 10.25, 7.85, "Sunny side"); label(c, 15.65, 3.62, "Dark side"); sizeicon(c, 15.5, 0.75, "Mercury")
        elif n == 4:
            factbox(c, 4.6, 5.75, 3.1, h, r, yb=8.1); sizeicon(c, 15.5, 0.75, "Venus")
        else:
            factbox(c, 4.6, 5.75, 3.1, h, r, yb=8.1); sizeicon(c, 7.0, 0.75, "Jupiter"); label(c, 14.05, 7.95, "Great Red Spot", pill=True)
    elif n == 5:
        title(c, 9.45, 0.7, T(5)); text(c, 9.45, 1.55, M(5, 0)); panel(c, 9.45, 6.9, how(5))
        h, r = fb(5); factbox(c, 13.4, 5.95, 3.1, h, r, yb=8.1)
        label(c, 4.25, 7.85, "Earth"); label(c, 14.85, 3.45, "Moon"); label(c, 14.85, 5.85, "Moon distance not to scale")
    elif n == 6:
        title(c, 0.75, 0.7, T(6)); text(c, 0.75, 1.55, M(6, 0)); panel(c, 1.9, 6.9, how(6), w=2.95)
        h, r = fb(6); factbox(c, 4.95, 6.5, 3.05, h, r, yb=8.1); sizeicon(c, 7.0, 0.75, "Moon")
    elif n == 7:
        title(c, 0.75, 0.7, T(7)); text(c, 0.75, 1.55, M(7, 0, 3)); h, r = fb(7); y = factbox(c, 4.75, 0.65, 3.1, h, r)
        text(c, 4.6, y + 0.12, M(7, 3), w=3.4, tag="main-b"); panel(c, 9.45, 6.9, how(7))
        label(c, 4.45, 7.85, "Olympus Mons"); label(c, 4.45, 8.08, "Height not to scale"); sizeicon(c, 15.5, 6.75, "Mars")
    elif n == 8:
        y = title(c, 0.75, 2.95, T(8)); text(c, 0.75, y, M(8, 0)); panel(c, 9.45, 6.9, how(8))
        h, r = fb(8); factbox(c, 13.4, 6.7, 3.1, h, r, yb=8.1); label(c, 13.35, 6.32, "Ceres")
        label(c, 9.45, 6.62, "Rocks shown much closer together than they are", anchor="ls")
    elif n == 10:
        title(c, 0.75, 0.7, T(10)); text(c, 0.75, 1.55, M(10, 0, 3)); text(c, 4.6, 1.55, M(10, 3), tag="main-b")
        panel(c, 9.45, 6.9, how(10)); h, r = fb(10); factbox(c, 13.4, 5.75, 3.1, h, r, yb=8.1)
        label(c, 10.2, 5.4, "Rings", pill=True); label(c, 3.9, 8.1, "Seen from the side"); sizeicon(c, 15.5, 0.6, "Saturn")
    elif n == 11:
        title(c, 0.75, 0.7, T(11), w=3.6); text(c, 0.75, 1.55, M(11, 0)); h, r = fb(11); factbox(c, 4.6, 0.75, 3.1, h, r)
        panel(c, 0.75, 6.9, how(11)); label(c, 10.05, 4.62, "Axis"); sizeicon(c, 15.5, 0.75, "Uranus")
    elif n == 12:
        title(c, 9.45, 0.7, T(12)); text(c, 9.45, 1.55, M(12, 0, 3)); text(c, 13.2, 1.55, M(12, 3), tag="main-b")
        panel(c, 9.45, 6.9, how(12)); h, r = fb(12); factbox(c, 13.4, 6.5, 3.1, h, r, yb=8.1); sizeicon(c, 0.75, 6.8, "Neptune")
    elif n == 13:
        y = title(c, 0.75, 0.7, T(13), w=7.25); text(c, 0.75, y, M(13, 0, 3)); text(c, 4.6, y, M(13, 3), tag="main-b")
        panel(c, 9.45, 6.9, how(13)); h, r = fb(13); factbox(c, 13.4, 6.55, 3.1, h, r, yb=8.1); sizeicon(c, 15.5, 0.75, "Pluto")
        for t, ax in (("Moon", 121), ("Pluto", 252), ("Eris", 368), ("Haumea", 488), ("Makemake", 591), ("Ceres", 662)):
            label(c, A2S(13, ax, 0)[0], 7.45, t)
        label(c, 4.1, 7.88, "Distances not to scale")
    elif n == 14:
        y = title(c, 0.75, 0.7, T(14), w=7.25); text(c, 0.75, y, M(14, 0, 1)); text(c, 4.6, y, M(14, 1, 2), tag="main-b")
        text(c, 0.75, 4.85, M(14, 2, 4), tag="main-c"); text(c, 4.6, 4.85, M(14, 4), tag="main-d")
        h, r = fb(14); factbox(c, 0.75, 6.8, 3.1, h, r, yb=8.1); panel(c, 4.6, 6.9, how(14))
        label(c, 12.7, 1.38, "Kuiper Belt"); label(c, 12.9, 7.68, "Oort Cloud (possible)")
    elif n == 15:
        title(c, 0.75, 0.7, T(15)); text(c, 0.75, 1.55, M(15, 0, 2)); y = text(c, 4.6, 1.55, M(15, 2), tag="main-b")
        text(c, 4.6, y + 0.08, SPR[15]["notes"][:1], tag="note", w=2.6)
        b = B(15, "FACT BOX"); rows = [r.split(" | ") for r in b["rows"]]
        table(c, 9.4, 0.7, rows[0], "PLANET MODEL", rows[1:], [1.0, 1.75, 2.0])
        label(c, 9.4, 8.05, SPR[15]["notes"][1], anchor="ls")
    elif n == 16:
        title(c, 0.75, 0.7, T(16)); text(c, 0.75, 1.55, M(16, 0)); text(c, 4.6, 1.55, SPR[16]["notes"], tag="note")
        b = B(16, "FACT BOX"); rows = [r.split(" | ") for r in b["rows"][1:]]
        table(c, 9.4, 0.6, rows[0], "SPACE TRAVEL", rows[1:], [1.15, 2.25, 3.0], pre=b["rows"][:1])
        label(c, 2.25, 7.95, "Earth"); label(c, 4.6, 6.22, "Moon"); label(c, 6.95, 7.45, "Mars"); label(c, 15.9, 6.98, "Pluto")
    elif n == 17:
        title(c, 9.45, 0.7, T(17)); text(c, 9.45, 1.55, M(17, 0, 3)); text(c, 13.15, 1.55, M(17, 3), w=3.4, tag="main-b")
        panel(c, 4.7, 4.27, how(17)); h, r = fb(17); factbox(c, 9.45, 4.35, 3.1, h, r)
        label(c, 2.3, 4.62, "South Africa"); label(c, 13.15, 7.95, "Australia")
    elif n == 19:
        title(c, 9.45, 0.7, T(19), w=7.0); y = text(c, 9.45, 1.55, M(19, 0))
        factbox(c, 9.45, y + 0.15, 3.4, "KEEP YOUR EYES SAFE", B(19, "KEEP")["rows"], fill=PAPER, tag="safety")
        y = factbox(c, 13.3, 1.55, 3.1, "TRY THIS", B(19, "TRY")["rows"], tag="try")
        h, r = fb(19); factbox(c, 13.3, y + 0.15, 3.1, h, r)
    return c
QUIZ_ORDER = [0, 1, 4, 5, 2, 3, 6, 7]   # reading order: left page Sun, Venus, Saturn, Uranus; right page Mars, Jupiter, Moon, comet
ICON_C = [(3.0, 3.35), (6.25, 3.35), (2.6, 6.2), (5.85, 6.2), (11.0, 3.35), (14.25, 3.35), (11.0, 6.2), (14.25, 6.2)]  # Sun Venus Saturn Uranus Mars Jupiter Moon comet
def S20():
    CUR[0] = 20; a = art(20)
    arr = np.asarray(a.crop((IN(8.3), IN(0.2), IN(9.0), IN(1.8)))).reshape(-1, 3); med = np.median(arr, axis=0)
    rng = np.random.default_rng(20); bg = np.clip(med + rng.normal(0, 2.2, (PH, SW, 3)), 0, 255).astype(np.uint8)
    c = Image.fromarray(bg).filter(ImageFilter.GaussianBlur(0.6)); grey = np.asarray(a.convert("L"))
    y = title(c, 0.75, 0.7, T(20), w=7.25); text(c, 0.75, y, M(20, 0, 1), w=3.6)
    text(c, 9.45, 0.75, M(20, 1, 2), w=3.4, tag="main-b"); text(c, 13.2, 0.75, M(20, 2, 3), w=3.4, tag="main-c")
    qs = B(20, "QUIZ")["rows"]; ans = [s.strip() for s in B(20, "ANSWER")["rows"][0].split(" · ")]
    qs = [qs[i] for i in QUIZ_ORDER]; ans = [ans[i] for i in QUIZ_ORDER]
    cols = [(2.45, 2.4), (6.05, 2.4), (2.45, 5.1), (6.05, 5.1), (10.9, 2.4), (14.5, 2.4), (10.9, 5.1), (14.5, 5.1)]
    for k, ((ex, ey), (nx, ny)) in enumerate(zip(ICON_C, cols)):
        # auto-centre on the black ring
        x0, y0 = IN(ex - 1.5), IN(ey - 1.5); win = grey[y0:y0 + IN(3.0), x0:x0 + IN(3.0)] < 70
        ys, xs = np.nonzero(win); cx, cy = x0 + (xs.min() + xs.max()) / 2, y0 + (ys.min() + ys.max()) / 2; r = max(xs.max() - xs.min(), ys.max() - ys.min()) / 2 + IN(0.03)
        ic = a.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))); d = IN(1.55); ic = ic.resize((d, d), Image.LANCZOS)
        c.paste(ic, (IN(nx) - d // 2, IN(ny)), disc_mask(d, 2))
        rect(f"S20 icon{k}", nx - 0.78, ny, nx + 0.78, ny + 1.55, "art")
        text(c, nx - 1.55, ny + 1.62, [f"{k + 1}. {qs[k]}"], w=3.1, size=14, lead=18, tag=f"q{k + 1}", align="l")
    text(c, 0.75, 7.55, M(20, 3), w=3.6, tag="main-d")
    # upside-down answer box, right page bottom
    box = Image.new("RGB", (IN(6.6), IN(0.95)), CREAM); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle((0, 0, box.width - 1, box.height - 1), radius=IN(0.1), outline=DINK, width=max(1, int(PT(1.5))))
    bd.text((IN(0.14), IN(0.14) + PT(12)), "ANSWERS", font=SC(12), fill=INK, anchor="ls")
    lines = wrap("   ".join(f"{i + 1}. {t}" for i, t in enumerate(ans)), F(400, 13), IN(6.3)); yy = IN(0.14) + PT(16)
    for ln in lines: yy += PT(17); bd.text((IN(0.14), yy), ln, font=F(400, 13), fill=INK, anchor="ls")
    c.paste(box.rotate(180), (IN(9.45), IN(8.1 - 0.95))); rect("S20 answers", 9.45, 7.15, 16.05, 8.1, "box")
    cap(10, "ANSWERS (upside down): " + "; ".join(f"{i + 1}. {t}" for i, t in enumerate(ans)))
    return c
def S18():
    """HOLD: the real spread 18 picture is not in Drive yet, and one line waits on the consent decision (D-030)."""
    CUR[0] = 18; c = Image.new("RGB", (SW, PH), SPACE); d = ImageDraw.Draw(c)
    y = title(c, 0.75, 0.7, T(18), w=7.25)
    keep = [m for m in M(18, 0) if "Anderson" not in m and not m.startswith("It is formed")]
    text(c, 0.75, y, keep[:3]); text(c, 4.6, y, keep[3:], tag="main-b")
    h, r = fb(18); factbox(c, 13.4, 6.5, 3.1, h, r, yb=8.1)
    d.rounded_rectangle((IN(9.45), IN(1.0), IN(16.4), IN(5.9)), radius=IN(0.15), outline=RUST, width=IN(0.04))
    for i, t in enumerate(("REVIEW BUILD: SPREAD 18 ON HOLD", "The picture for this spread is not in Drive yet.", "One line about the Emu in the Sky waits", "for a consent decision. Not for KDP.")):
        d.text((IN(12.925), IN(2.6) + i * PT(30)), t, font=SC(16) if i == 0 else F(500, 17), fill=CREAM, anchor="ms")
    return c
def spread(n):
    c = S20() if n == 20 else (S18() if n == 18 else S(n))
    pagenum(c, 2 * n + 2, "L"); pagenum(c, 2 * n + 3, "R"); return c

# ---------- single pages (p1-3, p44-48) ----------
# right page: trim x 0..8.5 (gutter at 0); left page: trim x 0.125..8.625 (gutter at 8.625). text-safe x 0.625..8.0 on both
def page(color=PAPER): return Image.new("RGB", (PW, PH), color)
def lockup(kind, w_in):
    L = Image.open(os.path.join(BRAND, f"acacia-lantern-discover-{kind}.png")).convert("RGBA"); w = IN(w_in)
    return L.resize((w, int(L.height * w / L.width)), Image.LANCZOS)
def spot(name, w_in, bg=None):
    im = Image.open(os.path.join(ART, f"solar-{name}.png")).convert("RGB"); s = IN(w_in); im = im.resize((s, int(im.height * s / im.width)), Image.LANCZOS)
    if bg is None: return im
    a = np.asarray(im).astype(np.float32); k = max(4, s // 40)
    g = np.median(np.concatenate([a[:k, :k].reshape(-1, 3), a[:k, -k:].reshape(-1, 3), a[-k:, :k].reshape(-1, 3), a[-k:, -k:].reshape(-1, 3)]), axis=0)
    return Image.fromarray(np.clip(a / g * np.array(bg, np.float32), 0, 255).astype(np.uint8))
def ptext(p, x, y, t, f, col=INK, anchor="ls"): ImageDraw.Draw(p).text((IN(x), IN(y)), t, font=f, fill=col, anchor=anchor)
def p1():
    PGFIX[0] = 1; p = page(PAPER); cx = 4.25 + 0.0
    sp = spot("SP1-v1", 4.2, PAPER).crop((0, IN(0.9), IN(4.2), IN(3.3))); p.paste(sp, (IN(cx) - sp.width // 2, IN(3.0)))
    for i, t in enumerate(("Our Solar System,", "Planet by Planet")): ptext(p, cx, 1.55 + i * 0.78, t, SC(46), INK, "ms"); cap(0, t)
    ptext(p, cx, 6.05, smart("Explore the worlds around our Sun."), F(400, 17, True), INK, "ms"); cap(0, "Explore the worlds around our Sun.")
    L = lockup("stacked", 1.6); p.paste(L, (IN(cx) - L.width // 2, IN(8.625 - 0.7) - L.height), L)
    return p
MS2 = [l.strip() for l in ms.section("Page 2").split("\n") if l.strip()][1:]
COPY = [TITLE, ""] + [ms.clean(l) for l in MS2] + ["No part of this book implies endorsement by NASA or ESA.", "",
        "Copyright \u00a9 2026 Acacia Lantern Publishing. All rights reserved.", "Published by Acacia Lantern Discover. For ages 5 to 8.", "Text set in Alegreya."]
def p2():
    PGFIX[0] = 2; p = page(PAPER); f = F(400, 10); y = 8.625 - 0.7 - 15 / 72 * (len(COPY) - 1)
    for t in COPY:
        if t: ptext(p, 0.75, y, smart(t), F(600, 10) if t == TITLE else f); cap(0, t)
        y += 15 / 72
    return p
CONTENTS = [(SPR[n]["title"], 2 * n + 2) for n in range(1, 21)] + [("Glossary", 44), ("Index", 46), ("How we checked this book", 47), ("About us", 48)]
def p3():
    PGFIX[0] = 3; p = page(PAPER); d = ImageDraw.Draw(p)
    sp = spot("SP2-v1", 7.0, PAPER); band = sp.crop((0, int(sp.height * 0.40), sp.width, int(sp.height * 0.60))); p.paste(band, (IN(0.75), IN(0.6)))
    ptext(p, 0.75, 2.35, "Contents", SC(30)); cap(0, "Contents"); f = F(400, 13); y0 = 2.85
    for i, (t, n) in enumerate(CONTENTS):
        col, row = divmod(i, 12); x = 0.75 + col * 3.75; y = y0 + row * 0.42
        ptext(p, x, y, smart(t), f); ptext(p, x + 3.35, y, str(n), f, anchor="rs"); cap(0, f"{t} {n}")
        tw = f.getlength(smart(t)) / DPI + 0.08; xx = x + tw
        while xx < x + 3.35 - f.getlength(str(n)) / DPI - 0.12: d.ellipse((IN(xx), IN(y - 0.03), IN(xx) + 3, IN(y - 0.03) + 3), fill=INK); xx += 0.09
    return p
GLOSS = [l.split(" | ") for l in ms.section("Pages 44-45").split("\n") if " | " in l]
def gloss(pg, items, head):
    PGFIX[0] = pg; p = page(PAPER); x = 0.75 if pg % 2 == 0 else 0.625; y = 0.9
    if head: ptext(p, x, 1.15, "Glossary", SC(30)); cap(0, "Glossary"); y = 1.7
    f, fb = F(400, 13), F(700, 13)
    for term, dfn in items:
        lines = wrap(smart(f"**{term}** {dfn}"), f, IN(7.2), fb); cap(0, f"{term}: {dfn}")
        for ln in lines:
            y += 18 / 72; segs = ln.split("**"); xx = IN(x)
            for k, sg in enumerate(segs):
                ff = fb if k % 2 else f; ImageDraw.Draw(p).text((xx, IN(y)), sg, font=ff, fill=INK, anchor="ls"); xx += ff.getlength(sg)
        y += 9 / 72
    LOG.append(f"p{pg} glossary ends {y:.2f} in"); assert y < 8.1, y
    return p
INDEX_TERMS = sorted(set([g[0] for g in GLOSS] + ["Sun", "Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto", "Ceres", "Eris", "Haumea", "Makemake",
               "Great Red Spot", "Olympus Mons", "Oort Cloud", "Webb", "Voyager 2", "New Horizons", "Asteroid belt", "Milky Way"]), key=str.lower)
def p46():
    PGFIX[0] = 46; p = page(PAPER); ptext(p, 0.75, 1.15, "Index", SC(30)); cap(0, "Index")
    f, fb = F(400, 12), F(600, 12); entries = []
    for t in INDEX_TERMS:
        stem = t.lower(); pat = re.compile(r"\b" + re.escape(stem.rstrip("s")) + r"(s|es)?\b")
        pages = sorted(pg for pg, ts in PAGETXT.items() if 4 <= pg <= 43 and pat.search(" ".join(ts).lower()))
        if pages: entries.append((t, pages))
    INDEX[:] = entries
    def rng(ps):
        out, a = [], ps[0]
        for b, c in zip(ps, ps[1:] + [None]):
            if c != b + 1: out.append(str(a) if a == b else f"{a}\u2013{b}"); a = c
        return ", ".join(out)
    lines = []
    for t, pages in entries:
        tw = fb.getlength(t) / DPI + 0.08; ls = wrap(rng(pages), f, IN(3.45 - tw))
        lines.append((t, tw, ls[0]))
        for l in ls[1:]: lines.append(("", tw, l))
    half = (len(lines) + 1) // 2
    if lines[half][0] == "": half += 1
    for i, (t, tw, l) in enumerate(lines):
        col = 0 if i < half else 1; row = i if i < half else i - half; x = 0.75 + col * 3.75; y = 1.75 + row * 16 / 72
        if t: ptext(p, x, y, t, fb)
        ptext(p, x + tw, y, l, f)
    for t, pages in entries: cap(0, f"{t} {rng(pages)}")
    end = 1.75 + max(half, len(lines) - half) * 16 / 72
    LOG.append(f"p46 index: {len(entries)} entries, column ends {end:.2f} in"); assert end < 8.1
    return p
INDEX = []
def prose(pg, sec, head):
    PGFIX[0] = pg; p = page(PAPER); x = 0.625 if pg % 2 else 0.75
    paras = [l.strip() for l in ms.section(sec).split("\n\n") if l.strip()][1:]
    paras = [re.sub(r"\s*\(No web[^)]*\)", "", " ".join(q.split())) for q in paras if not q.startswith("(No web")]
    ptext(p, x, 1.15, head, SC(26)); cap(0, head); y = 1.4; f = F(400, 13)
    for q in paras:
        cap(0, q)
        for ln in wrap(smart(q), f, IN(7.2)): y += 18 / 72; ptext(p, x, y, ln, f)
        y += 10 / 72
    return p, y
def p47(): return prose(47, "Page 47", "How we checked this book")[0]
def p48():
    p, y = prose(48, "Page 48", "About Acacia Lantern Discover"); f = F(400, 11)
    for i, t in enumerate(("Text and pictures were created with AI tools and checked by the Acacia Lantern team.", "Acacia Lantern Discover is part of Acacia Lantern Publishing.")):
        ptext(p, 0.75, y + 0.4 + i * 16 / 72, t, f); cap(0, t)
    L = lockup("stacked", 1.8); p.paste(L, (IN(4.25) - L.width // 2, IN(8.625 - 0.75) - L.height), L)
    return p
def halves(c): return c.crop((0, 0, PW, PH)), c.crop((PW, 0, SW, PH))
def book():
    pages = [p1(), p2(), p3()]; PGFIX[0] = 0
    for n in range(1, 21): l, r = halves(spread(n)); pages += [l, r]
    CUR[0] = 0
    pages += [gloss(44, GLOSS[:12], True), gloss(45, GLOSS[12:], False), p46(), p47(), p48()]; PGFIX[0] = 0
    assert len(pages) == 48; return pages

# ---------- cover ----------
SPINE = 48 * 0.002347
BLURB = "Meet the Sun, eight planets and their neighbors, one spread at a time. Children aged 5 to 8 see how big each world is, how long its day lasts and how scientists found out. Every fact was checked against NASA and a second source, and dated. Size charts, a safe sky-watching guide and a quiz make space easy to explore."
def fitimg(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s + 0.5), int(im.height * s + 0.5)), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2; return im.crop((x, y, x + w, y + h))
def front(w, h, bl, bt, br=0):
    im = fitimg(Image.open(os.path.join(ART, "solar-P3-front-cover.png")).convert("RGB"), w, h); d = ImageDraw.Draw(im)
    cx = (bl + w - br) / 2
    d.text((cx, bt + IN(0.5) + PT(64)), "Our Solar System", font=SC(64), fill=CREAM, anchor="ms")
    d.text((cx, bt + IN(0.5) + PT(64) + PT(62)), "Planet by Planet", font=SC(52), fill=OCHRE, anchor="ms")
    LOG.append(f"cover title Chart cream on Deep space {contrast(CREAM, SPACE):.1f}:1; subtitle Ochre {contrast(OCHRE, SPACE):.1f}:1")
    L = lockup("horizontal", 2.6); pad = IN(0.09); lx = int(cx - L.width / 2); ly = int(h - bt - IN(0.42) - L.height)
    d.rounded_rectangle((lx - pad, ly - pad, lx + L.width + pad, ly + L.height + pad), radius=pad, fill=PAPER); im.paste(L, (lx, ly), L)
    return im
def back(w, h, bl, bt):
    im = Image.new("RGB", (w, h), SPACE); d = ImageDraw.Draw(im); x = bl + IN(0.75); f = F(400, 15); y = bt + IN(1.0)
    for ln in wrap(BLURB, f, IN(6.3)): y += PT(22); d.text((x, y), ln, font=f, fill=CREAM, anchor="ls")
    d.text((x, y + PT(34)), "FOR AGES 5 TO 8", font=SC(12), fill=OCHRE, anchor="ls")
    sp = spot("SP2-v1", 7.0, CREAM); band = sp.crop((0, int(sp.height * 0.40), sp.width, int(sp.height * 0.60)))
    by = int(y + PT(60)); d.rounded_rectangle((x - IN(0.1), by - IN(0.1), x + band.width + IN(0.1) - IN(0.0), by + band.height + IN(0.1)), radius=IN(0.1), fill=CREAM)
    im.paste(band, (x, by))
    bx1 = w - IN(0.25); by1 = h - bt - IN(0.25); d.rectangle((bx1 - IN(2.0), by1 - IN(1.2), bx1, by1), fill=PAPER)   # barcode area (KDP prints the barcode here)
    L = lockup("horizontal", 2.2); pad = IN(0.08); ly = int(by1 - L.height)
    d.rounded_rectangle((x - pad, ly - pad, x + L.width + pad, ly + L.height + pad), radius=pad, fill=PAPER); im.paste(L, (x, ly), L)
    return im
def wrapc():
    Bl = IN(0.125); sp = IN(SPINE); Wd = 2 * Bl + 2 * IN(8.5) + sp; H = IN(8.75)
    bk = back(Bl + IN(8.5), H, Bl, Bl); fr = front(IN(8.5) + Bl, H, 0, Bl, Bl)
    im = Image.new("RGB", (Wd, H), SPACE); im.paste(bk, (0, 0)); im.paste(fr, (Wd - fr.width, 0)); return im, Wd / DPI
def save_pdf(imgs, path, res, q=92):
    imgs[0].save(path, save_all=True, append_images=imgs[1:], resolution=res, quality=q); return round(os.path.getsize(path) / 1e6, 2)

if __name__ == "__main__":
    os.makedirs(FIN, exist_ok=True)
    pages = book(); out = {}
    out["interior"] = save_pdf(pages, f"{FIN}/{N}_Paperback-Interior_KDP.pdf", 300)
    W, wi = wrapc(); out["wrap"] = save_pdf([W], f"{FIN}/{N}_Paperback-Cover_KDP.pdf", 300)
    fc = front(IN(8.5), IN(8.5), 0, 0)
    fc.resize((2560, 2560), Image.LANCZOS).save(f"{FIN}/{N}_Kindle-Cover_2560.jpg", quality=90)
    def tr(i, im): return im.crop((0, IN(0.125), IN(8.5), IN(8.625))) if i % 2 == 0 else im.crop((IN(0.125), IN(0.125), PW, IN(8.625)))
    sq = [fc] + [tr(i, p) for i, p in enumerate(pages)]
    out["phone"] = save_pdf([s.resize((1600, 1600), Image.LANCZOS) for s in sq], f"{FIN}/{N}_Phone-PDF.pdf", 188, q=80)
    A4 = (1654, 2339); side = 1496; a4 = []
    for s in sq:
        sh = Image.new("RGB", A4, "white"); x = (A4[0] - side) // 2; y = (A4[1] - side) // 2; sh.paste(s.resize((side, side), Image.LANCZOS), (x, y))
        ImageDraw.Draw(sh).rectangle([x - 1, y - 1, x + side, y + side], outline=(205, 205, 205), width=2); a4.append(sh)
    out["a4"] = save_pdf(a4, f"{FIN}/{N}_Print-at-Home_A4.pdf", 200, q=78)
    import epubgen, alttext
    nav = [(0, "Cover"), (1, "Title page"), (3, "Contents")] + [(pg, t) for t, pg in CONTENTS]
    desc = BLURB
    out.update(epubgen.make(sq, FIN, N, TITLE, PUB, alttext.alts(PAGETXT, ["Our Solar System", "Planet by Planet", "Acacia Lantern Discover"]), desc, nav, 4))
    from pypdf import PdfReader, PdfWriter
    def fix(path, w_in, h_in):
        r = PdfReader(path); w = PdfWriter()
        for pg in r.pages: pg.scale_to(w_in * 72, h_in * 72); w.add_page(pg)
        w.write(path)
    fix(f"{FIN}/{N}_Paperback-Interior_KDP.pdf", 8.625, 8.75); fix(f"{FIN}/{N}_Paperback-Cover_KDP.pdf", round(0.25 + 17 + SPINE, 4), 8.75)
    th = [s.resize((300, 300), Image.LANCZOS) for s in sq]; cols = 7; rows = (len(th) + cols - 1) // cols
    cs = Image.new("RGB", (cols * 310 + 10, rows * 310 + 10), "white")
    for i, t in enumerate(th): cs.paste(t, (10 + (i % cols) * 310, 10 + (i // cols) * 310))
    cs.save(f"{FIN}/{N}_contact-sheet.jpg", quality=85)
    print(out, f"wrap width {wi:.4f} in"); print("\n".join(LOG[-12:]))
