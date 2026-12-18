"""Reflowable EPUB3 and Kindle EPUB for The Rooftop Detectives, from the same parse as the paperback (rb.py)."""
import os, re, io, uuid, zipfile, datetime, json
from html import escape as E
from PIL import Image
import rb
FIN = rb.FIN; N = rb.N
ALT = {
 1: "A green notebook held shut with a band, a pencil on top, lying on a round table in front of a doorway.",
 2: "A tall layered cake topped with a flower, on a cake stand, beside an apron with a hen pattern hanging on a hook.",
 3: "An empty table with a pale round mark where a cake stood, and a half-open door behind it.",
 4: "A monkey sitting on a garden wall, looking up at a tall block of flats with balconies.",
 5: "An open book of ruled columns on a desk by a barred window, with a pen and a mug.",
 6: "Two pairs of legs and trainers poking out from behind a big potted plant: a girl in a skirt and knee socks, and a boy in trousers. A toy dinosaur hides in the leaves.",
 7: "A front door with potted plants on each side and a bakery box tied with string on the doormat.",
 8: "A small open key box on a wall with a hook inside, beside a clipboard with a sign-out sheet.",
 9: "Black water tanks on a roof with leafy branches beside them and the sun setting behind.",
 10: "Cucu, in a long skirt and cardigans, opens the roof door at the top of the stairs. Zee and Tom wait on the steps below.",
 11: "A ring light on a small tripod beside a pair of trainers with laces.",
 12: "Baking things on a table: two bowls, a wooden spoon, a cake tin, a paper bag of sugar, a box of eggs, three mangoes and a toy dinosaur.",
 13: "A party table with a cake, cups and folding chairs under a string of bunting.",
}
CSS = """body{font-family:serif;line-height:1.45;margin:0 4%}
p{margin:0;text-indent:1.4em;text-align:justify}
p.first,p.after{text-indent:0}
h1{font-variant:small-caps;font-weight:normal;text-align:center;font-size:1.5em;margin:0.4em 0 1.2em}
p.chno{text-indent:0;text-align:center;font-variant:small-caps;margin-top:0.6em}
div.head{text-align:center;margin:1.5em 0 0.4em}
div.head img{width:50%;max-width:600px}
p.caps{text-indent:0;text-align:center;letter-spacing:0.06em;margin:0.8em 0 0.5em}
div.note{margin:0.6em 0 0.8em 1.6em}
div.note p{text-indent:0;text-align:left}
p.chat{text-indent:-1.2em;margin-left:2.4em;text-align:left;font-size:0.95em;margin-bottom:0.2em}
span.sc{font-variant:small-caps}
ol.clues{margin:0.8em 0 0.8em 1.2em;padding-left:1em}
ol.clues li{margin-bottom:0.3em}
.center{text-align:center;text-indent:0}
p.small{text-indent:0;font-size:0.85em;margin-bottom:0.6em;text-align:left}
"""
def page(title, body, kindle):
    return (f'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en-GB" xml:lang="en-GB">'
            f'<head><meta charset="UTF-8"/><title>{E(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>{body}</body></html>')
def sc_line(ln):
    m = re.match(r"^(Rule \d+|ROOF KEY|CASE \d+)(: .*)$", ln)
    return f'<span class="sc">{E(m.group(1))}</span>{E(m.group(2))}' if m else E(ln)
