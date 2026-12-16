"""Vector icon library for The Big Lantern Activity Book.
Every icon is a list of primitives in a 100 x 100 box, y pointing down.
Primitive: dict(k='P'|'L', pts=[(x,y)...], fill='w'|'k'|'n', wt='m'|'d', tag=str)
  'P' closed polygon, 'L' open polyline. fill w=white with black outline, k=solid black, n=outline only.
Pure black and white only. No network, no files. Offline.
"""
import math

def ell(cx, cy, rx, ry, rot=0.0, n=72):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out

def arc(cx, cy, rx, ry, a0, a1, n=24):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def rrect(x0, y0, x1, y1, r):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        pts += arc(cx, cy, r, r, a0, a0 + 90, 6)
    return pts

def star(cx, cy, ro, ri, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + 180.0 * i / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def smooth(pts, n=8):
    """Catmull-Rom through control points (open)."""
    if len(pts) < 3:
        return list(pts)
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                                    + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2)))
    out.append(pts[-1])
    return out

def band(pts, w0, w1=None, cap=True):
    """Closed polygon of a polyline thickened from width w0 to w1."""
    if w1 is None:
        w1 = w0
    n = len(pts)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = (w0 + (w1 - w0) * i / max(n - 1, 1)) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    if cap:
        x, y = pts[-1]
        endcap = []
        return L + R[::-1]
    return L + R[::-1]

def leafshape(x0, y0, x1, y1, bulge=0.35, n=16):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    nx, ny = -dy * bulge, dx * bulge
    side1 = smooth([(x0, y0), (mx + nx, my + ny), (x1, y1)], n)
    side2 = smooth([(x1, y1), (mx - nx, my - ny), (x0, y0)], n)
    return side1 + side2[1:-1]

def stripes_in_ellipse(cx, cy, rx, ry, ys, th):
    """Horizontal bars clipped to an ellipse (for zebra, bee)."""
    out = []
    for y in ys:
        q = []
        for yy in (y - th / 2, y + th / 2):
            t = 1 - ((yy - cy) / ry) ** 2
            if t <= 0.02:
                return_ = None
                q = None
                break
            hw = rx * math.sqrt(t) * 0.98
            q.append((cx - hw, yy, cx + hw))
        if q:
            (a0, y0, b0), (a1, y1, b1) = q
            out.append([(a0, y0), (b0, y0), (b1, y1), (a1, y1)])
    return out

def wavy_circle(cx, cy, r, bumps, depth, n=180):
    return [(cx + (r + depth * math.cos(bumps * 2 * math.pi * i / n)) * math.cos(2 * math.pi * i / n),
             cy + (r + depth * math.cos(bumps * 2 * math.pi * i / n)) * math.sin(2 * math.pi * i / n)) for i in range(n)]

# primitive constructors
def W(pts, wt='m', tag=''): return dict(k='P', pts=list(pts), fill='w', wt=wt, tag=tag)
def K(pts, wt='m', tag=''): return dict(k='P', pts=list(pts), fill='k', wt=wt, tag=tag)
def O(pts, wt='m', tag=''): return dict(k='P', pts=list(pts), fill='n', wt=wt, tag=tag)
def Ln(pts, wt='d', tag=''): return dict(k='L', pts=list(pts), fill='n', wt=wt, tag=tag)
def dot(x, y, r=2.2, tag='det'): return K(ell(x, y, r, r, n=20), 'd', tag)
def eye(x, y, r=3.0): return [K(ell(x, y, r, r, n=24), 'd', 'det')]

ICONS = {}
def icon(name):
    def deco(f):
        ICONS[name] = f
        return f
    return deco

# ---------------- garden and farm ----------------
@icon('apple')
def _():
    return [W(ell(50, 60, 32, 30)), Ln([(50, 32), (52, 16)], 'm'), W(leafshape(53, 24, 74, 12), 'd'),
            Ln(arc(50, 60, 22, 20, 200, 250, 6), 'd', 'det')]

@icon('leaf')
def _():
    return [W(leafshape(18, 84, 84, 16, 0.32)), Ln([(18, 84), (84, 16)], 'd', 'det'),
            Ln([(40, 62), (36, 44)], 'd', 'det'), Ln([(52, 50), (49, 31)], 'd', 'det'),
            Ln([(40, 62), (58, 64)], 'd', 'det'), Ln([(52, 50), (70, 52)], 'd', 'det'), Ln([(18, 84), (10, 92)], 'm')]

@icon('flower')
def _():
    out = [Ln([(50, 50), (50, 95)], 'm'), W(leafshape(50, 80, 74, 66), 'd')]
    for i in range(6):
        a = math.radians(i * 60 - 90)
        out.append(W(ell(50 + 20 * math.cos(a), 38 + 20 * math.sin(a), 12, 8, i * 60 - 90)))
    out.append(W(ell(50, 38, 11, 11)))
    out.append(dot(46, 36, 1.6)); out.append(dot(54, 40, 1.6))
    return out

@icon('pot')
def _():
    return [W(leafshape(50, 38, 30, 12), 'd'), W(leafshape(50, 38, 70, 12), 'd'), W(leafshape(50, 38, 50, 6), 'd'),
            W([(28, 50), (72, 50), (66, 94), (34, 94)]), W(rrect(22, 40, 78, 52, 2))]

@icon('snail')
def _():
    body = smooth([(8, 86), (20, 80), (60, 80), (86, 82), (94, 88), (86, 92), (14, 92), (8, 86)], 6)
    spiral = [(56 + (22 - 2.6 * t) * math.cos(t), 52 + (22 - 2.6 * t) * math.sin(t)) for t in [i * 0.2 for i in range(40)]]
    return [Ln([(16, 82), (10, 62)], 'd'), Ln([(22, 82), (22, 62)], 'd'), dot(10, 61, 2.4), dot(22, 61, 2.4),
            W(body), W(ell(56, 54, 27, 27)), Ln(spiral, 'd', 'det')]

@icon('bee')
def _():
    out = [W(ell(40, 30, 16, 12, -30), 'd'), W(ell(60, 30, 16, 12, 30), 'd'), W(ell(50, 60, 30, 20))]
    for q in stripes_in_ellipse(50, 60, 30, 20, [], 0):
        out.append(K(q, 'd', 'det'))
    for x in (44, 58):
        out.append(K([(x, 41), (x + 7, 42), (x + 7, 78), (x, 79)], 'd', 'det'))
    out += [W(ell(17, 58, 10, 10)), dot(14, 56, 2), Ln([(14, 49), (8, 38)], 'd'), Ln([(19, 49), (22, 38)], 'd'),
            K([(80, 56), (92, 60), (80, 64)], 'd')]
    return out

