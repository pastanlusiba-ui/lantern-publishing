# Hippo Goes to Bed at Breakfast: build all delivery files
# (done by Claude Duet acting as lantern-picture-books-book-designer), pattern from Big Love build.
import os, sys, io, zipfile, uuid, datetime, html, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W0 = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(W0)
ART = os.path.join(ROOT, "art"); FIN = os.path.join(ROOT, "final"); PRE = os.path.join(ROOT, "preview")
os.makedirs(FIN, exist_ok=True); os.makedirs(PRE, exist_ok=True)
FONTS = "/home/user/fonts"
BRAND = "/home/claude/lantern-publishing/hq/brand/companies/picture-books"
N = "Hippo-Goes-to-Bed-at-Breakfast"; TITLE = "Hippo Goes to Bed at Breakfast"; PUB = "Acacia Lantern Publishing"
DPI = 300; IN = lambda x: int(round(x * DPI)); PT = lambda p: p * DPI / 72
PW, PH = IN(8.625), IN(8.75); SW = 2 * PW          # page with bleed, spread canvas
INK = (47, 42, 37); PAPER = (251, 246, 236); CREAM = (244, 227, 181); INDIGO = (46, 49, 89)
LOG = []
PAGETXT = {}; CUR = [0]   # page text captured while drawing, for EPUB alt text
def smart(t):
    out = []; 
    for i, ch in enumerate(t):
        prev = t[i - 1] if i else " "
        if ch == '"': out.append("\u201c" if prev in " (\n*" else "\u201d")
        elif ch == "'": out.append("\u2018" if prev in " (\n" else "\u2019")
        else: out.append(ch)
    return "".join(out)
def cap(x, text):
    if CUR[0]: PAGETXT.setdefault((CUR[0], "L" if x < 8.625 else "R"), []).append(text.replace("*", ""))
_fc = {}
def F(w=400, s=20, it=False):
    k = (w, s, it)
    if k not in _fc:
        f = ImageFont.truetype(os.path.join(FONTS, "Alegreya-Italic-VF.ttf" if it else "Alegreya[wght].ttf"), int(round(PT(s))))
        f.set_variation_by_axes([w]); _fc[k] = f
    return _fc[k]
SC = lambda s: ImageFont.truetype(os.path.join(FONTS, "AlegreyaSC-Medium.ttf"), int(round(PT(s))))
STY = {"body": (400, 20, False, 28), "whisper": (400, 18, True, 28), "munch": (400, 24, True, 30),
       "fact": (400, 14, False, 20), "factb": (700, 14, False, 20), "copy": (400, 9, False, 13)}

def lum(c): 
    def ch(v): v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c; return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)
def contrast(a, b): la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)

def fit(im, w, h, ax=0.5, ay=0.5):
    iw, ih = im.size; r = w / h
    if iw / ih > r: nw = int(ih * r); x = int((iw - nw) * ax); im = im.crop((x, 0, x + nw, ih))
    else: nh = int(iw / r); y = int((ih - nh) * ay); im = im.crop((0, y, iw, y + nh))
    return im.resize((w, h), Image.LANCZOS)

def wrap(text, font, width):
    words = text.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if font.getlength(t) <= width or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def wrap_m(text, font, width):
    # wrap keeping *...* pairs on one line (noise words are short)
    toks = text.split(" "); lines = []; cur = ""
    for tk in toks:
        t = (cur + " " + tk).strip()
        if font.getlength(t.replace("*", "")) <= width or not cur: cur = t
        else: lines.append(cur); cur = tk
    if cur: lines.append(cur)
    return lines