def chapter_html(ch):
    k = ch["n"]; out = []
    if k:
        out.append(f'<section epub:type="chapter" role="doc-chapter"><div class="head"><img src="img/ch{k:02d}.jpg" alt="{E(ALT[k])}"/></div>'
                   f'<p class="chno">Chapter {k}</p><h1>{E(ch["title"])}</h1>')
    else:
        out.append('<section epub:type="chapter" role="doc-chapter"><h1>Can You Solve It Before Zee?</h1>')
    rb.CLUE[0] = (k == 0); prev = None; first = True; inlist = False
    for b in ch["blocks"]:
        kd = rb.kind(b, prev)
        if inlist and kd != "list": out.append("</ol>"); inlist = False
        if kd == "p":
            cls = ' class="first"' if first else (' class="after"' if prev in ("caps", "note", "chat", "list") else "")
            out.append(f"<p{cls}>{E(b)}</p>"); first = False
        elif kd == "chat":
            m = rb.CHAT_RE.match(b); out.append(f'<p class="chat"><span class="sc">{E(m.group(1))}</span>{E(m.group(2) or "")}: {E(m.group(3))}</p>')
        elif kd == "caps": out.append(f'<p class="caps">{E(b)}</p>')
        elif kd == "note": out.append('<div class="note">' + "".join(f"<p>{sc_line(l)}</p>" for l in b.split("\n")) + "</div>")
        elif kd == "list":
            if not inlist: out.append('<ol class="clues">'); inlist = True
            out.append(f"<li>{E(re.sub(r'^\d+\. ', '', b))}</li>")
        prev = kd
    if inlist: out.append("</ol>")
    out.append("</section>"); return "".join(out)