@icon('butterfly')
def _():
    return [W(ell(30, 36, 22, 18, -25)), W(ell(70, 36, 22, 18, 25)), W(ell(34, 68, 15, 13, 20)), W(ell(66, 68, 15, 13, -20)),
            O(ell(30, 36, 8, 6, -25), 'd', 'det'), O(ell(70, 36, 8, 6, 25), 'd', 'det'),
            K(ell(50, 52, 5, 26), 'm'), Ln([(48, 28), (40, 12)], 'd'), Ln([(52, 28), (60, 12)], 'd'), dot(40, 12, 2), dot(60, 12, 2)]

@icon('wateringcan')
def _():
    return [W(band(smooth([(66, 44), (80, 30), (88, 46), (82, 70)], 6), 6), 'm'),
            W(band([(30, 70), (8, 34)], 9, 5), 'm'), W(ell(8, 30, 9, 5, -55), 'm'),
            W(rrect(24, 44, 76, 92, 6)), Ln([(30, 56), (70, 56)], 'd', 'det')]

@icon('egg')
def _():
    pts = [(50 + 25 * math.sin(t) * (1 - 0.12 * math.cos(t)), 58 - 34 * math.cos(t)) for t in [2 * math.pi * i / 72 for i in range(72)]]
    return [W(pts)]

@icon('hen')
def _():
    return [Ln([(42, 76), (40, 94), (34, 96)], 'm'), Ln([(54, 76), (54, 94), (60, 96)], 'm'),
            W([(18, 50), (6, 22), (16, 26), (12, 12), (26, 30), (30, 50)]),
            W(ell(46, 58, 30, 22)), W(ell(70, 30, 13, 13)),
            W(wavy_circle(70, 16, 6, 4, 1.6), 'd'),
            K([(82, 28), (94, 32), (82, 36)], 'd'), W(ell(80, 44, 4, 6), 'd'), dot(73, 27, 2.4),
            Ln(arc(44, 58, 18, 12, 10, 160), 'd', 'det')]

@icon('chick')
def _():
    return [W(ell(46, 64, 26, 24)), W(ell(64, 36, 15, 15)), K([(76, 34), (90, 38), (76, 42)], 'd'), dot(66, 32, 2.5),
            Ln([(40, 88), (38, 98)], 'm'), Ln([(52, 88), (54, 98)], 'm'), Ln(arc(42, 64, 14, 10, 20, 150), 'd', 'det')]

@icon('duck')
def _():
    return [W(smooth([(10, 52), (30, 62), (70, 64), (88, 50), (80, 80), (40, 86), (16, 74), (10, 52)], 6)),
            W(ell(72, 32, 14, 13)), W([(82, 34), (98, 36), (96, 42), (82, 40)], 'd'), dot(74, 28, 2.4),
            Ln(arc(48, 70, 18, 9, 200, 340), 'd', 'det')]

@icon('sheep')
def _():
    return [Ln([(34, 74), (34, 94)], 'm'), Ln([(64, 74), (64, 94)], 'm'),
            W(wavy_circle(48, 56, 30, 9, 4)), K(ell(82, 50, 11, 15, -20)), W(ell(86, 50, 3, 3), 'd')]

@icon('pond')
def _():
    return [W(ell(50, 62, 46, 22)), Ln(arc(40, 60, 14, 5, 200, 340), 'd', 'det'), Ln(arc(62, 68, 12, 4, 200, 340), 'd', 'det'),
            Ln([(80, 46), (82, 20)], 'd'), Ln([(86, 48), (90, 26)], 'd'), K(ell(82, 22, 3, 7), 'd'), K(ell(90, 28, 3, 7), 'd')]

@icon('barn')
def _():
    return [W([(14, 46), (50, 14), (86, 46), (86, 94), (14, 94)]), W(rect(36, 60, 64, 94), 'm'),
            Ln([(36, 60), (64, 94)], 'd', 'det'), Ln([(64, 60), (36, 94)], 'd', 'det'), W(rect(42, 32, 58, 46), 'd'),
            Ln([(50, 32), (50, 46)], 'd', 'det')]

@icon('tractor')
def _():
    return [W([(20, 66), (20, 46), (52, 46), (52, 18), (82, 18), (84, 66)]), W(rect(56, 24, 76, 44), 'd'),
            W(rect(10, 46, 22, 60), 'd'), W(rect(14, 30, 20, 46), 'd'),
            W(ell(70, 70, 22, 22)), W(ell(70, 70, 8, 8), 'd'), W(ell(26, 78, 14, 14)), W(ell(26, 78, 5, 5), 'd')]

# ---------------- seaside ----------------
@icon('crab')
def _():
    out = []
    for s in (-1, 1):
        for i, a in enumerate((20, 40, 60)):
            x0 = 50 + s * 22
            out.append(W(band([(x0, 62 + i * 4), (50 + s * (40 + i * 4), 70 + i * 6), (50 + s * (44 + i * 4), 88)], 4.5), 'd', f'leg{s}{i}'))
        out.append(W(band([(50 + s * 18, 50), (50 + s * 32, 34), (50 + s * 34, 26)], 6), 'd', f'arm{s}'))
        out.append(W([(50 + s * 28, 30), (50 + s * 44, 6), (50 + s * 46, 24), (50 + s * 38, 22), (50 + s * 38, 30)], 'm', f'claw{s}'))
    out += [W(ell(50, 58, 30, 18), 'm', 'body'), Ln([(42, 42), (40, 30)], 'd'), Ln([(58, 42), (60, 30)], 'd'),
            dot(40, 29, 3, 'eyeL'), dot(60, 29, 3, 'eyeR'), Ln(arc(50, 58, 14, 6, 20, 160), 'd', 'det')]
    return out

@icon('fish')
def _():
    return [W([(70, 50), (94, 30), (90, 50), (94, 70)]), W(ell(44, 50, 32, 20)), dot(26, 45, 3),
            Ln(arc(40, 50, 6, 14, -70, 70), 'd', 'det'), W([(40, 31), (56, 20), (60, 33)], 'd')]

