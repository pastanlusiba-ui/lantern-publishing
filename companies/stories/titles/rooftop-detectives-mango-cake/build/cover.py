"""Paperback cover wrap and Kindle cover for The Rooftop Detectives. Front art: rooftop-COVER-v3.png (ChatGPT, kept at G4)."""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ART = "/home/user/work/rooftop/art/COVER-v3.png"
FIN = "/home/user/work/rooftop/final"; FONTS = "/home/user/fonts"
BRAND = "/home/claude/lantern-publishing/hq/brand/companies/stories"
HEADS = "/home/user/work/rooftop/heads"
N = "The-Rooftop-Detectives-Missing-Mango-Cake"
DPI = 300
PURPLE = (112, 76, 150); TEAL = (88, 118, 120); CREAM = (253, 235, 205)
pages = json.load(open(f"{FIN}/layout.json"))["pages"]; pages += pages % 2   # KDP counts an even number of pages
SPINE = round(pages * 0.0025, 4)                                            # cream paper
TRIM_W, TRIM_H, BL = 5.5, 8.5, 0.125
WRAP_W = BL + TRIM_W + SPINE + TRIM_W + BL; WRAP_H = BL + TRIM_H + BL
SC = lambda s: ImageFont.truetype(f"{FONTS}/AlegreyaSC-Medium.ttf", s)
IT = lambda s: ImageFont.truetype(f"{FONTS}/Alegreya-Italic-400.ttf", s)
RG = lambda s: ImageFont.truetype(f"{FONTS}/Alegreya-400.ttf", s)
BD = lambda s: ImageFont.truetype(f"{FONTS}/Alegreya-700.ttf", s)
PX = lambda i: int(round(i * DPI))

def sample_purple(im):
    a = im.crop((0, 0, im.width, int(im.height * 0.05))).convert("RGB").resize((1, 1), Image.BOX); return a.getpixel((0, 0))

def front_panel(w_in, h_in, safe_l, safe_r, safe_t, safe_b, kindle=False):
    """Front panel w x h inches (bleed included where the caller asks). Art fills it; title on the sky; band 12% at the foot."""
    W, H = (1600, 2560) if kindle else (PX(w_in), PX(h_in))
    src = Image.open(ART).convert("RGB"); purple = sample_purple(src)
    s = max(W / src.width, H / src.height); im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    x0 = (im.width - W) // 2; im = im.crop((x0, 0, x0 + W, H))
    d = ImageDraw.Draw(im); k = W / (w_in * DPI) if not kindle else W / (5.5 * DPI)  # scale for kindle
    # bottom band to 12% of the trimmed height
    trim_h = H - (0 if kindle else PX(safe_b - 0.375)) if False else H
    band_top = int(H * 0.88) if kindle else PX(h_in) - PX(BL) - int(PX(TRIM_H) * 0.12)
    d.rectangle((0, band_top, W, H), fill=TEAL)
    cx = (PX(safe_l) + W - PX(safe_r)) // 2 if not kindle else W // 2
    maxw = (W - PX(safe_l) - PX(safe_r)) if not kindle else int(W * 0.86)
    # title on the purple sky
    def fit(text, font_fn, size, maxw):
        while font_fn(size).getlength(text) > maxw: size -= 2
        return font_fn(size)
    top = PX(safe_t) if not kindle else int(H * 0.055)
    import numpy as np
    a = np.asarray(im).astype(int); dist = np.abs(a - np.array(purple)).sum(axis=2)
    sky = int(np.argmax((dist > 60).mean(axis=1) > 0.02))            # first row where the skyline or sun starts
    size0 = int(250 * k)
    while True:
        f1 = fit("The Rooftop", SC, size0, maxw); f1b = fit("Detectives", SC, f1.size, maxw); f1 = SC(min(f1.size, f1b.size))
        f2 = fit("The Case of the Missing Mango Cake", IT, int(f1.size * 0.47), maxw)
        need = (f1.getbbox("T")[3] - f1.getbbox("T")[1]) + 2 * f1.size * 1.0 + f2.size * 0.15 + f2.getbbox("g")[3]
        if top + need < sky - int(0.12 * DPI * k): break
        size0 -= 4
    f1 = fit("The Rooftop", SC, size0, maxw); f1b = fit("Detectives", SC, f1.size, maxw); f1 = SC(min(f1.size, f1b.size))
    y = top + f1.getbbox("T")[3] - f1.getbbox("T")[1]
    for t in ("The Rooftop", "Detectives"):
        d.text((cx, y), t, font=f1, fill=CREAM, anchor="ms"); y += int(f1.size * 1.0)
    y += int(f2.size * 0.15)
    d.text((cx, y), "The Case of the Missing Mango Cake", font=f2, fill=CREAM, anchor="ms")
    title_bottom = y + f2.getbbox("g")[3]
    # band text
    f3 = fit("Can you solve it before Zee?", IT, int(84 * k), maxw)
    band_mid = (band_top + (H - (0 if kindle else PX(BL)))) // 2
    d.text((cx, band_mid), "Can you solve it before Zee?", font=f3, fill=CREAM, anchor="mm")
    assert title_bottom < sky, (title_bottom, sky)
    return im, band_top, title_bottom, purple

