"""Paperback full-wrap cover for The Big Lantern Activity Book (8.5 x 11 in, 120 pp, white paper, black ink).
Front art: activity-COVER-FRONT-v2.png, back art: activity-COVER-BACK-v1.png (ChatGPT, kept 16 Dec)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W_ = "/home/user/work/activity"; FONTS = "/home/claude/lantern-publishing/companies/play/titles/big-lantern-activity-book/build/fonts"
LOCK = "/home/claude/lantern-publishing/hq/brand/companies/play/acacia-lantern-play-horizontal.png"
DPI = 300; PX = lambda i: int(round(i * DPI))
PAGES = int(sys.argv[1]) if len(sys.argv) > 1 else 120
SPINE = round(PAGES * 0.002252, 5)            # white paper, black ink (KDP)
TW, TH, BL = 8.5, 11.0, 0.125
WRAP_W, WRAP_H = BL + TW + SPINE + TW + BL, BL + TH + BL
BLACK = (0, 0, 0); BLUE = (42, 93, 176); BRICK = (181, 67, 47); YEL = (245, 196, 0)
BD = lambda s: ImageFont.truetype(f"{FONTS}/AlegreyaSans-Bold.ttf", s)
MD = lambda s: ImageFont.truetype(f"{FONTS}/AlegreyaSans-Medium.ttf", s)
RG = lambda s: ImageFont.truetype(f"{FONTS}/AlegreyaSans-Regular.ttf", s)

def load(f):
    a = Image.open(f).convert("RGB"); n = np.array(a).astype(int)
    bg = tuple(int(v) for v in np.median(n[:40].reshape(-1, 3), 0))
    m = np.abs(n - bg).sum(2) > 40; ys, xs = np.where(m)
    return a, bg, (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)

def paste_art(canvas, src, box, bg, target_h, centre_x, top):
    pad = 24; x0, y0, x1, y1 = box; crop = src.crop((max(0, x0 - pad), max(0, y0 - pad), min(src.width, x1 + pad), min(src.height, y1 + pad)))
    n = np.array(crop).astype(int); near = np.abs(n - np.array(bg)).sum(2) < 36
    n[near] = PAPER; crop = Image.fromarray(n.clip(0, 255).astype("uint8"))   # art paper -> canvas paper, no seam
    s = target_h / crop.height; im = crop.resize((round(crop.width * s), round(crop.height * s)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    # feathered mask so the art's paper melts into the canvas paper
    m = Image.new("L", im.size, 0); f = int(pad * s * 0.8)
    ImageDraw.Draw(m).rectangle((f, f, im.width - f, im.height - f), fill=255); m = m.filter(ImageFilter.GaussianBlur(f / 2))
    canvas.paste(im, (centre_x - im.width // 2, top), m); return (centre_x - im.width // 2, top, centre_x - im.width // 2 + im.width, top + im.height), s

def ctext(d, cx, y, text, font, fill):
    w = font.getlength(text); d.text((cx - w / 2, y), text, font=font, fill=fill); return font.getbbox(text)

fsrc, fbg, fbox = load(f"{W_}/art/COVER-FRONT-v2.png")
bsrc, bbg, bbox_ = load(f"{W_}/art/COVER-BACK-v1.png")
PAPER = fbg
W, H = PX(WRAP_W), PX(WRAP_H)
im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
fx0 = PX(BL + TW + SPINE); fcx = fx0 + PX(TW / 2)      # front panel trim left, centre
bx0 = PX(BL); bcx = bx0 + PX(TW / 2)
TOP = PX(BL)                                           # trim top

# ---------- front ----------
art_top, art_h = TOP + PX(3.05), PX(6.45)
abox, s = paste_art(im, fsrc, fbox, fbg, art_h, fcx, art_top)
assert abox[3] <= TOP + PX(TH * 0.88), "art runs into the bottom strip"
assert abox[0] >= fx0 + PX(0.375) and abox[2] <= fx0 + PX(TW - 0.375), "art outside the safe area"
F1 = BD(PX(0.95)); y = TOP + PX(0.5)
ctext(d, fcx, y, "The Big Lantern", F1, BLUE); y += PX(1.0)
ctext(d, fcx, y, "Activity Book", F1, BRICK); y += PX(1.12)
ctext(d, fcx, y, "100 Puzzles Around the World", MD(PX(0.42)), BLACK)
for t, f in (("The Big Lantern", F1), ("Activity Book", F1)): assert f.getlength(t) < PX(TW - 1.0), "title too wide"
assert y + PX(0.5) < art_top + PX(0.3), "subtitle runs into the art"
# bottom strip (12%): Ages pill left, Play lockup right
sy0 = TOP + PX(TH * 0.88); sy1 = TOP + PX(TH) - PX(0.5)
pf = BD(PX(0.34)); pt = "Ages 4 to 8"; pw = pf.getlength(pt) + PX(0.5); ph = PX(0.62)
px0 = fx0 + PX(0.6); py0 = (sy0 + sy1) // 2 - ph // 2
d.rounded_rectangle((px0, py0, px0 + pw, py0 + ph), radius=ph // 2, fill=YEL, outline=BLACK, width=PX(0.025))
bb = pf.getbbox(pt); d.text((px0 + PX(0.25), py0 + (ph - (bb[3] - bb[1])) // 2 - bb[1]), pt, font=pf, fill=BLACK)
L = Image.open(LOCK); lh = PX(0.62); L = L.resize((round(L.width * lh / L.height), lh), Image.LANCZOS)
im.paste(L, (fx0 + PX(TW - 0.6) - L.width, (sy0 + sy1) // 2 - lh // 2), L)
assert px0 + pw + PX(0.3) < fx0 + PX(TW - 0.6) - L.width, "strip items overlap"

# ---------- back ----------
gbox, _ = paste_art(im, bsrc, bbox_, bbg, PX(2.2), bcx + PX(0.5), TOP + PX(0.6))
BLURB = [("Ten places. 100 puzzles. One little firefly!", True),
 ("Join Glim as you explore farms, rainforests, cities, deserts and beyond. Count hidden objects, untangle mazes, crack patterns, match shadows, finish pictures and discover your favourite puzzles.", False),
 ("Look for the flames to choose from three levels of challenge. Take a colouring break whenever you like, and celebrate your discoveries with your very own Puzzle Explorer certificate.", False),
 ("For grown-ups: suitable for ages 4 to 8, with answers at the back.", False)]
def wrap(text, font, maxw):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if font.getlength(t) <= maxw: line = t
        else: out.append(line); line = w
    return out + [line]
x = bx0 + PX(0.9); maxw = PX(TW - 1.8); y = gbox[3] + PX(0.35)
for text, head in BLURB:
    f = BD(PX(0.38)) if head else RG(PX(0.27)); lead = int(f.size * (1.25 if head else 1.42))
    col = BLUE if head else BLACK
    if text.startswith("For grown-ups"): f = MD(PX(0.24)); lead = int(f.size * 1.4)
    for ln in wrap(text, f, maxw): d.text((x, y), ln, font=f, fill=col); y += lead
    y += PX(0.22)
blurb_bottom = y
# barcode area: 2 x 1.2 in, 0.25 in in from the trim at the bottom right of the back
bar = (bx0 + PX(TW - 0.25 - 2.0), TOP + PX(TH - 0.25 - 1.2), bx0 + PX(TW - 0.25), TOP + PX(TH - 0.25))
# lockup bottom left
L2 = Image.open(LOCK); lh2 = PX(0.5); L2 = L2.resize((round(L2.width * lh2 / L2.height), lh2), Image.LANCZOS)
lx, ly = bx0 + PX(0.9), TOP + PX(TH - 0.6) - lh2; im.paste(L2, (lx, ly), L2)
assert blurb_bottom < bar[1] - PX(0.2) and blurb_bottom < ly - PX(0.2), "blurb runs into the barcode area or lockup"
assert lx + L2.width + PX(0.2) < bar[0], "lockup overlaps the barcode area"
# keep the barcode area plain paper
assert np.abs(np.array(im.crop(bar)).astype(int) - np.array(PAPER)).max() < 30, "barcode area not plain"

# ---------- spine ----------
sx0, sx1 = PX(BL + TW), PX(BL + TW + SPINE)
st = "The Big Lantern Activity Book   ·   Acacia Lantern Play"
sf = BD(int((sx1 - sx0 - 2 * PX(0.0625)) * 0.95))
while sf.getbbox(st)[3] - sf.getbbox(st)[1] > (sx1 - sx0) - 2 * PX(0.0625) - 4: sf = BD(sf.size - 1)
tw = int(sf.getlength(st)); bb = sf.getbbox(st); th = bb[3] - bb[1]
lab = Image.new("RGBA", (tw + 10, th + 10), (0, 0, 0, 0)); ImageDraw.Draw(lab).text((5, 5 - bb[1]), st, font=sf, fill=BLACK)
lab = lab.rotate(-90, expand=True)
assert lab.height < PX(TH - 1.0), "spine text too long"
im.paste(lab, ((sx0 + sx1) // 2 - lab.width // 2, PX(WRAP_H / 2) - lab.height // 2), lab)
spine_ink = np.where((np.array(im.crop((sx0 - 2, 0, sx1 + 2, H))).astype(int).sum(2) < 200).any(0))[0]
assert spine_ink.min() >= 2 + PX(0.0625) - 3 and spine_ink.max() <= (sx1 - sx0) + 2 - PX(0.0625) + 3, "spine text too close to a fold"

N = "The-Big-Lantern-Activity-Book"
out = f"{W_}/final/{N}_Paperback-Cover_{WRAP_W:.3f}x{WRAP_H:.2f}.pdf"
im.save(out, "PDF", resolution=DPI)
im.resize((W // 4, H // 4), Image.LANCZOS).save(f"{W_}/cover-check.png")
print(out, f"spine {SPINE} in, wrap {WRAP_W:.5f} x {WRAP_H} in, {W}x{H}px, art scale front {s:.2f} (≈{1024 / 8.5 * 1:.0f} ppi native over 8.5 in)")