@icon('starfish')
def _():
    return [W(smooth(star(50, 54, 46, 20) + [star(50, 54, 46, 20)[0]], 4)), dot(50, 54, 2), dot(50, 36, 1.6), dot(66, 50, 1.6),
            dot(34, 50, 1.6), dot(40, 68, 1.6), dot(60, 68, 1.6)]

@icon('octopus')
def _():
    out = []
    for i, x in enumerate((24, 40, 60, 76)):
        d = -1 if x < 50 else 1
        out.append(W(band(smooth([(x + 4 * (-d), 56), (x + d * 6, 74), (x - d * 2, 86), (x + d * 8, 96)], 6), 9, 3), 'm'))
    out += [W(ell(50, 38, 28, 30)), dot(40, 42, 3.4), dot(60, 42, 3.4), Ln(arc(50, 50, 6, 3, 20, 160), 'd', 'det')]
    return out

@icon('shell')
def _():
    edge = []
    for i in range(9):
        a0 = 200 + i * (140 / 9)
        edge += arc(50, 74, 44, 52, a0, a0 + 140 / 9, 5)[:-1]
    pts = [(50, 76)] + edge + [(50, 76)]
    out = [W([(36, 72), (64, 72), (66, 90), (34, 90)], 'd'), W(pts)]
    for i in range(1, 9):
        a = math.radians(200 + i * (140 / 9))
        out.append(Ln([(50, 76), (50 + 40 * math.cos(a), 74 + 46 * math.sin(a))], 'd', 'det'))
    return out

@icon('gull')
def _():
    return [Ln([(46, 70), (44, 90)], 'm'), Ln([(56, 70), (58, 90)], 'm'),
            W(smooth([(8, 50), (30, 46), (60, 44), (80, 40), (90, 52), (70, 70), (34, 70), (8, 50)], 6)),
            K([(12, 46), (30, 40), (44, 48), (30, 54)], 'd'),
            W(ell(80, 34, 11, 10)), W([(88, 34), (100, 38), (88, 40)], 'd'), dot(82, 31, 2)]

@icon('nest')
def _():
    return [W(ell(36, 50, 12, 15)), W(ell(56, 48, 12, 15)), W(arc(50, 56, 44, 28, 0, 180, 30)), Ln(arc(50, 60, 34, 18, 20, 160), 'd', 'det'),
            Ln(arc(50, 66, 26, 14, 30, 150), 'd', 'det')]

@icon('pool')
def _():
    return [W(ell(16, 60, 14, 12)), W(ell(84, 62, 14, 14)), W(ell(50, 66, 38, 18)), Ln(arc(46, 64, 12, 4, 200, 340), 'd', 'det'),
            W(ell(70, 44, 10, 8)), W(ell(28, 46, 9, 7))]

@icon('boat')
def _():
    return [W([(48, 8), (48, 62), (16, 62)]), W([(54, 14), (82, 60), (54, 60)]), Ln([(50, 6), (50, 66)], 'm'),
            W([(8, 66), (92, 66), (78, 86), (20, 86)])]

@icon('dolphin')
def _():
    body = smooth([(4, 56), (14, 48), (40, 36), (66, 40), (84, 54), (96, 50)], 8)
    under = smooth([(96, 50), (86, 64), (60, 62), (34, 62), (16, 60), (4, 58)], 8)
    return [W([(88, 54), (100, 36), (98, 56), (100, 74)]), W(body + under), W([(46, 38), (54, 20), (62, 40)]),
            W([(38, 60), (36, 74), (48, 62)], 'd'), dot(20, 50, 2)]

# ---------------- rainforest ----------------
@icon('frog')
def _():
    return [W(ell(22, 82, 16, 8)), W(ell(78, 82, 16, 8)), W(ell(50, 64, 34, 24)), W(ell(33, 38, 12, 12)), W(ell(67, 38, 12, 12)),
            dot(33, 38, 4.5), dot(67, 38, 4.5), Ln(arc(50, 60, 18, 8, 20, 160), 'd', 'det'), W(ell(34, 80, 8, 6), 'd'), W(ell(66, 80, 8, 6), 'd')]

@icon('toucan')
def _():
    bill = smooth([(56, 24), (78, 18), (98, 28), (90, 40), (62, 38)], 6)
    return [Ln([(10, 92), (92, 92)], 'm'), W([(36, 70), (28, 96), (42, 96), (48, 74)]),
            K(ell(44, 56, 20, 28)), W(ell(50, 30, 15, 14)), W(bill), Ln([(62, 31), (92, 30)], 'd', 'det'), dot(52, 27, 2.6),
            W(ell(46, 46, 9, 8), 'd')]

@icon('sloth')
def _():
    return [W(ell(50, 52, 36, 32)), W(ell(50, 56, 24, 20)), K(ell(38, 52, 10, 6, 20)), K(ell(62, 52, 10, 6, -20)),
            W(ell(38, 51, 2.6, 2.6), 'd'), W(ell(62, 51, 2.6, 2.6), 'd'), K(ell(50, 62, 5, 3.5), 'd'), Ln(arc(50, 66, 7, 4, 20, 160), 'd', 'det')]

@icon('jaguar')
def _():
    out = [W(ell(26, 28, 11, 11)), W(ell(74, 28, 11, 11)), W(ell(50, 54, 34, 32)), W(ell(50, 68, 15, 11), 'd')]
    for x, y in ((38, 32), (50, 28), (62, 32), (30, 48), (70, 48), (24, 62), (76, 62)):
        out.append(O(ell(x, y, 4, 3.4), 'd', 'det'))
        out.append(dot(x, y, 1.2))
    out += [dot(40, 50, 3.2), dot(60, 50, 3.2), K([(45, 62), (55, 62), (50, 68)], 'd'), Ln([(50, 68), (50, 74)], 'd', 'det')]
    return out

@icon('ant')
def _():
    out = []
    for x0, x1 in ((40, 30), (50, 50), (58, 70)):
        out.append(Ln([(x0, 58), (x1 - 4, 72), (x1, 86)], 'm', 'leg'))
    out += [W(ell(26, 54, 18, 13)), W(ell(52, 54, 9, 7)), W(ell(72, 48, 11, 10)), dot(76, 45, 2),
            Ln([(78, 39), (86, 24), (94, 22)], 'd'), Ln([(74, 38), (76, 22), (84, 16)], 'd')]
    return out

