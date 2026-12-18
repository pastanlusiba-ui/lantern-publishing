"""The Rooftop Detectives: The Case of the Missing Mango Cake. Paperback interior (5.5 x 8.5 in, black on cream, no bleed),
reflowable EPUB3 / Kindle EPUB, from manuscript-v1.md and the 13 chapter heads. Spec: design/spec.md."""
import re, os, sys, json
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image as RLImage, PageBreak,
                                Flowable, KeepTogether, CondPageBreak)
from html import escape
from reportlab import rl_config
rl_config.canvas_basefontname = "Al"

REPO = "/home/claude/lantern-publishing/companies/stories/titles/rooftop-detectives-mango-cake"
MS = f"{REPO}/manuscript/manuscript-v1.md"
HEADS = "/home/user/work/rooftop/heads"
FIN = "/home/user/work/rooftop/final"; os.makedirs(FIN, exist_ok=True)
BRAND = "/home/claude/lantern-publishing/hq/brand/companies/stories"
FONTS = "/home/user/fonts"
N = "The-Rooftop-Detectives-Missing-Mango-Cake"
SERIES = "The Rooftop Detectives"; SUB = "The Case of the Missing Mango Cake"
TITLE = f"{SERIES}: {SUB}"
for nm, f in [("Al", "Alegreya-400.ttf"), ("AlB", "Alegreya-700.ttf"), ("AlI", "Alegreya-Italic-400.ttf"), ("SC", "AlegreyaSC-Medium.ttf")]:
    pdfmetrics.registerFont(TTFont(nm, f"{FONTS}/{f}"))
pdfmetrics.registerFontFamily("Al", normal="Al", bold="AlB", italic="AlI", boldItalic="AlB")

W, H = 5.5 * inch, 8.5 * inch
GUT, OUT, TOP, BOT = 0.5 * inch, 0.5 * inch, 0.6 * inch, 0.7 * inch
INK = (0, 0, 0)
import pyphen
HY = dict(hyphenationLang=pyphen.Pyphen(lang="en_GB", left=3, right=3).iterate, embeddedHyphenation=1, uriWasteReduce=0.3)
body = ParagraphStyle("body", fontName="Al", fontSize=11.5, leading=15, alignment=TA_JUSTIFY, firstLineIndent=0.22 * inch,
                      allowWidows=0, allowOrphans=0, **HY)
body0 = ParagraphStyle("body0", parent=body, firstLineIndent=0)
note = ParagraphStyle("note", fontName="Al", fontSize=11, leading=14.5, alignment=TA_LEFT, leftIndent=0.35 * inch, rightIndent=0.2 * inch)
notehead = ParagraphStyle("notehead", fontName="SC", fontSize=11.5, leading=15, alignment=TA_CENTER, spaceBefore=7, spaceAfter=5)
sign = ParagraphStyle("sign", parent=notehead, spaceBefore=8, spaceAfter=8)
chat = ParagraphStyle("chat", fontName="Al", fontSize=10.5, leading=13.5, alignment=TA_LEFT, leftIndent=0.5 * inch,
                      firstLineIndent=-0.25 * inch, rightIndent=0.1 * inch, spaceAfter=2.5)
chno = ParagraphStyle("chno", fontName="SC", fontSize=11, leading=14, alignment=TA_CENTER, spaceBefore=10)
chti = ParagraphStyle("chti", fontName="SC", fontSize=19, leading=23, alignment=TA_CENTER, spaceBefore=2, spaceAfter=20)

SPEAK = ["Beatrice 4th Flr", "Mrs Achieng’", "Mrs Wambui", "Mr Odhiambo", "Mr Patel", "Mama Njeri", "Kevin", "Mr Kamau", "Cucu", "Beatrice"]
CHAT_RE = re.compile(r"^(" + "|".join(re.escape(s) for s in SPEAK) + r")( \([0-9.]+ ?[ap]m\))?: (.+)$")
def esc(t): return escape(t, quote=False)
def is_caps(b):
    letters = re.sub(r"[^A-Za-z]", "", b); return bool(letters) and letters.isupper() and len(b) < 70 and "\n" not in b

