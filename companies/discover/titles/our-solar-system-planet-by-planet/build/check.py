"""Preview + layout checks for Our Solar System spreads."""
import sys, numpy as np
from PIL import Image, ImageDraw
import sb
def fgmask(a):
    s = np.asarray(a.resize((int(17.25 * 30), int(8.75 * 30)))).astype(int)
    q = (s // 16).reshape(-1, 3); keys, cnt = np.unique(q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2], return_counts=True)
    bgs = [k for k, c in zip(keys, cnt) if c > 0.08 * len(q)]
    cols = [np.median(s.reshape(-1, 3)[(q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2]) == k], axis=0) for k in bgs]
    d = np.min([np.abs(s - c).max(axis=2) for c in cols], axis=0); return d > 45
def check(n, outdir):
    sb.RECTS.clear(); sb.LOG.clear()
    base = sb.art(n) if n not in (18, 20) else None
    c = sb.spread(n); probs = []
    fg = fgmask(base) if base is not None else None
    R = [r for r in sb.RECTS if r[0].startswith(f"S{n:02d}") or r[0].startswith(f"S{n} ")]
    for tag, kind, x0, y0, x1, y1 in R:
        if kind != "art":
            if x0 < 0.62 or x1 > 16.63 or y0 < 0.6 or y1 > 8.13: probs.append(f"{tag}: outside live area ({x0:.2f},{y0:.2f})-({x1:.2f},{y1:.2f})")
            if x1 > 8.0 and x0 < 9.25: probs.append(f"{tag}: crosses gutter band ({x0:.2f}-{x1:.2f})")
        if fg is not None and kind in ("text", "box", "label"):
            sub = fg[int(y0 * 30):int(y1 * 30) + 1, int(x0 * 30):int(x1 * 30) + 1]
            f = sub.mean() if sub.size else 0
            lim = {"text": 0.04, "box": 0.04, "label": 0.25}[kind]
            if f > lim: probs.append(f"{tag}: covers art {f:.0%}")
    for i in range(len(R)):
        for j in range(i + 1, len(R)):
            a, b = R[i], R[j]
            if a[2] < b[4] - 0.02 and b[2] < a[4] - 0.02 and a[3] < b[5] - 0.02 and b[3] < a[5] - 0.02: probs.append(f"overlap: {a[0]} / {b[0]}")
    p = c.resize((int(17.25 * 80), int(8.75 * 80)), Image.LANCZOS); d = ImageDraw.Draw(p)
    if "--marks" in sys.argv:
        for x in (0.125, 0.625, 8.0, 8.625, 9.25, 16.625, 17.125): d.line((x * 80, 0, x * 80, p.height), fill=(255, 0, 255) if x in (0.125, 17.125) else (0, 200, 255))
        for y in (0.125, 0.625, 8.125, 8.625): d.line((0, y * 80, p.width, y * 80), fill=(255, 0, 255) if y in (0.125, 8.625) else (0, 200, 255))
    p.save(f"{outdir}/sp{n:02d}.jpg", quality=82)
    lows = [l for l in sb.LOG if ":1" in l and float(l.split()[-1].split(":")[0]) < 4.5]
    return probs + [f"low contrast: {l}" for l in lows]
if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(range(1, 21))
    for n in ns:
        pr = check(n, "../preview"); print(f"S{n:02d}:", "OK" if not pr else ""); [print("   ", p) for p in pr]