@icon('monkey')
def _():
    return [W(ell(18, 50, 11, 12)), W(ell(82, 50, 11, 12)), W(ell(50, 50, 32, 34)), W(ell(50, 60, 22, 22), 'd'),
            W(ell(41, 42, 9, 9), 'd'), W(ell(59, 42, 9, 9), 'd'), dot(41, 43, 3), dot(59, 43, 3), Ln(arc(50, 66, 8, 5, 20, 160), 'd', 'det')]

@icon('anthill')
def _():
    return [W(arc(50, 90, 44, 50, 180, 360, 30)), K(ell(50, 78, 9, 7), 'd'), Ln([(6, 90), (94, 90)], 'm')]

# ---------------- savanna ----------------
@icon('lion')
def _():
    return [W(wavy_circle(50, 52, 40, 12, 5)), W(ell(28, 26, 8, 8), 'd'), W(ell(72, 26, 8, 8), 'd'), W(ell(50, 54, 27, 27)),
            dot(41, 48, 3), dot(59, 48, 3), K([(45, 58), (55, 58), (50, 64)], 'd'), Ln([(50, 64), (50, 70)], 'd', 'det'),
            Ln(arc(45, 70, 5, 4, 0, 160), 'd', 'det'), Ln(arc(55, 70, 5, 4, 20, 180), 'd', 'det')]

@icon('zebra')
def _():
    out = [W([(30, 20), (36, 4), (42, 18)]), W([(58, 18), (64, 4), (70, 20)]), W(ell(50, 50, 21, 38))]
    for q in stripes_in_ellipse(50, 50, 21, 38, [24, 34, 44, 54], 4.5):
        out.append(K(q, 'd', 'det'))
    out += [W(ell(50, 78, 17, 12)), dot(43, 80, 2.4), dot(57, 80, 2.4), dot(38, 40, 3), dot(62, 40, 3)]
    return out

@icon('giraffe')
def _():
    out = [Ln([(40, 22), (38, 6)], 'm'), Ln([(60, 22), (62, 6)], 'm'), dot(38, 6, 4, ''), dot(62, 6, 4, ''),
           W(ell(24, 30, 12, 6, -20)), W(ell(76, 30, 12, 6, 20)), W(ell(50, 50, 20, 34))]
    for x, y in ((44, 34), (57, 40), (46, 52), (58, 56)):
        out.append(O(ell(x, y, 5, 4, 30), 'd', 'det'))
    out += [W(ell(50, 76, 15, 10), 'd'), dot(45, 76, 2), dot(55, 76, 2), dot(40, 42, 3), dot(60, 42, 3)]
    return out

@icon('elephant')
def _():
    trunk = smooth([(50, 62), (50, 80), (56, 92), (64, 94)], 6)
    return [W(ell(20, 46, 20, 28, -10)), W(ell(80, 46, 20, 28, 10)), W(ell(50, 44, 26, 28)), W(band(trunk, 14, 8)),
            W([(40, 64), (36, 76), (42, 66)], 'd'), W([(60, 64), (64, 76), (58, 66)], 'd'), dot(40, 40, 3), dot(60, 40, 3)]

@icon('ostrich')
def _():
    return [Ln([(40, 70), (38, 96), (32, 98)], 'm'), Ln([(52, 70), (56, 96), (62, 98)], 'm'),
            W(band(smooth([(56, 60), (62, 40), (64, 20), (66, 12)], 6), 7, 5)),
            K(smooth([(14, 60), (24, 44), (50, 42), (70, 54), (60, 74), (30, 76), (14, 60)], 6)),
            W(smooth([(10, 58), (4, 48), (16, 52)], 4), 'd'), W(ell(68, 12, 8, 6)), W([(74, 11), (86, 14), (74, 16)], 'd'), dot(69, 10, 1.8)]

@icon('buffalo')
def _():
    hornL = smooth([(48, 26), (30, 22), (14, 30), (10, 46)], 6)
    hornR = [(100 - x, y) for x, y in hornL]
    return [W(band(hornL, 12, 3)), W(band(hornR, 12, 3)), W(ell(18, 40, 10, 5, 20), 'd'), W(ell(82, 40, 10, 5, -20), 'd'),
            W(ell(50, 56, 22, 30)), W(ell(50, 76, 16, 11), 'd'), dot(44, 76, 2.2), dot(56, 76, 2.2), dot(40, 48, 3), dot(60, 48, 3)]

# ---------------- mountains ----------------
@icon('ibex')
def _():
    hornL = smooth([(44, 30), (36, 14), (22, 6), (8, 12), (6, 24)], 6)
    hornR = [(100 - x, y) for x, y in hornL]
    out = [W(band(hornL, 9, 3)), W(band(hornR, 9, 3))]
    for t in (0.2, 0.35, 0.5):
        p = hornL[int(t * len(hornL))]; out.append(Ln([(p[0] - 3, p[1] - 3), (p[0] + 3, p[1] + 3)], 'd', 'det'))
        p = hornR[int(t * len(hornR))]; out.append(Ln([(p[0] + 3, p[1] - 3), (p[0] - 3, p[1] + 3)], 'd', 'det'))
    out += [W(ell(26, 40, 10, 5, 20), 'd'), W(ell(74, 40, 10, 5, -20), 'd'), W(ell(50, 56, 18, 30)),
            W([(44, 84), (50, 98), (56, 84)], 'd'), dot(42, 48, 3), dot(58, 48, 3), dot(46, 78, 1.8), dot(54, 78, 1.8)]
    return out

@icon('marmot')
def _():
    return [W(ell(24, 30, 8, 7)), W(ell(76, 30, 8, 7)), W(ell(50, 56, 32, 32)), W(ell(50, 68, 16, 12), 'd'),
            W(rect(46, 74, 54, 84), 'd'), Ln([(50, 74), (50, 84)], 'd', 'det'), K(ell(50, 64, 5, 3.5), 'd'), dot(40, 48, 3), dot(60, 48, 3)]

@icon('eagle')
def _():
    wingL = [(44, 46), (30, 34), (8, 30), (2, 40), (8, 44), (4, 52), (12, 54), (10, 62), (22, 60), (44, 62)]
    wingR = [(100 - x, y) for x, y in wingL]
    return [W(wingL), W(wingR[::-1]), W([(42, 70), (36, 92), (50, 86), (64, 92), (58, 70)]), W(ell(50, 58, 10, 18)),
            W(ell(50, 34, 9, 9)), K([(47, 38), (53, 38), (50, 46)], 'd'), dot(47, 32, 1.8), dot(53, 32, 1.8)]

