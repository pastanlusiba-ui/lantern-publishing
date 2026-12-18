"""Parse manuscript-v3 of Our Solar System into spreads: main paragraphs, boxes and notes."""
import re
MS = "/home/claude/lantern-publishing/companies/discover/titles/our-solar-system-planet-by-planet/manuscript/manuscript-v3.md"
HEAD = re.compile(r"^(FACT BOX(: .*)?|HOW DO WE KNOW\?|KEEP YOUR EYES SAFE|MAP LABELS|TRY THIS|QUIZ|ANSWER BOX.*)$")
def clean(t):
    t = re.sub(r"\s*\[(ART|Community|Disclosure)[^\]]*\]", "", t).strip()
    return t
def parse():
    txt = open(MS, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"^## Spread (\d+) \(pages (\d+)-(\d+)\): (.+?)\n(.*?)(?=^## |\Z)", txt, re.S | re.M):
        n = int(m.group(1)); body = m.group(5).split("\n---")[0]
        blocks = [b.strip() for b in re.split(r"\n\s*\n", body) if b.strip()]
        sp = {"n": n, "pages": (int(m.group(2)), int(m.group(3))), "title": m.group(4).strip(), "main": [], "boxes": [], "notes": []}
        seen_box = False
        for b in blocks:
            lines = [l.strip() for l in b.split("\n") if l.strip()]
            if HEAD.match(lines[0]):
                seen_box = True; sp["boxes"].append({"head": lines[0], "rows": [clean(l) for l in lines[1:] if clean(l)]})
            else:
                t = clean(" ".join(lines))
                if not t: continue
                (sp["notes"] if seen_box else sp["main"]).append(t)
        out[n] = sp
    return out
def section(name):
    txt = open(MS, encoding="utf-8").read()
    m = re.search(r"^## " + re.escape(name) + r".*?\n(.*?)(?=^## |\Z)", txt, re.S | re.M)
    return m.group(1).split("\n---")[0].strip()
if __name__ == "__main__":
    for n, s in parse().items():
        print(n, s["pages"], s["title"], len(s["main"]), [b["head"] for b in s["boxes"]], s["notes"])