def parse():
    t = open(MS, encoding="utf-8").read().split("\n", 4)[4]  # drop the title and assembly note
    blocks = [b.strip() for b in re.split(r"\n\s*\n", t) if b.strip()]
    chapters = []; cur = None
    for b in blocks:
        m = re.match(r"^Chapter (\d+): (.+)$", b)
        if m: cur = {"n": int(m.group(1)), "title": m.group(2), "blocks": []}; chapters.append(cur); continue
        if b == "CAN YOU SOLVE IT BEFORE ZEE?": cur = {"n": 0, "title": "Can You Solve It Before Zee?", "blocks": []}; chapters.append(cur); continue
        if b == "---": continue
        cur["blocks"].append(b)
    return chapters

CLUE = [False]
def kind(b, prev):
    if CHAT_RE.match(b) and "\n" not in b: return "chat"
    if is_caps(b): return "caps"
    if "\n" in b: return "note"
    if re.match(r"^(Rule \d+|ROOF KEY): ", b): return "note"
    if re.match(r"^\d{1,2}\. ", b) and CLUE[0]: return "list"
    return "p"

class Mark(Flowable):
    """Zero-size marker: records the page a chapter starts on and turns off the running head there."""
    def __init__(s, key, opener=True): super().__init__(); s.key = key; s.opener = opener; s.width = s.height = 0
    def draw(s):
        d = s.canv._doctemplate; pg = s.canv.getPageNumber()
        d.marks[s.key] = pg
        if s.opener: d.openers.add(pg)
        d.curtitle = s.key if isinstance(s.key, str) else d.curtitle

def chat_para(b):
    m = CHAT_RE.match(b); who, tm, msg = m.group(1), m.group(2) or "", m.group(3)
    return Paragraph(f'<font name="SC">{esc(who)}</font>{esc(tm)}: {esc(msg)}', chat)

def chapter_flow(ch, story):
    k = ch["n"]
    if k == 0:
        story += [Mark("Can You Solve It Before Zee?"), Spacer(1, 0.2 * inch),
                  Paragraph("Can You Solve It", chti), ]
        story[-1] = Paragraph("Can You Solve It<br/>Before Zee?", ParagraphStyle("cl", parent=chti, spaceAfter=16))
    else:
        im = RLImage(f"{HEADS}/CH{k:02d}-print.png", 2.0 * inch, 2.0 * inch)
        story += [Mark(ch["title"]), Spacer(1, 0.15 * inch), im, Paragraph(f"Chapter {k}", chno), Paragraph(esc(ch["title"]), chti)]
    prev = None; first = True; CLUE[0] = (k == 0)
    for b in ch["blocks"]:
        kd = kind(b, prev)
        if prev == "chat" and kd != "chat": story.append(Spacer(1, 5))
        if kd == "p":
            story.append(Paragraph(esc(b), body0 if (first or prev in ("caps", "note", "chat", "list")) else body)); first = False
        elif kd == "chat":
            if prev != "chat": story.append(Spacer(1, 5))
            story.append(chat_para(b))
        elif kd == "caps":
            story.append(Paragraph(esc(b.title() if False else b), sign if prev == "p" and b in SIGNS else notehead))
        elif kd == "note":
            lines = b.split("\n"); ps = []
            for ln in lines:
                m = re.match(r"^(Rule \d+|ROOF KEY|CASE \d+)(: .*)$", ln)
                ps.append(Paragraph(f'<font name="SC">{esc(m.group(1))}</font>{esc(m.group(2))}' if m else esc(ln), note))
            story.append(Spacer(1, 4)); story.append(KeepTogether(ps)); story.append(Spacer(1, 6))
        elif kd == "list":
            story.append(Paragraph(esc(b), ParagraphStyle("li", parent=body, firstLineIndent=-0.25 * inch, leftIndent=0.25 * inch,
                                                       alignment=TA_LEFT, spaceAfter=1.5)))
        if kd == "p" and prev == "chat": pass
        if kd == "chat" and False: pass
        prev = kd if kd != "p" else "p"
    if k == 0: pass