@icon('hare')
def _():
    return [W(ell(38, 26, 7, 24, -8)), W(ell(62, 26, 7, 24, 8)), Ln(ell(38, 28, 2.5, 15, -8), 'd', 'det'), Ln(ell(62, 28, 2.5, 15, 8), 'd', 'det'),
            W(ell(50, 64, 26, 24)), dot(40, 58, 3), dot(60, 58, 3), K([(46, 68), (54, 68), (50, 72)], 'd'),
            Ln([(50, 72), (50, 76)], 'd', 'det')]

@icon('arctichare')
def _():
    out = ICONS['hare']()
    out += [K(ell(37, 6, 5, 6, -8), 'd'), K(ell(63, 6, 5, 6, 8), 'd')]
    return out

@icon('fox')
def _():
    head = [(14, 22), (36, 36), (64, 36), (86, 22), (82, 52), (62, 70), (50, 90), (38, 70), (18, 52)]
    return [W(head), Ln([(22, 34), (34, 40)], 'd', 'det'), Ln([(78, 34), (66, 40)], 'd', 'det'),
            Ln([(26, 54), (44, 62), (50, 80), (56, 62), (74, 54)], 'd', 'det'), dot(38, 50, 3), dot(62, 50, 3), K(ell(50, 88, 5, 4), 'd')]

@icon('arcticfox')
def _():
    return [W(ell(28, 26, 9, 10)), W(ell(72, 26, 9, 10)), W(wavy_circle(50, 56, 32, 14, 2.5)), W(ell(50, 70, 13, 10), 'd'),
            dot(40, 50, 3), dot(60, 50, 3), K(ell(50, 66, 4.5, 3.5), 'd')]

@icon('chamois')
def _():
    hornL = smooth([(42, 30), (40, 14), (38, 6), (32, 8)], 5)
    hornR = [(100 - x, y) for x, y in hornL]
    return [K(band(hornL, 5, 3)), K(band(hornR, 5, 3)), W(ell(28, 34, 11, 5, 20), 'd'), W(ell(72, 34, 11, 5, -20), 'd'),
            W(ell(50, 56, 18, 32)), K([(36, 40), (44, 40), (46, 76), (42, 78)], 'd'), K([(64, 40), (56, 40), (54, 76), (58, 78)], 'd'),
            dot(46, 82, 1.8), dot(54, 82, 1.8)]

@icon('pine')
def _():
    return [W(rect(45, 80, 55, 96)), W([(50, 40), (86, 84), (14, 84)]), W([(50, 22), (78, 60), (22, 60)]), W([(50, 4), (70, 38), (30, 38)])]

@icon('cone')
def _():
    out = [Ln([(50, 10), (50, 2)], 'm'), W(ell(50, 54, 22, 40))]
    for y in (28, 42, 56, 70):
        for x in (40, 50, 60):
            if abs(x - 50) == 10 and y in (28, 70):
                continue
            out.append(Ln(arc(x, y - 4, 6, 6, 20, 160, 8), 'd', 'det'))
    return out

@icon('rock')
def _():
    return [W([(8, 86), (14, 56), (34, 34), (60, 30), (84, 46), (94, 86)]), Ln([(48, 40), (54, 56), (48, 66)], 'd', 'det')]

@icon('cabin')
def _():
    return [W([(10, 48), (50, 14), (90, 48)]), W(rect(18, 46, 82, 94)), W(rect(42, 64, 58, 94), 'd'),
            W(rect(24, 58, 36, 70), 'd'), W(rect(64, 58, 76, 70), 'd'), W(rect(66, 18, 76, 34), 'd')]

@icon('burrow')
def _():
    return [W(arc(50, 90, 46, 44, 180, 360, 30)), K(arc(50, 92, 16, 18, 180, 360, 16)), Ln([(2, 90), (98, 90)], 'm')]

# ---------------- city ----------------
@icon('bus')
def _():
    out = [W(rrect(4, 22, 96, 76, 8), 'm', 'body')]
    for i, x in enumerate((10, 30, 50)):
        out.append(W(rect(x, 30, x + 16, 46), 'd', f'win{i}'))
    out += [W(rect(72, 30, 88, 70), 'd', 'door'), Ln([(80, 30), (80, 70)], 'd', 'det'),
            W(ell(26, 78, 10, 10), 'm', 'wheelA'), W(ell(26, 78, 3.5, 3.5), 'd', 'wheelA'),
            W(ell(74, 78, 10, 10), 'm', 'wheelB'), W(ell(74, 78, 3.5, 3.5), 'd', 'wheelB'),
            W(rect(92, 56, 98, 64), 'd', 'light')]
    return out

@icon('bicycle')
def _():
    return [O(ell(24, 66, 18, 18)), O(ell(76, 66, 18, 18)), dot(24, 66, 2.4), dot(76, 66, 2.4),
            Ln([(24, 66), (44, 40), (70, 40), (76, 66)], 'm'), Ln([(24, 66), (50, 66), (44, 40)], 'm'), Ln([(50, 66), (70, 40)], 'm'),
            Ln([(70, 40), (66, 26), (78, 24)], 'm'), Ln([(44, 40), (40, 30)], 'm'), K(rrect(32, 26, 48, 31, 2), 'd')]

@icon('clock')
def _():
    out = [W(ell(50, 50, 42, 42)), O(ell(50, 50, 36, 36), 'd', 'det')]
    for i in range(12):
        a = math.radians(i * 30)
        out.append(Ln([(50 + 30 * math.cos(a), 50 + 30 * math.sin(a)), (50 + 35 * math.cos(a), 50 + 35 * math.sin(a))], 'd', 'det'))
    out += [Ln([(50, 50), (50, 26)], 'm'), Ln([(50, 50), (66, 58)], 'm'), dot(50, 50, 2.6)]
    return out

@icon('bench')
def _():
    return [W(rect(18, 70, 24, 94)), W(rect(76, 70, 82, 94)), W(rrect(8, 26, 92, 36, 2)), W(rrect(8, 42, 92, 52, 2)),
            W(rect(18, 52, 24, 62)), W(rect(76, 52, 82, 62)), W(rrect(4, 60, 96, 70, 2))]

@icon('lamp')
def _():
    return [W(rect(46, 30, 54, 90)), W(rrect(34, 88, 66, 96, 2)), W([(36, 30), (64, 30), (58, 10), (42, 10)]),
            W(rect(44, 4, 56, 10), 'd'), Ln([(44, 14), (56, 14)], 'd', 'det')]

