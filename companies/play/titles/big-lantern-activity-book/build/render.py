"""Drawing back-ends for icon primitives: reportlab (PDF) and Pillow (checking).
Line weights are absolute points and never scale (KDP floor 0.75 pt). Offline, no network.
"""
import math
from PIL import Image, ImageDraw
import numpy as np

WT = {'m': 1.1, 'd': 0.8, 'b': 1.6, 'x': 2.2}   # points; nothing below 0.75 pt (KDP K6)
MIN_LW = 0.75

def place(prims, x, y, size, flip=False, ydown_page=False):
    """Map 100-unit icon prims into page points. (x, y) is the top-left of the icon box in PDF
    coordinates (y up). Returns new prims with absolute coordinates (y up)."""
    s = size / 100.0
    out = []
    for p in prims:
        pts = []
        for (px, py) in p['pts']:
            if flip:
                px = 100 - px
            pts.append((x + px * s, y - py * s))
        q = dict(p); q['pts'] = pts
        out.append(q)
    return out

def bbox(prims):
    xs = [x for p in prims for x, _ in p['pts']]; ys = [y for p in prims for _, y in p['pts']]
    return min(xs), min(ys), max(xs), max(ys)

# ---------------- reportlab ----------------
def draw_pdf(c, prims, wt_scale=1.0):
    c.setLineJoin(1); c.setLineCap(1)
    for p in prims:
        lw = max(WT.get(p['wt'], 1.0) * wt_scale, MIN_LW)
        c.setLineWidth(lw)
        pts = p['pts']
        if len(pts) < 2:
            continue
        path = c.beginPath()
        path.moveTo(*pts[0])
        for q in pts[1:]:
            path.lineTo(*q)
        if p['k'] == 'P':
            path.close()
        if p['k'] == 'L' or p['fill'] == 'n':
            c.setStrokeGray(0); c.drawPath(path, stroke=1, fill=0)
        elif p['fill'] == 'w':
            c.setFillGray(1); c.setStrokeGray(0); c.drawPath(path, stroke=1, fill=1)
        else:
            c.setFillGray(0); c.setStrokeGray(0); c.drawPath(path, stroke=1, fill=1)
    c.setFillGray(0); c.setStrokeGray(0)

# ---------------- Pillow (for verification) ----------------
def raster(prims, box, dpi=100, silhouette=False):
    """Render prims (page points, y up) inside box=(x0,y0,x1,y1) to a 1-bit-like numpy array (1 = ink).
    silhouette=True fills every closed shape black (union mask)."""
    x0, y0, x1, y1 = box
    k = dpi / 72.0
    W, H = int(math.ceil((x1 - x0) * k)), int(math.ceil((y1 - y0) * k))
    im = Image.new('L', (W, H), 255)
    d = ImageDraw.Draw(im)
    tr = lambda pt: ((pt[0] - x0) * k, (y1 - pt[1]) * k)
    for p in prims:
        pts = [tr(q) for q in p['pts']]
        lw = max(1, int(round(max(WT.get(p['wt'], 1.0), MIN_LW) * k)))
        if silhouette:
            if p['k'] == 'P':
                d.polygon(pts, fill=0)
            else:
                d.line(pts, fill=0, width=lw)
            continue
        if p['k'] == 'L' or p['fill'] == 'n':
            if p['k'] == 'P':
                pts = pts + [pts[0]]
            d.line(pts, fill=0, width=lw, joint='curve')
        else:
            d.polygon(pts, fill=255 if p['fill'] == 'w' else 0)
            d.line(pts + [pts[0]], fill=0, width=lw, joint='curve')
    return (np.array(im) < 128).astype(np.uint8)

def unit_mask(prims, res=200):
    """Union silhouette of 100-unit prims on a res x res grid (y down), with margin."""
    pad = 0.15
    k = res / (100 * (1 + 2 * pad))
    im = Image.new('L', (res, res), 0)
    d = ImageDraw.Draw(im)
    tr = lambda pt: ((pt[0] + 100 * pad) * k, (pt[1] + 100 * pad) * k)
    for p in prims:
        pts = [tr(q) for q in p['pts']]
        if p['k'] == 'P':
            d.polygon(pts, fill=255)
        else:
            d.line(pts, fill=255, width=max(2, int(1.6 * k)))
    return (np.array(im) > 127).astype(np.uint8), k, pad

def trace_outline(mask):
    """Moore-neighbour trace of the largest blob's outer boundary. Returns list of (col,row)."""
    lab, n = label(mask)
    if n == 0:
        return []
    sizes = np.bincount(lab.ravel())[1:]
    big = 1 + int(np.argmax(sizes))
    m = (lab == big)
    rows, cols = np.nonzero(m)
    start = (rows.min(), cols[rows == rows.min()].min())
    H, Wd = m.shape
    nb = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]
    b = start; c_dir = 6
    out = [b]
    for _ in range(200000):
        found = False
        for i in range(8):
            d = (c_dir + i) % 8
            r, c = b[0] + nb[d][0], b[1] + nb[d][1]
            if 0 <= r < H and 0 <= c < Wd and m[r, c]:
                b = (r, c); c_dir = (d + 5) % 8; found = True
                break
        if not found or b == start:
            break
        out.append(b)
    return [(c, r) for r, c in out]

def label(mask):
    """4-connected component labelling (pure numpy/python, no scipy)."""
    H, W = mask.shape
    lab = np.zeros((H, W), dtype=np.int32)
    n = 0
    for r0 in range(H):
        row = mask[r0]
        for c0 in np.nonzero(row)[0]:
            if lab[r0, c0]:
                continue
            n += 1
            stack = [(r0, c0)]
            lab[r0, c0] = n
            while stack:
                r, c = stack.pop()
                for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= rr < H and 0 <= cc < W and mask[rr, cc] and not lab[rr, cc]:
                        lab[rr, cc] = n
                        stack.append((rr, cc))
    return lab, n

def dilate(mask, r):
    out = mask.copy()
    for _ in range(r):
        m = out.copy()
        m[1:, :] |= out[:-1, :]; m[:-1, :] |= out[1:, :]; m[:, 1:] |= out[:, :-1]; m[:, :-1] |= out[:, 1:]
        out = m
    return out

def simplify(pts, eps):
    """Douglas-Peucker on a closed polygon."""
    def dp(seg):
        if len(seg) < 3:
            return seg
        (x1, y1), (x2, y2) = seg[0], seg[-1]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1e-9
        dmax, idx = -1, 0
        for i in range(1, len(seg) - 1):
            x0, y0 = seg[i]
            dist = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / L
            if dist > dmax:
                dmax, idx = dist, i
        if dmax > eps:
            return dp(seg[:idx + 1])[:-1] + dp(seg[idx:])
        return [seg[0], seg[-1]]
    if len(pts) < 4:
        return pts
    # split at farthest point from first
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    a = dp(pts[:far + 1]); b = dp(pts[far:] + [pts[0]])
    return a[:-1] + b[:-1]