SIGNS = {"HAPPY 50TH BIRTHDAY, JACARANDA COURT!", "HAPPY 50TH, JACARANDA COURT!", "BACK IN 5 MIN", "FOR THE DETECTIVES", "SORRY AND THANK YOU, FROM KEVIN"}

class Doc(BaseDocTemplate):
    def __init__(s, path, **kw):
        super().__init__(path, pagesize=(W, H), leftMargin=GUT, rightMargin=OUT, topMargin=TOP, bottomMargin=BOT,
                         title=TITLE, author="Acacia Lantern Stories", subject="Middle grade mystery, ages 8 to 12", **kw)
        s.marks = {}; s.openers = set(); s.curtitle = ""; s.nohead = set(); s.titles = {}
        fr = Frame(GUT, BOT, W - GUT - OUT, H - TOP - BOT, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        s.addPageTemplates([PageTemplate("p", [fr], onPageEnd=s.decor)])
    def decor(s, c, d):
        pg = c.getPageNumber(); s.titles[pg] = s.curtitle
        if pg in s.openers or pg in s.nohead or pg < FRONT: 
            if pg >= FRONT and pg not in s.nohead: s._folio(c, pg)
            return
        c.setFont("SC", 8.5); c.setFillColorRGB(*INK)
        head = SERIES if pg % 2 == 0 else s.curtitle
        c.drawCentredString(W / 2, H - 0.42 * inch, head)
        s._folio(c, pg)
    def _folio(s, c, pg):
        c.setFont("Al", 9.5); c.drawCentredString(W / 2, 0.42 * inch, str(pg))

FRONT = 5  # first page with folios / story start
RULES = None
def front_matter(story, contents):
    # p1 title page
    st = ParagraphStyle("t1", fontName="SC", fontSize=26, leading=31, alignment=TA_CENTER)
    st2 = ParagraphStyle("t2", fontName="AlI", fontSize=16, leading=21, alignment=TA_CENTER, spaceBefore=12)
    story += [Spacer(1, 1.3 * inch), Paragraph("The Rooftop<br/>Detectives", st), Paragraph("The Case of the<br/>Missing Mango Cake", st2),
              Spacer(1, 2.6 * inch), RLImage(f"{BRAND}/acacia-lantern-stories-stacked.png", 1.5 * inch, 1.5 * inch * 713 / 1600), PageBreak()]
    # p2 copyright
    cp = ParagraphStyle("cp", fontName="Al", fontSize=8.5, leading=11.5, alignment=TA_LEFT, spaceAfter=5)
    story += [Spacer(1, 4.3 * inch)] + [Paragraph(esc(t), cp) for t in [
        TITLE,
        "This is a work of fiction. Jacaranda Court and everyone who lives there are made up. Any likeness to real people is by chance.",
        "Text and pictures created with AI tools (ChatGPT and Claude) and reviewed by a person.",
        "Copyright \u00a9 2026 Acacia Lantern Publishing. All rights reserved. No part of this book may be copied without permission, except short quotations in reviews.",
        "Published by Acacia Lantern Stories. For readers aged 8 to 12.",
        "Text set in Alegreya and Alegreya SC. UK spelling."]] + [PageBreak()]
    # p3 contents
    ct = ParagraphStyle("ct", fontName="SC", fontSize=19, leading=23, alignment=TA_CENTER, spaceAfter=18)
    story += [Spacer(1, 0.3 * inch), Paragraph("Contents", ct)]
    from reportlab.platypus import Table, TableStyle
    rows = [[Paragraph(esc(t), ParagraphStyle("cr", fontName="Al", fontSize=11, leading=14)), Paragraph(str(p), ParagraphStyle("cn", fontName="Al", fontSize=11, leading=14, alignment=2))] for t, p in contents]
    tb = Table(rows, colWidths=[3.75 * inch, 0.6 * inch]); tb.setStyle(TableStyle([("FONTNAME", (0, 0), (-1, -1), "Al"), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2), ("TOPPADDING", (0, 0), (-1, -1), 3.2), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    story += [tb, PageBreak()]
    # p4: Zee's notebook front page (from chapter 1, in her words)
    story += [Spacer(1, 1), PageBreak()]  # p4 left blank so chapter 1 opens on a right-hand page

def back_matter(story, rules):
    rh = ParagraphStyle("rh", fontName="SC", fontSize=17, leading=21, alignment=TA_CENTER, spaceAfter=14)
    rl = ParagraphStyle("rl", fontName="Al", fontSize=11, leading=14.5, leftIndent=0.3 * inch, firstLineIndent=-0.3 * inch, spaceAfter=5)
    story += [PageBreak(), Mark("Zee’s Rules of Detecting"), Spacer(1, 0.4 * inch), Paragraph("Zee’s Rules of Detecting", rh)]
    story += [Paragraph(f'<font name="SC">{esc(a)}</font>{esc(b)}', rl) for a, b in rules]
    ab = ParagraphStyle("ab", fontName="Al", fontSize=11, leading=15, alignment=TA_LEFT, spaceAfter=8)
    story += [PageBreak(), Mark("About Acacia Lantern Stories"), Spacer(1, 0.4 * inch), Paragraph("About Acacia Lantern Stories", rh)] + [Paragraph(esc(t), ab) for t in [
        "Acacia Lantern Stories makes funny, warm books for readers aged 8 to 12, with brave characters, real places and puzzles you can solve.",
        "This book was written and illustrated with AI tools (ChatGPT and Claude). A person reviewed every page. We checked the clues so that a careful reader has everything Zee has: nothing important is hidden until the end.",
        "Did you solve it before Zee? Look back at the clue page and see which clue told you first."]] + \
        [Spacer(1, 0.5 * inch), RLImage(f"{BRAND}/acacia-lantern-stories-stacked.png", 1.4 * inch, 1.4 * inch * 713 / 1600)]

def build(contents, path):
    chapters = parse()
    story = []; front_matter(story, contents)
    for ch in chapters:
        if ch["n"] == 0 or ch["n"] == 11: story.append(Mark(("brk", ch["n"]), opener=False))
        if story and not isinstance(story[-1], PageBreak): story.append(PageBreak())
        chapter_flow(ch, story)
    rules = re.findall(r"^(Rule \d+)(: .+)$", open(MS, encoding="utf-8").read(), re.M)
    r8 = re.search(r"^RULE 8: (.+)$", open(MS, encoding="utf-8").read(), re.M).group(1)
    rules.insert(7, ("Rule 8", ": " + r8.capitalize()))
    back_matter(story, rules)
    from functools import partial
    from reportlab.pdfgen.canvas import Canvas
    d = Doc(path); d.build(story, canvasmaker=partial(Canvas, initialFontName="Al", initialFontSize=11.5, initialLeading=15)); return d, chapters, rules

if __name__ == "__main__":
    pdf = f"{FIN}/{N}_Paperback-Interior_5.5x8.5.pdf"
    contents = [("Chapter %d: %s" % (i, t) if i else t, 0) for i, t in [(1, "")]]
    d, chs, rules = build([("x", 0)] * 16, pdf)
    contents = [(f"{c['n']}. {c['title']}" if c["n"] else c["title"], d.marks[c["title"]]) for c in chs] + \
               [("Zee’s Rules of Detecting", d.marks["Zee’s Rules of Detecting"]), ("About Acacia Lantern Stories", d.marks["About Acacia Lantern Stories"])]
    d, chs, rules = build(contents, pdf)
    pages = d.page
    print("pages", pages, "marks", {k: v for k, v in d.marks.items()})
    json.dump({"pages": pages, "contents": contents, "rules": rules, "titles": {str(k): v for k, v in d.titles.items()}}, open(f"{FIN}/layout.json", "w"), ensure_ascii=False, indent=1)
    m = d.marks
    assert m["Can You Solve It Before Zee?"] % 2 == 1 and m["The Confession"] == m["Can You Solve It Before Zee?"] + 1, "clue page must sit alone on a right-hand page"
    assert m["The Rules of Detecting"] == 5
    print("clue page check OK")
    os.system(f"python3 {os.path.dirname(os.path.abspath(__file__))}/fixfonts.py '{pdf}'")