@icon('tree')
def _():
    return [W([(44, 96), (46, 60), (54, 60), (56, 96)]), W(ell(34, 46, 22, 20)), W(ell(66, 46, 22, 20)), W(ell(50, 28, 26, 24))]

@icon('dog')
def _():
    return [Ln([(28, 66), (26, 90)], 'm'), Ln([(40, 66), (40, 90)], 'm'), Ln([(62, 66), (62, 90)], 'm'), Ln([(74, 66), (76, 90)], 'm'),
            Ln([(86, 52), (96, 36)], 'm'), W(rrect(20, 46, 88, 72, 12)), W(ell(22, 38, 16, 14)), K(ell(28, 28, 6, 12, 30), 'd'),
            K(ell(8, 40, 3.5, 3), 'd'), dot(20, 34, 2.4), Ln([(30, 50), (36, 46)], 'd', 'det')]

@icon('building')
def _():
    out = [W(rect(14, 8, 86, 96))]
    for r in range(4):
        for c in range(3):
            out.append(W(rect(22 + c * 22, 16 + r * 18, 34 + c * 22, 28 + r * 18), 'd'))
    out.append(W(rect(42, 80, 58, 96), 'd'))
    return out

# ---------------- desert ----------------
@icon('camel')
def _():
    out = []
    for i, x in enumerate((26, 36, 64, 74)):
        out.append(W(band([(x, 60), (x + (2 if i % 2 else -2), 80), (x, 96)], 7), 'm', f'leg{i}'))
    out += [W(band(smooth([(12, 50), (6, 60), (8, 70)], 4), 4), 'd', 'tail'),
            W(ell(48, 52, 36, 14), 'm', 'body'), W(ell(46, 40, 18, 16), 'm', 'hump'),
            W(band(smooth([(76, 50), (86, 40), (88, 26)], 6), 12, 9), 'm', 'neck'), W(ell(90, 22, 10, 7), 'm', 'head'),
            W(ell(84, 14, 3, 4), 'd', 'ear'), dot(91, 19, 1.8)]
    return out

@icon('fennec')
def _():
    return [W([(40, 46), (6, 4), (8, 30), (24, 56)]), W([(60, 46), (94, 4), (92, 30), (76, 56)]),
            Ln([(34, 42), (14, 16)], 'd', 'det'), Ln([(66, 42), (86, 16)], 'd', 'det'),
            W([(22, 52), (50, 44), (78, 52), (66, 74), (50, 94), (34, 74)]), dot(40, 62, 3), dot(60, 62, 3), K(ell(50, 90, 4.5, 3.5), 'd')]

@icon('jerboa')
def _():
    tail = smooth([(30, 66), (14, 60), (6, 44), (8, 30)], 6)
    return [W(band(tail, 3, 2)), K(ell(8, 26, 4, 6), 'd'), W(band([(46, 68), (40, 86), (58, 94)], 7, 4)),
            W(ell(44, 60, 17, 15)), W(ell(64, 46, 12, 11)), W(ell(60, 26, 7, 14, -10)), dot(68, 44, 2.2),
            Ln([(60, 58), (66, 66)], 'd')]

@icon('scorpion')
def _():
    out = []
    for s in (-1, 1):
        for i in range(4):
            y = 52 + i * 7
            out.append(Ln([(50 + s * 10, y), (50 + s * 22, y + 2), (50 + s * 28, y + 10)], 'm', 'leg'))
        out.append(W(band([(50 + s * 8, 44), (50 + s * 24, 34), (50 + s * 28, 24)], 5), 'd'))
        out.append(W(ell(50 + s * 30, 18, 7, 9, s * 20), 'm'))
    tail = [(50, 76), (52, 84), (58, 90), (66, 88), (70, 80), (68, 70)]
    for (x, y) in tail:
        out.append(W(ell(x, y, 5, 5), 'd'))
    out += [K([(66, 66), (74, 60), (70, 70)], 'd'), W(ell(50, 60, 11, 18)), W(ell(50, 42, 9, 7))]
    return out

@icon('lizard')
def _():
    spine = smooth([(50, 6), (52, 30), (46, 52), (54, 72), (48, 86), (60, 96)], 6)
    out = []
    for (x0, y0, x1, y1) in ((50, 26, 30, 18), (50, 26, 70, 22), (49, 54, 30, 62), (49, 54, 68, 64)):
        out.append(W(band([(x0, y0), (x1, y1)], 4.5), 'd'))
        out.append(W(ell(x1, y1, 4, 4), 'd'))
    out += [W(band(spine, 16, 2)), W(ell(50, 12, 8, 10)), dot(46, 10, 1.6), dot(54, 10, 1.6)]
    return out

@icon('dune')
def _():
    return [W([(2, 92)] + arc(40, 92, 38, 46, 180, 360, 20)[1:] + [(98, 92)]), Ln(arc(70, 80, 26, 22, 200, 300), 'd', 'det')]

@icon('oasis')
def _():
    return [W(ell(50, 74, 44, 16)), Ln(arc(40, 72, 14, 4, 200, 340), 'd', 'det'), Ln(arc(64, 78, 10, 3, 200, 340), 'd', 'det'),
            W(ell(14, 62, 8, 6)), W(ell(84, 62, 10, 7))]

@icon('denhole')
def _():
    return ICONS['burrow']()

# ---------------- polar ----------------
@icon('polarbear')
def _():
    return [W(ell(26, 26, 10, 10)), W(ell(74, 26, 10, 10)), W(ell(50, 54, 32, 30)), W(ell(50, 68, 16, 12), 'd'),
            K(ell(50, 63, 6, 4), 'd'), Ln([(50, 67), (50, 72)], 'd', 'det'), dot(39, 48, 3), dot(61, 48, 3)]

@icon('walrus')
def _():
    return [W([(38, 66), (34, 98), (42, 70)]), W([(62, 66), (66, 98), (58, 70)]), W(ell(50, 42, 32, 28)),
            W(ell(39, 60, 14, 12)), W(ell(61, 60, 14, 12)), dot(34, 58, 1.2), dot(40, 62, 1.2), dot(60, 62, 1.2), dot(66, 58, 1.2),
            dot(38, 34, 3), dot(62, 34, 3), K(ell(50, 50, 4, 3), 'd')]