def block(canvas, x, y, items, width, align="l", tag=""):
    """items: list of (text, style) or (text, (w,size,it,lead)) or ('', 'gap'). y = top of first line box.
    Colour picked from the art under the block: Ink on light, Paper on dark. Returns bottom y."""
    d = ImageDraw.Draw(canvas); lines = []
    yy = IN(y)
    for t, st in items:
        if st == "gap": yy += PT(28); continue
        t = smart(t); cap(x, t)
        w, s, it, lead = STY[st] if isinstance(st, str) else st
        f = F(w, s, it)
        for ln in wrap(t, f, IN(width)) if "*" not in t else wrap_m(t, f, IN(width)):
            yy += PT(lead); lines.append((ln, f, yy))
    x0, x1 = IN(x), IN(x + width)
    reg = canvas.crop((x0, IN(y), x1, int(yy + PT(8)))).resize((60, 20)).convert("RGB")
    px = list(reg.get_flattened_data()); bg = tuple(sum(p[k] for p in px) // len(px) for k in range(3))
    col = INK if contrast(INK, bg) >= contrast(PAPER, bg) else PAPER
    cr = contrast(col, bg); LOG.append(f"{tag}: {'Ink' if col == INK else 'Paper'} on {bg}, {cr:.1f}:1")
    for ln, f, by in lines:
        segs = ln.split("*"); fi = F(700, round(f.size * 72 / DPI), True)
        fonts = [f if i % 2 == 0 else fi for i in range(len(segs))]
        tw = sum(ff.getlength(sg) for sg, ff in zip(segs, fonts))
        xx = x1 - tw if align == "r" else ((x0 + x1 - tw) / 2 if align == "c" else x0)
        gcheck(tag, ln, xx, xx + tw)
        for sg, ff in zip(segs, fonts): d.text((xx, by), sg, font=ff, fill=col, anchor="ls"); xx += ff.getlength(sg)
    return yy / DPI

def gcheck(tag, text, a, b):
    """flag text that enters the gutter band (8.0-9.25 in) or leaves the live area"""
    a, b = a / DPI, b / DPI
    if b > 8.0 and a < 9.25 or a < 0.74 or b > 16.51: LOG.append(f"GUTTER/LIVE {tag}: {text[:30]!r} spans {a:.2f}-{b:.2f} in")
def noise(canvas, x, y, text, size, rot=0, col=None, w=700):
    cap(x, text)
    f = F(w, size, True); tw = int(f.getlength(text)) + IN(0.4); th = int(PT(size) * 1.6)
    gcheck(f"noise S{CUR[0]:02d}", text, IN(x) + IN(0.2), IN(x) + IN(0.2) + f.getlength(text) * 1.02)
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    if col is None:
        reg = canvas.crop((IN(x), IN(y), IN(x) + tw, IN(y) + th)).resize((30, 10)).convert("RGB")
        px = list(reg.get_flattened_data()); bg = tuple(sum(p[k] for p in px) // len(px) for k in range(3))
        col = INK if contrast(INK, bg) >= contrast(PAPER, bg) else PAPER
        LOG.append(f"noise {text[:12]}: {contrast(col, bg):.1f}:1")
    d.text((IN(0.2), th * 0.75), text, font=f, fill=col, anchor="ls")
    if rot: layer = layer.rotate(rot, resample=Image.BICUBIC, expand=True)
    canvas.paste(layer, (IN(x), IN(y)), layer)

SHIFT = {"S13": -0.75}   # inches; negative moves the art left (S13: small monkey's face out of the gutter band)
def spread_art(sid, ay=0.5):
    im = Image.open(os.path.join(ART, f"hippo-{sid}.png")).convert("RGB")
    sh = SHIFT.get(sid, 0)
    if not sh: return fit(im, SW, PH, 0.5, ay)
    nw = int(round(im.width * PH / im.height)); im = im.resize((nw, PH), Image.LANCZOS)
    off = (SW - nw) // 2 + IN(sh); out = Image.new("RGB", (SW, PH)); out.paste(im, (off, 0))
    if off + nw < SW: out.paste(im.crop((nw - 3, 0, nw, PH)).resize((SW - off - nw, PH)), (off + nw, 0))
    if off > 0: out.paste(im.crop((0, 0, 3, PH)).resize((off, PH)), (0, 0))
    LOG.append(f"{sid}: art moved {sh} in, edge column repeated")
    return out

# ---------- text for each spread (manuscript v3), positions in inches on the 17.25 x 8.75 spread ----------
# Left page live area x 0.75-8.0; right page live area x 9.25-16.5; live y 0.75-8.0; spine at x 8.625.
B = "body"
def S(n):
    CUR[0] = n; c = spread_art(f"S{n:02d}")
    T = lambda *a, **k: block(c, *a, **k, tag=f"S{n:02d}")
    if n == 1:   # left sky holds the moon and the fig: text goes in the calm right-page sky
        T(9.4, 0.75, [("Everybody on the river was asleep, except Hippo.", B), ("She was finishing her supper.", B)], 7.0)
        T(9.4, 1.55, [("*Munch, munch.*", "munch")], 2.6)
        T(9.4, 1.98, [("She ate the grass by the water, and the grass behind that, and the grass behind that.", B)], 7.0)
    elif n == 2:
        T(0.75, 0.75, [("At last the sky went pink. Nearly bedtime.", B), ("", "gap"), ("Hippo yawned an enormous yawn. It went on for some time.", B)], 5.2)
        T(9.6, 0.75, [("She walked into the river until only her ears, eyes and nose showed.", B)], 5.4)
        T(11.6, 3.55, [("Bed.", B)], 1.5)
    elif n == 3:
        T(0.75, 0.75, [("Hippo closed her eyes.", B)], 4.0)
        noise(c, 1.3, 1.6, "HAA-HAA-HAAA!", 46, rot=6)   # reading order: eyes, noise (left); ibises, refrain (right)
        T(9.6, 0.75, [("Three hadada ibises landed on the bank and shouted at the sun.", B)], 6.8)
        T(9.6, 1.85, [('"Shh! It\'s my bedtime."', B), ('"But it\'s morning!" said an ibis.', B), ('"Exactly."', B)], 5.0)
    elif n == 4:
        for (x, y, r) in ((0.9, 3.35, -3), (4.6, 3.45, 3), (9.4, 3.35, -3), (13.2, 3.5, 3)):
            noise(c, x, y, "Chitter-chatter", 32, rot=r, w=700)
        T(0.75, 4.75, [("Overhead, weaver birds were tying grass into knots, then talking about the knots.", B), ("", "gap"), ("A loose end dropped on Hippo's nose.", B)], 5.6)
        T(9.4, 4.75, [('"Shh! It\'s my bedtime."', B), ('"But it\'s morning!" said a weaver.', B), ('"Exactly."', B)], 4.6)
    elif n == 5:   # left page is all tree: the text goes on the calm right page
        T(9.4, 0.75, [("In the fig tree, vervet monkeys were eating breakfast, and some of it was falling off.", B)], 7.0)
        T(9.4, 1.72, [("*Plop!* A fig landed next to Hippo.", B)], 7.0)
        T(9.4, 4.0, [("*Plop!* A fig landed on Hippo.", B)], 7.0)
        T(14.3, 3.95, [('"Shh! It\'s my bedtime."', B), ('"But it\'s morning!" said a monkey, with its mouth full.', B), ('"Exactly."', B)], 2.2)
    elif n == 6:
        T(9.5, 0.75, [("Down came the elephants to drink. The smallest one had just found out about water.", B)], 6.6)
        noise(c, 10.6, 1.5, "PFFFRRT!", 54, rot=-6)
        T(9.5, 2.75, [("Most of the water came down on Hippo.", B)], 6.6)
        T(9.5, 6.35, [('"Shh! It\'s my bedtime."', B), ('"But it\'s morning!" said the small elephant.', B), ('"Exactly."', B)], 3.8)
        T(13.4, 7.45, [("Hippo folded her ears flat.", B)], 3.1, align="r")
    elif n == 7:
        y = 0.75
        for t, s_, x in (("HAA-HAA-HAAA!", 28, 0.75), ("Chitter-chatter!", 32, 1.05), ("Plop!", 36, 1.45), ("Plop!", 40, 2.15), ("PFFFRRT!", 48, 2.6)):
            noise(c, x, y, t, s_, col=INK); y += PT(s_) * 1.05 / DPI
        T(5.0, 0.75, [("Hippo opened one eye. Then the other.", B), ("", "gap"), ("She opened her mouth. It kept on opening.", B)], 3.0)
        noise(c, 0.9, 5.55, "SHHHHHHHHHH!", 56, col=INK, w=800)
        T(12.5, 6.2, [("The whole river went still.", B)], 4.0, align="r")
        T(12.5, 7.25, [("For one moment.", B)], 4.0, align="r")
    elif n == 8:
        T(0.75, 1.5, [("Then everybody carried on.", B), ("", "gap"), ("So Hippo went down to the bottom of the river, where the light came in wobbles and nobody shouted at all.", B)], 4.6)
        T(9.5, 5.6, [("A small fish came to look.", B)], 3.0)
        T(12.6, 4.75, [("Hippo was asleep.", B)], 3.9, align="r")
    elif n == 9:
        T(4.3, 6.9, [("Hippo pushed off the riverbed, eyes shut.", B)], 3.7)
        T(9.6, 4.1, [("She breathed and sank without waking.", B)], 4.9)
        T(9.6, 4.65, [("Above her, morning slipped into afternoon.", B)], 4.9)
        T(9.6, 6.6, [("Up... breathe... down.", "whisper"), ("Up... breathe... down.", "whisper")], 3.0)
    elif n == 10:
        # left-page sky is full of ibises and acacias: all upper text goes on the calm brown water of the right page
        T(9.5, 0.75, [("The sun went orange and sank behind the acacias.", B), ("The ibises flew to their tree. The monkeys curled up in theirs.", B), ("", "gap"), ("Down below, Hippo opened one eye.", B), ("Then the other.", B)], 6.8)
        T(12.0, 7.0, [("Hippo walked into the shallows.", B)], 4.5, align="r")
    elif n == 11:
        T(0.75, 0.75, [("Hippo breathed in for her good-morning honk.", B)], 6.0)
        T(5.6, 1.75, [("And in.", B)], 2.2)
        T(9.6, 2.2, [("And in, until she was even rounder than usual.", B)], 5.0)
        T(11.4, 7.2, [("She opened her mouth...", B)], 4.0, align="r")
    elif n == 12:
        T(0.75, 0.75, [("In the fig tree, a small monkey was asleep with half a fig.", B), ("Hippo closed her mouth.", B), ("Slowly, she let the breath out through her nose.", B)], 6.6)
        T(3.0, 6.05, [("Hhhhhhhh.", "whisper")], 2.0)
        T(9.4, 2.95, [("She came out of the river on tiptoe.", B), ("A hippo on tiptoe is not quiet, exactly.", B), ("But it is quieter than a hippo not on tiptoe.", B)], 7.0)
    elif n == 13:   # art moved 0.75 in left (SHIFT)
        T(1.0, 2.4, [('"Goodnight, ibises," whispered Hippo.', B)], 3.6)
        T(4.6, 3.35, [('"Goodnight, weavers."', B)], 2.6)
        T(6.0, 2.25, [('"Goodnight, small monkey."', B)], 2.0)
        T(10.0, 2.6, [('"Goodnight, elephants."', B)], 4.0)
        T(13.6, 3.6, [('"Goodnight, little fish."', B)], 2.9)
        T(12.0, 7.1, [("Nobody said anything back.", B)], 4.5, align="r")
    elif n == 14:
        T(0.75, 0.75, [("The moon came up.", B), ("Hippo began her breakfast.", B), ("*Munch, munch.*", "munch")], 5.0)
        T(11.5, 3.8, [("She will be awake all night.", B), ("", "gap"), ("", "gap"), ("", "gap"), ("So you don't have to be.", B)], 5.0, align="r")
    CUR[0] = 0; return c

def halves(c): return c.crop((0, 0, PW, PH)), c.crop((PW, 0, SW, PH))

def spot(name, w_in, bg=None):
    """spot art, with its painted ground mapped onto the page colour bg so no square edge shows"""
    im = Image.open(os.path.join(ART, f"hippo-{name}.png")).convert("RGB")
    s = IN(w_in); im = im.resize((s, s), Image.LANCZOS)
    if bg is None: return im
    import numpy as np
    a = np.asarray(im).astype(np.float32); k = max(4, s // 40)
    corners = np.concatenate([a[:k, :k].reshape(-1, 3), a[:k, -k:].reshape(-1, 3), a[-k:, :k].reshape(-1, 3), a[-k:, -k:].reshape(-1, 3)])
    g = np.median(corners, axis=0)
    out = np.clip(a / g * np.array(bg, np.float32), 0, 255).astype(np.uint8)
    return Image.fromarray(out)
def flat_page(color=PAPER): return Image.new("RGB", (PW, PH), color)
def blend_spot(page, im, cx, cy):
    # spots are painted on sun cream: paste with a soft square edge into Paper
    m = Image.new("L", im.size, 255).filter(ImageFilter.GaussianBlur(0))
    page.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def lockup(name, w_mm):
    L = Image.open(os.path.join(BRAND, f"acacia-lantern-picture-books-{name}.png")).convert("RGBA")
    w = IN(w_mm / 25.4); return L.resize((w, int(L.height * w / L.width)), Image.LANCZOS)

# right page: trim x 0..8.5; left page: trim x 0.125..8.625. y trim 0.125..8.625
def p1():
    p = flat_page(CREAM); d = ImageDraw.Draw(p); cx = IN(4.25)
    sp = spot("P01", 4.2, CREAM); p.paste(sp, (int(cx - sp.width / 2), IN(3.0)))
    f = F(800, 54)
    for i, t in enumerate(("Hippo", "Goes to Bed", "at Breakfast")): d.text((cx, IN(1.45) + i * PT(56)), t, font=f, fill=INK, anchor="ms")
    L = lockup("stacked", 30); p.paste(L, (int(cx - L.width / 2), IN(8.625 - 0.75) - L.height), L)
    return p
COPY = [TITLE,
        "Text and pictures created with AI tools (ChatGPT and Claude) and reviewed by a person.",
        "Copyright \u00a9 2026 Acacia Lantern Publishing. All rights reserved.",
        "Published by Acacia Lantern Picture Books. For reading aloud. Ages 3 to 7.",
        "Text set in Alegreya."]
def p2():
    p = flat_page(PAPER); d = ImageDraw.Draw(p); f = F(400, 9); y = IN(8.625 - 0.75) - PT(13) * (len(COPY) - 1)
    for t in COPY: d.text((IN(0.125 + 0.75), y), t, font=f, fill=INK, anchor="ls"); y += PT(13)
    return p
def p3():
    p = flat_page(CREAM); sp = spot("P03", 3.4, CREAM); p.paste(sp, (IN(4.25) - sp.width // 2, IN(4.375) - sp.height // 2)); return p
FACTS = ["Real hippos sleep in the day and eat at night, just like Hippo.",
 "In the daytime, hippos rest in rivers and pools. The water keeps their skin cool and stops it drying out.",
 "At night they come out to eat grass. They can walk several kilometres to find it, and they are back in the water by dawn.",
 "A sleeping hippo can come up for a breath every few minutes without waking up, then sink back down.",
 "Hippos can't float: their bodies are too heavy for their size. They don't really swim either. They walk and bounce along the bottom of the river, and push off it to come up for air.",
 "When a hippo goes under the water, its ears and nostrils close.",
 "The river in this book is like the rivers of the Maasai Mara in Kenya, where hippos live alongside hadada ibises, weaver birds, vervet monkeys and elephants."]
def p32():
    p = flat_page(PAPER); d = ImageDraw.Draw(p); x = IN(0.125 + 0.75); wdt = IN(7.25)
    d.text((x, IN(1.15)), "Real hippos", font=SC(22), fill=INK, anchor="ls")
    y = IN(1.15) + PT(30); f = F(400, 14)
    for i, t in enumerate(FACTS):
        lines = wrap(smart(t), f, wdt - (0 if i == 0 else IN(0.25)))
        for j, ln in enumerate(lines):
            y += PT(20)
            if i and j == 0: d.text((x, y), "\u2022", font=f, fill=INK, anchor="ls")
            d.text((x + (0 if i == 0 else IN(0.25)), y), ln, font=f, fill=INK, anchor="ls")
        y += PT(6)
    y += PT(18); fb = F(700, 14)
    for ln in wrap(smart("Stay safe: Hippos are wild animals and can be dangerous. Only ever watch them from far away, with a grown-up."), fb, wdt):
        y += PT(20); d.text((x, y), ln, font=fb, fill=INK, anchor="ls")
    room = (IN(8.625 - 0.55) - y - PT(14)) / DPI
    sp = spot("P32", min(2.6, room), PAPER); p.paste(sp, (IN(0.125 + 4.25) - sp.width // 2, IN(8.625 - 0.55) - sp.height))
    LOG.append(f"p32 facts end {y / DPI:.2f}in, spot {min(2.6, room):.2f}in")
    return p

def book():
    pages = [p1(), p2(), p3()]
    for n in range(1, 15): l, r = halves(S(n)); pages += [l, r]
    pages.append(p32()); assert len(pages) == 32; return pages

# ---------- cover ----------
BLURB = ["Hippo has munched grass all night under the moon.", "Now the sun is up, and it's her bedtime.",
 "But the river is waking: ibises shout, weavers", "chatter, monkeys drop figs and elephants spray.",
 "\u201cShh! It's my bedtime.\u201d", "", "A funny, joining-in read-aloud that winds down to", "a gentle goodnight, with real hippo facts at the back."]
def front(w, h, bl, bt, br=0):
    """front cover art of size w x h; trim box = (bl, bt, w-br, h-bt)"""
    im = fit(Image.open(os.path.join(ART, "hippo-COVER.png")).convert("RGB"), w, h)
    d = ImageDraw.Draw(im); tx0, tx1 = bl, w - br; cx = (tx0 + tx1) / 2
    f = F(800, 66); y = bt + IN(0.375) + PT(66)
    for i, t in enumerate(("Hippo Goes to Bed", "at Breakfast")): d.text((cx, y + i * PT(70)), t, font=f, fill=INK, anchor="ms")
    L = lockup("horizontal", 40); lx = int(cx - L.width / 2); ly = int(h - bt - IN(0.45) - L.height); pad = IN(0.09)
    d.rounded_rectangle((lx - pad, ly - pad, lx + L.width + pad, ly + L.height + pad), radius=pad, fill=PAPER)  # house rule: lockup on Paper
    im.paste(L, (lx, ly), L)
    return im
def back(w, h, bl, bt):
    im = Image.new("RGB", (w, h), CREAM); d = ImageDraw.Draw(im)
    x = bl + IN(0.75); y = bt + IN(0.9); fb = F(400, 14); lh = PT(21)
    for i, t in enumerate(BLURB):
        if t: d.text((x, y + i * lh), smart(t), font=F(700, 14) if t.startswith("\u201c") else fb, fill=INK, anchor="ls")
    d.text((x, y + len(BLURB) * lh + PT(8)), "AGES 3 TO 7", font=SC(11), fill=INK, anchor="ls")
    sp = spot("BACK", 3.0, CREAM); im.paste(sp, (x - IN(0.4), int(bt + IN(4.0))))
    bx1 = w - IN(0.25); by1 = h - bt - IN(0.25); d.rectangle((bx1 - IN(2.0), by1 - IN(1.2), bx1, by1), fill=PAPER)
    L = lockup("horizontal", 35); im.paste(L, (x, int(by1 - L.height)), L)
    return im
SPINE = 32 * 0.002347
def wrapc():
    B = IN(0.125); sp = IN(SPINE); Wd = 2 * B + 2 * IN(8.5) + sp; H = IN(8.75); bt = B
    bk = back(B + IN(8.5), H, B, bt); fr = front(IN(8.5) + B, H, 0, bt, B)
    im = Image.new("RGB", (Wd, H), CREAM); im.paste(bk, (0, 0)); im.paste(fr, (Wd - fr.width, 0))
    sx = B + IN(8.5); im.paste(im.crop((sx + sp, 0, sx + sp + 1, H)).resize((sp, H)), (sx, 0))
    return im, Wd / DPI

def save_pdf(imgs, path, res, q=92):
    imgs[0].save(path, save_all=True, append_images=imgs[1:], resolution=res, quality=q)
    return round(os.path.getsize(path) / 1e6, 2)

if __name__ == "__main__":
    pages = book()
    if "--preview" in sys.argv:
        for i in range(3, 31, 2):
            sp = Image.new("RGB", (SW, PH)); sp.paste(pages[i], (0, 0)); sp.paste(pages[i + 1], (PW, 0))
            sp.resize((1400, 710), Image.LANCZOS).save(f"{PRE}/s{(i - 1) // 2:02d}.jpg", quality=85)
        for i in (0, 1, 2, 31): pages[i].resize((700, 710)).save(f"{PRE}/p{i + 1:02d}.jpg", quality=85)
        W, wi = wrapc(); W.resize((1400, int(1400 * W.height / W.width))).save(f"{PRE}/wrap.jpg", quality=85)
        print("\n".join(LOG)); sys.exit()
    out = {}
    out["interior"] = save_pdf(pages, f"{FIN}/{N}_Paperback-Interior_KDP.pdf", 300)
    W, wi = wrapc(); out["wrap"] = save_pdf([W], f"{FIN}/{N}_Paperback-Cover_KDP.pdf", 300)
    fc = front(IN(8.5), IN(8.5), 0, 0)
    fc.resize((2560, 2560), Image.LANCZOS).save(f"{FIN}/{N}_Kindle-Cover_2560.jpg", quality=90)
    def tr(i, im): return im.crop((0, IN(0.125), IN(8.5), IN(8.625))) if i % 2 == 0 else im.crop((IN(0.125), IN(0.125), PW, IN(8.625)))
    sq = [fc] + [tr(i, p) for i, p in enumerate(pages)]   # index i: page i+1; page 1 (i=0) is a right page
    out["phone"] = save_pdf([s.resize((1600, 1600), Image.LANCZOS) for s in sq], f"{FIN}/{N}_Phone-PDF.pdf", 188, q=80)
    A4 = (1654, 2339); side = 1496; a4 = []
    for s in sq:
        sh = Image.new("RGB", A4, "white"); x = (A4[0] - side) // 2; y = (A4[1] - side) // 2; sh.paste(s.resize((side, side), Image.LANCZOS), (x, y))
        ImageDraw.Draw(sh).rectangle([x - 1, y - 1, x + side, y + side], outline=(205, 205, 205), width=2); a4.append(sh)
    out["a4"] = save_pdf(a4, f"{FIN}/{N}_Print-at-Home_A4.pdf", 200, q=78)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import epubgen, alttext; out.update(epubgen.make(sq, FIN, N, TITLE, PUB, alttext.alts(PAGETXT, COPY, FACTS), alttext.DESC))
    from pypdf import PdfReader, PdfWriter
    def fix(path, w_in, h_in):
        r = PdfReader(path); w = PdfWriter()
        for pg in r.pages: pg.scale_to(w_in * 72, h_in * 72); w.add_page(pg)
        w.write(path)
    fix(f"{FIN}/{N}_Paperback-Interior_KDP.pdf", 8.625, 8.75); fix(f"{FIN}/{N}_Paperback-Cover_KDP.pdf", round(0.25 + 17 + SPINE, 4), 8.75)
    # contact sheet
    th = [s.resize((300, 300), Image.LANCZOS) for s in sq]; cols = 6; rows = (len(th) + cols - 1) // cols
    cs = Image.new("RGB", (cols * 310 + 10, rows * 310 + 10), "white")
    for i, t in enumerate(th): cs.paste(t, (10 + (i % cols) * 310, 10 + (i // cols) * 310))
    cs.save(f"{FIN}/{N}_contact-sheet.jpg", quality=85)
    print(out, f"wrap width {wi:.4f} in"); print("\n".join(LOG))