def wrap():
    W, H = PX(WRAP_W), PX(WRAP_H); cov = Image.new("RGB", (W, H), PURPLE); d = ImageDraw.Draw(cov)
    fx = PX(BL + TRIM_W + SPINE)                                            # front panel starts at the spine's right edge
    fr, band_top, tb, purple = front_panel(TRIM_W + BL, WRAP_H, 0.375, 0.375 + BL, 0.375 + BL, 0.375 + BL)
    cov.paste(fr, (fx, 0)); PURP = purple
    # back panel and spine in the sky colour of the art
    d.rectangle((0, 0, fx - 1, H), fill=PURP); d.rectangle((0, band_top, fx - 1, H), fill=TEAL)
    # spine text (top to bottom), 0.0625 in clear of each fold
    sw = PX(SPINE); sx = PX(BL + TRIM_W)
    stxt = Image.new("RGBA", (H, sw), (0, 0, 0, 0)); sd = ImageDraw.Draw(stxt)
    fs = SC(int(sw * 0.55)); fi = IT(int(sw * 0.55))
    a, b = "The Rooftop Detectives", "  The Case of the Missing Mango Cake"
    tw = fs.getlength(a) + fi.getlength(b); x = (H - tw) // 2 - PX(0.4)
    sd.text((x, sw // 2), a, font=fs, fill=CREAM, anchor="lm"); sd.text((x + fs.getlength(a), sw // 2), b, font=fi, fill=CREAM, anchor="lm")
    fl = SC(int(sw * 0.42)); sd.text((H - PX(BL) - PX(0.45), sw // 2), "Acacia Lantern", font=fl, fill=CREAM, anchor="rm")
    assert fs.size * 1.0 <= sw - 2 * PX(0.0625) + 10, "spine text too tall"
    cov.paste(stxt.rotate(-90, expand=True), (sx, 0), stxt.rotate(-90, expand=True))
    # back: blurb
    bx0, bx1 = PX(BL + 0.5), PX(BL + TRIM_W - 0.5); y = PX(BL + 0.75)
    fb = RG(52); lead = 74; y = PX(BL + 1.0)
    blurb = json.load(open(f"{FIN}/layout.json")).get("blurb") or BLURB
    words = blurb.split(); line = ""
    for wd in words:
        t = (line + " " + wd).strip()
        if fb.getlength(t) > bx1 - bx0: d.text((bx0, y), line, font=fb, fill=CREAM); y += lead; line = wd
        else: line = t
    d.text((bx0, y), line, font=fb, fill=CREAM); y += lead + 30
    d.text((bx0, y), "Ages 8 to 12", font=SC(40), fill=CREAM); y += 160
    # the notebook picture in a cream disc
    r = PX(1.0); cxx = PX(BL + TRIM_W / 2); cyy = y + r
    d.ellipse((cxx - r, cyy - r, cxx + r, cyy + r), fill=CREAM)
    hd = Image.open(f"{HEADS}/CH01-print.png").convert("L").resize((int(r * 1.5), int(r * 1.5)), Image.LANCZOS)
    ink = Image.new("RGB", hd.size, (25, 20, 15)); mask = hd.point(lambda v: 255 - v)
    cov.paste(ink, (cxx - hd.width // 2, cyy - hd.height // 2), mask)
    # publisher lockup on a cream tile, bottom left; barcode area bottom right stays empty (KDP adds it)
    L = Image.open(f"{BRAND}/acacia-lantern-stories-stacked.png").convert("RGBA"); lw = PX(1.15); L = L.resize((lw, int(L.height * lw / L.width)), Image.LANCZOS)
    tx, ty = PX(BL + 0.5), PX(BL + TRIM_H - 0.5) - L.height - 40
    d.rounded_rectangle((tx - 30, ty - 30, tx + L.width + 30, ty + L.height + 30), 24, fill=CREAM); cov.paste(L, (tx, ty), L)
    bar = (PX(BL + TRIM_W - 0.25 - 2.0), PX(BL + TRIM_H - 0.25 - 1.2), PX(BL + TRIM_W - 0.25), PX(BL + TRIM_H - 0.25))
    assert ty + L.height + 30 < bar[3] and tx + L.width + 30 < bar[0], "lockup overlaps the barcode area"
    assert y < band_top - 2 * r - 20
    return cov, bar

BLURB = ("The mango cake has vanished, and the whole of Jacaranda Court blames the monkeys. Eleven-year-old Zee has a green notebook "
         "full of Rules of Detecting. Her cousin Tom, visiting from Birmingham, has a lot of questions. Together they have until the party "
         "to follow the clues around their block of flats in Nairobi. Can you solve it before Zee?")

if __name__ == "__main__":
    cov, bar = wrap()
    w_in, h_in = cov.width / DPI, cov.height / DPI
    cov.save(f"{FIN}/{N}_Paperback-Cover_{WRAP_W:.3f}x{WRAP_H}.pdf", resolution=DPI)
    prev = cov.resize((cov.width // 4, cov.height // 4)); pd = ImageDraw.Draw(prev)
    for xin in (BL, BL + TRIM_W, BL + TRIM_W + SPINE, BL + 2 * TRIM_W + SPINE):
        pd.line((PX(xin) // 4, 0, PX(xin) // 4, prev.height), fill=(255, 0, 0))
    pd.rectangle(tuple(v // 4 for v in bar), outline=(255, 255, 0))
    prev.save("/home/user/work/rooftop/cover-check.png")
    k, *_ = front_panel(5.5, 8.5, 0, 0, 0, 0, kindle=True)
    k.save(f"{FIN}/{N}_Kindle-Cover_1600x2560.jpg", quality=92)
    print("pages", pages, "spine", SPINE, "wrap", round(WRAP_W, 4), "x", WRAP_H, "px", cov.size)