@icon('seal')
def _():
    out = [W(ell(50, 52, 32, 30)), W(ell(50, 66, 14, 10), 'd'), dot(38, 46, 4.5), dot(62, 46, 4.5), K(ell(50, 60, 4, 3), 'd')]
    for s in (-1, 1):
        for dy in (-3, 2, 7):
            out.append(Ln([(50 + s * 10, 66 + dy / 2), (50 + s * 26, 64 + dy)], 'd', 'det'))
    out += [O(ell(30, 30, 4, 3), 'd', 'det'), O(ell(70, 30, 4, 3), 'd', 'det')]
    return out

@icon('owl')
def _():
    out = [W(ell(50, 58, 32, 38)), W(ell(37, 42, 12, 12)), W(ell(63, 42, 12, 12)), dot(37, 42, 4.5), dot(63, 42, 4.5),
           K([(46, 52), (54, 52), (50, 60)], 'd'), Ln(arc(50, 62, 30, 30, 120, 170), 'd', 'det'), Ln(arc(50, 62, 30, 30, 10, 60), 'd', 'det')]
    for x, y in ((44, 72), (56, 72), (50, 82), (40, 84), (60, 84)):
        out.append(Ln([(x - 3, y - 2), (x, y + 1), (x + 3, y - 2)], 'd', 'det'))
    out += [W(ell(42, 96, 6, 3), 'd'), W(ell(58, 96, 6, 3), 'd')]
    return out

@icon('iceberg')
def _():
    return [W([(4, 60), (22, 30), (34, 40), (48, 14), (66, 36), (80, 28), (96, 60)]), Ln([(0, 60), (100, 60)], 'm'),
            Ln([(10, 70), (30, 70)], 'd', 'det'), Ln([(50, 74), (80, 74)], 'd', 'det'), Ln([(48, 14), (44, 34)], 'd', 'det')]

# ---------------- night sky ----------------
@icon('moon')
def _():
    outer = arc(50, 50, 40, 40, 70, 290, 40)
    inner = arc(64, 44, 32, 32, 250, 110, 40)
    return [W(outer + inner)]

@icon('star')
def _():
    return [W(star(50, 54, 44, 19))]

@icon('planet')
def _():
    ring_back = arc(50, 52, 46, 12, 180, 360, 30)
    ring_front = arc(50, 52, 46, 12, 0, 180, 30)
    return [Ln(ring_back, 'm'), W(ell(50, 52, 26, 26)), W(band(ring_front, 5), 'm'), Ln(arc(50, 42, 22, 5, 10, 170), 'd', 'det')]

@icon('rocket')
def _():
    return [W([(34, 64), (18, 88), (34, 82)]), W([(66, 64), (82, 88), (66, 82)]),
            W(smooth([(34, 84), (32, 50), (38, 26), (50, 4), (62, 26), (68, 50), (66, 84)], 6) + [(34, 84)]),
            W(ell(50, 40, 8, 8), 'd'), W([(44, 84), (56, 84), (54, 92), (46, 92)], 'd')]

@icon('telescope')
def _():
    tube = [(14, 48), (74, 18), (80, 30), (20, 60)]
    return [Ln([(50, 44), (30, 94)], 'm', 'legL'), Ln([(50, 44), (70, 94)], 'm', 'legR'), Ln([(50, 44), (52, 94)], 'm', 'legM'),
            W(tube, 'm', 'tube'), W([(74, 16), (86, 10), (92, 24), (80, 32)], 'm', 'lens'), W([(10, 50), (14, 48), (20, 60), (16, 62)], 'd', 'eyepiece'),
            W(ell(50, 40, 5, 5), 'd', 'mount')]

@icon('rover')
def _():
    out = [W(rect(18, 40, 82, 62)), Ln([(66, 40), (70, 18)], 'm'), W(rect(62, 10, 80, 20), 'd'), W(rect(24, 30, 50, 40), 'd')]
    for x in (24, 50, 76):
        out += [W(ell(x, 72, 10, 10)), dot(x, 72, 2.4)]
    return out

@icon('sun')
def _():
    out = []
    for i in range(10):
        a = math.radians(i * 36)
        out.append(Ln([(50 + 30 * math.cos(a), 50 + 30 * math.sin(a)), (50 + 44 * math.cos(a), 50 + 44 * math.sin(a))], 'm'))
    out.append(W(ell(50, 50, 24, 24)))
    return out

@icon('cloud')
def _():
    pts = smooth([(12, 76), (8, 62), (20, 52), (30, 54), (34, 38), (52, 30), (66, 40), (72, 50), (86, 50), (94, 64), (88, 76), (12, 76)], 6)
    return [W(pts)]

@icon('fence')
def _():
    out = [W(rect(4, 40, 96, 48)), W(rect(4, 66, 96, 74))]
    for x in (10, 36, 62, 88):
        out.append(W([(x - 5, 92), (x - 5, 26), (x, 18), (x + 5, 26), (x + 5, 92)]))
    return out

@icon('house')
def _():
    return [W([(10, 46), (50, 12), (90, 46)]), W(rect(18, 44, 82, 94)), W(rect(42, 64, 58, 94), 'd'), W(rect(24, 54, 36, 66), 'd'), W(rect(64, 54, 76, 66), 'd')]

@icon('flame')
def _():
    return [W(smooth([(50, 94), (24, 74), (30, 46), (46, 30), (50, 6), (62, 34), (76, 56), (74, 80), (50, 94)], 6)),
            O(smooth([(50, 86), (40, 74), (44, 58), (52, 46), (58, 62), (60, 76), (50, 86)], 5), 'd')]

@icon('glim')
def _():
    out = []
    for i in range(7):
        a = math.radians(-160 + i * 26)
        out.append(Ln([(50 + 40 * math.cos(a), 72 + 30 * math.sin(a)), (50 + 48 * math.cos(a), 72 + 36 * math.sin(a))], 'm', 'glow'))
    for s in (-1, 1):
        for j, y in enumerate((52, 60, 68)):
            out.append(Ln([(50 + s * 8, y), (50 + s * 18, y + 4), (50 + s * 22, y + 12)], 'd', 'leg'))
    out += [W(ell(34, 40, 16, 10, -35), 'd'), W(ell(66, 40, 16, 10, 35), 'd'),
            W(ell(50, 60, 12, 18)), K(ell(50, 74, 10, 9), 'm', 'lamp'),
            Ln([(46, 26), (38, 10)], 'd'), Ln([(54, 26), (62, 10)], 'd'), dot(38, 9, 2.2), dot(62, 9, 2.2),
            W(ell(50, 32, 12, 11)), dot(45, 31, 2.2), dot(55, 31, 2.2), Ln(arc(50, 34, 5, 3.5, 20, 160, 8), 'd')]
    return out

