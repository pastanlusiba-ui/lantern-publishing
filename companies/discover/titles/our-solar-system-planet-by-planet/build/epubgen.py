"""Solar copy: nav list passed in. Fixed-layout EPUBs (Kindle FXL and EPUB3 FXL), one image per page. Adapted from Big Love's build.py epub()."""
import io, os, zipfile, uuid, datetime
from html import escape as E
from PIL import Image
def _epub(sq, path, title, pub, alts, desc, px, q, kindle, nav, body):
    imgs = []
    for s in sq:
        b = io.BytesIO(); s.resize((px, px), Image.LANCZOS).save(b, "JPEG", quality=q, optimize=True); imgs.append(b.getvalue())
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "acacialantern/" + title.lower().replace(" ", "-") + ("-kindle" if kindle else "")))
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    z = zipfile.ZipFile(path, "w"); z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    Z = lambda n, d: z.writestr(n, d, compress_type=zipfile.ZIP_DEFLATED)
    Z("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    man = []; spine = []
    for i, im in enumerate(imgs):
        Z(f"OEBPS/img/p{i:02d}.jpg", im); lab = "Cover" if i == 0 else f"Page {i}"
        Z(f"OEBPS/p{i:02d}.xhtml", f'<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="UTF-8"/><title>{E(title)}: {lab}</title><meta name="viewport" content="width={px}, height={px}"/><style>html,body{{margin:0;padding:0;width:{px}px;height:{px}px;overflow:hidden}}img{{display:block;width:{px}px;height:{px}px}}</style></head><body><img src="img/p{i:02d}.jpg" alt="{E(alts[i])}"/></body></html>')
        props = ' properties="cover-image"' if i == 0 else ''
        man.append(f'<item id="i{i:02d}" href="img/p{i:02d}.jpg" media-type="image/jpeg"{props}/><item id="p{i:02d}" href="p{i:02d}.xhtml" media-type="application/xhtml+xml"/>')
        side = "center" if (kindle or i < 2) else ("right" if i % 2 else "left")
        spine.append(f'<itemref idref="p{i:02d}" properties="rendition:page-spread-{side}"/>')
    n = len(imgs) - 1
    Z("OEBPS/nav.xhtml", '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE html><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><meta charset="UTF-8"/><title>Contents</title></head><body><nav epub:type="toc" id="toc"><h1>Contents</h1><ol>'
      + "".join(f'<li><a href="p{i:02d}.xhtml">{E(t)}</a></li>' for i, t in nav) + f'</ol></nav><nav epub:type="landmarks" hidden=""><ol><li><a epub:type="cover" href="p00.xhtml">Cover</a></li><li><a epub:type="toc" href="p03.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="p{body:02d}.xhtml">Start</a></li></ol></nav><nav epub:type="page-list" hidden=""><ol>'
      + "".join(f'<li><a href="p{i:02d}.xhtml">{i}</a></li>' for i in range(1, n + 1)) + '</ol></nav></body></html>')
    km = f'<meta name="cover" content="i00"/><meta name="original-resolution" content="{px}x{px}"/><meta name="fixed-layout" content="true"/><meta name="book-type" content="children"/>' if kindle else '<meta name="cover" content="i00"/>'
    opf = f'''<?xml version="1.0" encoding="UTF-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en" prefix="rendition: http://www.idpf.org/vocab/rendition/#"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{E(title)}</dc:title><dc:creator>{E(pub)}</dc:creator><dc:publisher>{E(pub)}</dc:publisher><dc:language>en</dc:language><dc:date>2026</dc:date><dc:rights>Copyright © 2026 Acacia Lantern Publishing. All rights reserved.</dc:rights><dc:description>{E(desc)}</dc:description>
<meta property="dcterms:modified">{now}</meta><meta property="rendition:layout">pre-paginated</meta><meta property="rendition:orientation">auto</meta><meta property="rendition:spread">{"none" if kindle else "landscape"}</meta>{km}
<meta property="schema:accessMode">visual</meta><meta property="schema:accessMode">textual</meta><meta property="schema:accessModeSufficient">textual</meta><meta property="schema:accessibilityFeature">alternativeText</meta><meta property="schema:accessibilityFeature">printPageNumbers</meta><meta property="schema:accessibilityHazard">none</meta><meta property="schema:accessibilitySummary">Fixed-layout picture book. Every page is an image; each image has alternative text with the full page text and a description of the picture.</meta>
</metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>{"".join(man)}</manifest><spine>{"".join(spine)}</spine></package>'''
    Z("OEBPS/content.opf", opf); z.close(); return round(os.path.getsize(path) / 1e6, 2)
def make(sq, fin, n, title, pub, alts, desc, nav, body):
    assert len(alts) == len(sq)
    return {"kindle_epub": _epub(sq, f"{fin}/{n}_Kindle-FXL.epub", title, pub, alts, desc, 1400, 68, True, nav, body),
            "epub3": _epub(sq, f"{fin}/{n}_EPUB3-FXL.epub", title, pub, alts, desc, 1400, 68, False, nav, body)}