def make(kindle):
    chapters = rb.parse(); lay = json.load(open(f"{FIN}/layout.json")); rules = lay["rules"]
    path = f"{FIN}/{N}_{'Kindle' if kindle else 'EPUB3'}-reflowable.epub"
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "acacialantern/rooftop-detectives-mango-cake" + ("-kindle" if kindle else "")))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    z = zipfile.ZipFile(path, "w"); z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    Z = lambda n, d: z.writestr(n, d, compress_type=zipfile.ZIP_DEFLATED)
    Z("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    Z("OEBPS/style.css", CSS)
    man, spine, toc = [], [], []
    cv = Image.open(f"{FIN}/{N}_Kindle-Cover_1600x2560.jpg"); b = io.BytesIO(); cv.save(b, "JPEG", quality=85); Z("OEBPS/img/cover.jpg", b.getvalue())
    man.append('<item id="cover-img" href="img/cover.jpg" media-type="image/jpeg" properties="cover-image"/>')
    for k in range(1, 14):
        b = io.BytesIO(); Image.open(f"{rb.HEADS}/CH{k:02d}-1200.jpg").convert("L").save(b, "JPEG", quality=85, optimize=True)
        Z(f"OEBPS/img/ch{k:02d}.jpg", b.getvalue()); man.append(f'<item id="ch{k:02d}-img" href="img/ch{k:02d}.jpg" media-type="image/jpeg"/>')
    def add(fid, title, body, lin=True, intoc=True):
        Z(f"OEBPS/{fid}.xhtml", page(title, body, kindle)); man.append(f'<item id="{fid}" href="{fid}.xhtml" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="{fid}"{"" if lin else " linear=\"no\""}/>')
        if intoc: toc.append((fid, title))
    add("cover", "Cover", f'<div class="center"><img src="img/cover.jpg" alt="Cover: {E(rb.TITLE)}. Zee and her cousin Tom stand on the roof of their block of flats between black water tanks and washing lines, with Cucu in the doorway behind them." style="max-width:100%;height:auto"/></div>')
    add("title", "Title page", f'<h1 style="margin-top:2em">The Rooftop Detectives</h1><p class="center"><i>The Case of the Missing Mango Cake</i></p><p class="center" style="margin-top:3em"><span class="sc">Acacia Lantern Stories</span></p>')
    cp = ["This is a work of fiction. Jacaranda Court and everyone who lives there are made up. Any likeness to real people is by chance.",
          "Text and pictures created with AI tools (ChatGPT and Claude) and reviewed by a person.",
          "Copyright \u00a9 2026 Acacia Lantern Publishing. All rights reserved. No part of this book may be copied without permission, except short quotations in reviews.",
          "Published by Acacia Lantern Stories. For readers aged 8 to 12. UK spelling."]
    add("copyright", "Copyright", f'<p class="small"><i>{E(rb.TITLE)}</i></p>' + "".join(f'<p class="small">{E(t)}</p>' for t in cp), intoc=False)
    first_ch = None
    for ch in chapters:
        fid = f"ch{ch['n']:02d}" if ch["n"] else "clues"; first_ch = first_ch or fid
        add(fid, f"{ch['n']}. {ch['title']}" if ch["n"] else ch["title"], chapter_html(ch))
    add("rules", "Zee’s Rules of Detecting", '<h1>Zee’s Rules of Detecting</h1>' + "".join(f'<p class="after"><span class="sc">{E(a)}</span>{E(b)}</p>' for a, b in rules))
    add("about", "About Acacia Lantern Stories", '<h1>About Acacia Lantern Stories</h1>' + "".join(f'<p class="after" style="margin-bottom:0.7em">{E(t)}</p>' for t in [
        "Acacia Lantern Stories makes funny, warm books for readers aged 8 to 12, with brave characters, real places and puzzles you can solve.",
        "This book was written and illustrated with AI tools (ChatGPT and Claude). A person reviewed every page. We checked the clues so that a careful reader has everything Zee has: nothing important is hidden until the end.",
        "Did you solve it before Zee? Look back at the clue page and see which clue told you first."]))
    spine.insert(3, '<itemref idref="nav"/>')
    navl = "".join(f'<li><a href="{f}.xhtml">{E(t)}</a></li>' for f, t in toc)
    Z("OEBPS/nav.xhtml", page("Contents", f'<nav epub:type="toc" id="toc" role="doc-toc"><h1>Contents</h1><ol>{navl}</ol></nav>'
      f'<nav epub:type="landmarks" hidden=""><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li><li><a epub:type="toc" href="nav.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="{first_ch}.xhtml">Start reading</a></li></ol></nav>', kindle))
    # NCX for older Kindle readers
    ncx = "".join(f'<navPoint id="n{i}" playOrder="{i + 1}"><navLabel><text>{E(t)}</text></navLabel><content src="{f}.xhtml"/></navPoint>' for i, (f, t) in enumerate(toc))
    Z("OEBPS/toc.ncx", f'<?xml version="1.0" encoding="UTF-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{E(rb.TITLE)}</text></docTitle><navMap>{ncx}</navMap></ncx>')
    man.append('<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')
    desc = ("The mango cake has vanished, and the whole of Jacaranda Court blames the monkeys. Eleven-year-old Zee has a green notebook full of Rules of Detecting. "
            "Her cousin Tom, visiting from Birmingham, has a lot of questions. Together they have until the party to follow the clues around their block of flats in Nairobi. Can you solve it before Zee?")
    opf = f'''<?xml version="1.0" encoding="UTF-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en-GB"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{E(rb.TITLE)}</dc:title><dc:creator>Acacia Lantern Stories</dc:creator><dc:publisher>Acacia Lantern Publishing</dc:publisher><dc:language>en-GB</dc:language><dc:date>2026</dc:date>
<dc:rights>Copyright © 2026 Acacia Lantern Publishing. All rights reserved.</dc:rights><dc:description>{E(desc)}</dc:description><meta property="dcterms:modified">{now}</meta><meta name="cover" content="cover-img"/>
<meta property="schema:accessMode">textual</meta><meta property="schema:accessMode">visual</meta><meta property="schema:accessModeSufficient">textual</meta><meta property="schema:accessibilityFeature">alternativeText</meta><meta property="schema:accessibilityFeature">structuralNavigation</meta><meta property="schema:accessibilityFeature">tableOfContents</meta><meta property="schema:accessibilityHazard">none</meta><meta property="schema:accessibilitySummary">Reflowable novel. Each chapter opens with a black-and-white picture that has alternative text.</meta>
</metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="style.css" media-type="text/css"/>{"".join(man)}</manifest><spine toc="ncx">{"".join(spine)}</spine></package>'''
    Z("OEBPS/content.opf", opf); z.close(); return path, round(os.path.getsize(path) / 1e6, 2)

if __name__ == "__main__":
    for kd in (True, False): print(make(kd))