# ---------------- full-body figures (dot-to-dot, shadow match) ----------------
def legs(xs, y0, y1, w):
    return [W(band([(x, y0), (x, y1)], w), 'm', f'leg{i}') for i, x in enumerate(xs)]

@icon('giraffe_full')
def _():
    out = legs((30, 38, 62, 70), 56, 96, 6)
    out += [W(band(smooth([(66, 50), (74, 30), (80, 12)], 5), 12, 9), 'm', 'neck'), W(ell(50, 52, 24, 12), 'm', 'body'),
            W(ell(84, 10, 9, 6, 20), 'm', 'head'), W(band([(78, 6), (76, 0)], 2.5), 'd', 'oss'), W(band([(82, 4), (82, -2)], 2.5), 'd', 'oss2'),
            W(band([(26, 50), (16, 66)], 3), 'd', 'tail')]
    for x, y in ((44, 50), (56, 52), (70, 36)):
        out.append(O(ell(x, y, 4, 3), 'd', 'det'))
    return out

@icon('elephant_full')
def _():
    out = legs((26, 38, 60, 72), 60, 94, 11)
    out += [W(band(smooth([(12, 44), (6, 56), (8, 66)], 4), 3), 'd', 'tail'), W(ell(46, 52, 34, 22), 'm', 'body'),
            W(ell(78, 44, 15, 16), 'm', 'head'), W(band(smooth([(88, 52), (94, 70), (90, 88), (84, 92)], 6), 10, 7), 'm', 'trunk'),
            W(ell(70, 46, 10, 15, 10), 'm', 'ear'), W([(84, 58), (96, 66), (86, 62)], 'd', 'tusk'), dot(84, 40, 2.4)]
    return out

@icon('polarbear_full')
def _():
    out = legs((24, 36, 62, 74), 58, 92, 11)
    out += [W(ell(48, 50, 34, 18), 'm', 'body'), W(band([(76, 46), (90, 50)], 18), 'm', 'neck'), W(ell(90, 48, 10, 9), 'm', 'head'),
            W(ell(86, 38, 3.5, 3.5), 'd', 'ear'), K(ell(99, 49, 2.5, 2), 'd'), dot(92, 45, 1.8), W(ell(14, 46, 4, 4), 'd', 'tail')]
    return out

@icon('walrus_full')
def _():
    body = smooth([(4, 72), (12, 58), (30, 44), (56, 36), (78, 40), (90, 54), (92, 70), (80, 80), (40, 82), (12, 80), (4, 72)], 6)
    return [W([(4, 72), (0, 60), (12, 70)], 'd', 'tailfin'), W(body, 'm', 'body'), W(ell(70, 78, 12, 6, -10), 'd', 'flipper'),
            W(ell(28, 82, 12, 5, 15), 'd', 'backflipper'),
            W([(84, 62), (82, 90), (88, 64)], 'm', 'tusk'), W(ell(88, 58, 7, 6), 'd', 'muzzle'), dot(82, 46, 2.2)]

@icon('ibex_full')
def _():
    out = legs((30, 38, 62, 70), 56, 94, 5)
    horn = smooth([(76, 26), (70, 10), (56, 4), (46, 10)], 6)
    out += [W(ell(50, 50, 26, 13), 'm', 'body'), W(band([(68, 44), (78, 30)], 12), 'm', 'neck'), W(ell(82, 28, 10, 7, 20), 'm', 'head'),
            W(band(horn, 6, 2), 'm', 'horn'), W([(86, 32), (88, 42), (82, 34)], 'd', 'beard'), W([(24, 44), (18, 40), (22, 50)], 'd', 'tail'),
            dot(84, 25, 1.8)]
    return out

@icon('sloth_full')
def _():
    out = [Ln([(0, 10), (100, 10)], 'm', 'branch')]
    for i, (x0, x1) in enumerate(((22, 30), (36, 40), (64, 60), (78, 70))):
        out.append(W(band([(x0, 12), (x1, 40)], 7), 'm', f'arm{i}'))
    out += [W(ell(50, 46, 28, 14), 'm', 'body'), W(ell(80, 54, 12, 11), 'm', 'head'), K(ell(77, 54, 4, 3, 20), 'd'), K(ell(84, 54, 4, 3, -20), 'd')]
    return out

@icon('hen_full')
def _():
    return ICONS['hen']()

@icon('ostrich_full')
def _():
    return [W(band([(40, 66), (38, 96)], 4), 'm', 'leg0'), W(band([(52, 66), (56, 96)], 4), 'm', 'leg1'),
            W(band(smooth([(56, 56), (62, 36), (64, 16), (66, 8)], 6), 7, 5), 'm', 'neck'),
            W(smooth([(14, 56), (24, 40), (50, 38), (70, 50), (60, 70), (30, 72), (14, 56)], 6), 'm', 'body'),
            W(ell(68, 8, 8, 6), 'm', 'head'), W([(74, 7), (86, 10), (74, 12)], 'd', 'beak'), W([(32, 96), (40, 94), (40, 98)], 'd'),
            W([(56, 96), (64, 94), (64, 98)], 'd'), dot(69, 6, 1.8)]

@icon('eagle_full')
def _():
    return ICONS['eagle']()

@icon('cabin_sym')
def _():
    return [W([(10, 48), (50, 14), (90, 48)]), W(rect(18, 46, 82, 94)), W(rect(42, 64, 58, 94), 'd'),
            W(rect(24, 58, 36, 70), 'd'), W(rect(64, 58, 76, 70), 'd'), O(ell(50, 34, 6, 6), 'd', 'det')]

@icon('clocktower')
def _():
    out = [W([(28, 26), (50, 2), (72, 26)]), W(rect(30, 26, 70, 96)), W(ell(50, 42, 13, 13)), Ln([(50, 42), (50, 33)], 'd'),
           Ln([(50, 42), (57, 46)], 'd'), W(rect(38, 62, 46, 76), 'd'), W(rect(54, 62, 62, 76), 'd'), W(arc(50, 96, 8, 12, 180, 360, 12), 'd')]
    return out

def get(name):
    return ICONS[name]()
