"""Drop unused Helvetica resource entries that reportlab leaves in page resources (KDP wants every font embedded)."""
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
src = sys.argv[1]; r = PdfReader(src); w = PdfWriter(clone_from=r); dropped = 0
for p in w.pages:
    fd = p["/Resources"].get("/Font")
    if not fd: continue
    fd = fd.get_object(); data = p.get_contents().get_data()
    for k in list(fd.keys()):
        if fd[k].get_object()["/BaseFont"] == "/Helvetica":
            assert (k + " ").encode() not in data, f"{k} used on a page"
            del fd[k]; dropped += 1
w.compress_identical_objects(); w.write(src)
fonts = set()
for p in PdfReader(src).pages:
    for v in (p["/Resources"].get("/Font") or {}).values(): fonts.add(v.get_object()["/BaseFont"])
print("dropped", dropped, "fonts now", sorted(fonts))
