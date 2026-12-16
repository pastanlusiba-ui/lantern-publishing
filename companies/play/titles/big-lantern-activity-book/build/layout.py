"""Build the KDP paperback interior PDF (8.5 x 11 in, no bleed, 120 pp, black ink) from data/puzzles.json.
Answer key drawn from the same data. Writes out/<name>.pdf and data/layout-manifest.json. Offline.
Run: python3 layout.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import icons, render, spec, puzzles as Z

IN = 72.0
PAGE_W, PAGE_H = 8.5 * IN, 11 * IN
M_IN, M_OUT, M_TOP, M_BOT = 0.625 * IN, 0.5 * IN, 0.5 * IN, 0.5 * IN   # KDP: gutter >= 0.375 in (24-150 pp), outside >= 0.25 in
OUT_PDF = os.path.join(HERE, 'out', 'Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf')
F = os.path.join(HERE, 'fonts')
for name, f in (('AL', 'Alegreya-VF.ttf'), ('ASR', 'AlegreyaSans-Regular.ttf'), ('ASM', 'AlegreyaSans-Medium.ttf'),
                ('ASB', 'AlegreyaSans-Bold.ttf'), ('SC', 'AlegreyaSC-Medium.ttf')):
    pdfmetrics.registerFont(TTFont(name, os.path.join(F, f)))

MANIFEST = []
ANS_LABELS = []   # answer-key labels (text boxes, pt) for the after-layout clearance check

def frame(pno):
    """Live area for physical page pno (1-based; odd = right-hand page, gutter on the left)."""
    left = M_IN if pno % 2 == 1 else M_OUT
    right = PAGE_W - (M_OUT if pno % 2 == 1 else M_IN)
    return left, M_BOT, right, PAGE_H - M_TOP

def text(c, x, y, s, font='ASR', size=12, align='l'):
    c.setFont(font, size); c.setFillGray(0)
    if align == 'c': c.drawCentredString(x, y, s)
    elif align == 'r': c.drawRightString(x, y, s)
    else: c.drawString(x, y, s)

def wrap(s, font, size, width):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def put(c, name, x, ytop, size, flip=False, fill=None, wt=1.0):
    prims = render.place(icons.get(name), x, ytop, size, flip)
    if fill == 'k':
        prims = [dict(p, fill='k') if p['k'] == 'P' else dict(p, wt='x') for p in prims]
    render.draw_pdf(c, prims, wt)

def put_center(c, name, cx, cy, size, **kw):
    put(c, name, cx - size / 2, cy + size / 2, size, **kw)

def rect(c, x0, y0, x1, y1, lw=1.0, dash=None, r=0):
    c.setLineWidth(max(lw, render.MIN_LW)); c.setStrokeGray(0)
    if dash: c.setDash(*dash)
    if r: c.roundRect(x0, y0, x1 - x0, y1 - y0, r, stroke=1, fill=0)
    else: c.rect(x0, y0, x1 - x0, y1 - y0, stroke=1, fill=0)
    if dash: c.setDash()

def line(c, x0, y0, x1, y1, lw=1.0, dash=None):
    c.setLineWidth(max(lw, render.MIN_LW)); c.setStrokeGray(0)
    if dash: c.setDash(*dash)
    c.line(x0, y0, x1, y1)
    if dash: c.setDash()

def flames(c, x_right, y, level, size=16):
    for i in range(3):
        x = x_right - (3 - i) * (size + 3)
        put(c, 'flame', x, y + size, size, fill='k' if i < level else None)

# ======================= puzzle renderers (draw into rect; ans=True draws the solution) =======================
def r_maze(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; m = d['data']; n = m['size']
    lw = (2.6 if n <= 8 else 2.0 if n <= 14 else 1.6) if not ans else 0.8
    ic = 0 if ans else min(56, max(36, (y1 - y0) * 0.09))
    if ans:
        # answer key: leave room for the solution's entry and exit stubs (0.6 cell + round cap) inside the box,
        # so the line stays clear of the "Page N Maze" label above (G5 condition)
        cell = min((x1 - x0) / n, (y1 - y0 - 4) / (n + 1.55))
    else:
        cell = min((x1 - x0) / n, (y1 - y0 - 2 * ic - 8) / n)
    gx = (x0 + x1) / 2 - cell * n / 2; gy = (y0 + y1) / 2 + cell * n / 2   # top-left (y up)
    op = {frozenset((tuple(a), tuple(b))) for a, b in m['passages']}
    c.setLineCap(2)
    for r in range(n):
        for col in range(n):
            X = gx + col * cell; Y = gy - r * cell
            if col < n - 1 and frozenset(((r, col), (r, col + 1))) not in op:
                line(c, X + cell, Y, X + cell, Y - cell, lw)
            if r < n - 1 and frozenset(((r, col), (r + 1, col))) not in op:
                line(c, X, Y - cell, X + cell, Y - cell, lw)
    # border with entrance (top of start cell) and exit (bottom of end cell)
    line(c, gx + cell, gy, gx + n * cell, gy, lw); line(c, gx, gy, gx, gy - n * cell, lw)
    line(c, gx + n * cell, gy, gx + n * cell, gy - n * cell, lw); line(c, gx, gy - n * cell, gx + (n - 1) * cell, gy - n * cell, lw)
    c.setLineCap(1)
    if not ans:
        put_center(c, d['prm']['who'], gx + cell / 2, gy + ic / 2 + 4, ic)
        put_center(c, d['prm']['where'], gx + (n - 0.5) * cell, gy - n * cell - ic / 2 - 4, ic)
        text(c, gx + cell + 6, gy + 6, 'START', 'ASB', 10)
        text(c, gx + (n - 1) * cell - 6, gy - n * cell - 14, 'FINISH', 'ASB', 10, 'r')
    else:
        path = Z.solve_maze_bfs(n, Z.maze_graph(m), tuple(m['start']), tuple(m['end']))
        pts = [(gx + (p[1] + 0.5) * cell, gy - (p[0] + 0.5) * cell) for p in path]
        pts = [(pts[0][0], gy + cell * 0.6)] + pts + [(pts[-1][0], gy - n * cell - cell * 0.6)]
        c.setLineWidth(max(1.4, cell * 0.35)); p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.drawPath(p, stroke=1, fill=0)
    if man is not None:
        man.update(gx=gx, gy=gy, cell=cell, n=n, lw=lw)

def r_words(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; g = d['data']['grid']; n = len(g); words = d['data']['words']
    bank_h = 0 if ans else (3 if len(words) > 6 else 2) * 24 + 16
    cell = min((x1 - x0) / n, (y1 - y0 - bank_h) / n)
    gx = (x0 + x1) / 2 - cell * n / 2; gy = y1 - ((y1 - y0 - bank_h) - cell * n) / 2
    fs = max(7.0, cell * 0.58)
    rect(c, gx - 4, gy - n * cell - 4, gx + n * cell + 4, gy + 4, 1.2 if not ans else 0.8, r=6)
    for r in range(n):
        for col in range(n):
            text(c, gx + (col + 0.5) * cell, gy - (r + 0.5) * cell - fs * 0.35, g[r][col], 'ASM', fs, 'c')
    if ans:
        c.setLineWidth(0.8)
        for w in words:
            cells = d['data']['placed'][w]['cells']
            (ra, ca), (rb, cb) = cells[0], cells[-1]
            ax, ay = gx + (ca + 0.5) * cell, gy - (ra + 0.5) * cell
            bx, by = gx + (cb + 0.5) * cell, gy - (rb + 0.5) * cell
            ang = math.atan2(by - ay, bx - ax); L = math.hypot(bx - ax, by - ay)
            c.saveState(); c.translate(ax, ay); c.rotate(math.degrees(ang))
            c.roundRect(-cell * 0.42, -cell * 0.38, L + cell * 0.84, cell * 0.76, cell * 0.38, stroke=1, fill=0)
            c.restoreState()
        return
    cols = 3 if len(words) > 6 else 3
    by = gy - n * cell - 30; colw = (x1 - x0) / cols
    for i, w in enumerate(words):
        cx = x0 + (i % cols) * colw + 20; cy = by - (i // cols) * 24
        rect(c, cx, cy - 2, cx + 11, cy + 9, 1.0)
        text(c, cx + 18, cy, w, 'ASM', 14)

def r_sudoku(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; s = d['data']; n = s['n']; ic = d['prm']['icons']; br, bc = Z.box_shape(n)
    leg = 0 if ans else 110
    cell = min((x1 - x0) / n, (y1 - y0 - leg) / n)
    gx = (x0 + x1) / 2 - cell * n / 2; gy = y1 - ((y1 - y0 - leg) - n * cell) / 2
    for i in range(n + 1):
        thick_r = i % br == 0; thick_c = i % bc == 0
        line(c, gx, gy - i * cell, gx + n * cell, gy - i * cell, (2.4 if thick_r else 1.0) * (0.6 if ans else 1))
        line(c, gx + i * cell, gy, gx + i * cell, gy - n * cell, (2.4 if thick_c else 1.0) * (0.6 if ans else 1))
    grid = s['solution'] if ans else s['puzzle']
    for r in range(n):
        for col in range(n):
            v = grid[r][col]
            if v:
                put_center(c, ic[v - 1], gx + (col + 0.5) * cell, gy - (r + 0.5) * cell, cell * 0.74, wt=1.0 if not ans else 0.8)
    if not ans:
        text(c, x0, gy - n * cell - 26, 'Use each picture once in every row, column and box:', 'ASR', 12)
        sz = min(46, (x1 - x0) / n - 10)
        for i, name in enumerate(ic):
            put_center(c, name, x0 + sz / 2 + i * (sz + 14) + 4, gy - n * cell - 40 - sz / 2, sz)

def r_pattern(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; seq = d['data']['shown'] + [None]
    per = 5 if len(d['data']['unit']) != 2 and len(seq) > 8 else 4
    rows = math.ceil(len(seq) / per)
    box = min((x1 - x0) / per - 10, (y1 - y0) / rows - 14, 110)
    tot_w = per * box + (per - 1) * 10
    sx = (x0 + x1) / 2 - tot_w / 2; sy = (y0 + y1) / 2 + (rows * (box + 14)) / 2
    for i, it in enumerate(seq):
        r, col = divmod(i, per)
        bx = sx + col * (box + 10); by = sy - r * (box + 14)
        if it is None:
            rect(c, bx, by - box, bx + box, by, 1.4 if not ans else 0.9, dash=(4, 3), r=8)
            if ans:
                put_center(c, d['data']['answer'], bx + box / 2, by - box / 2, box * 0.78)
            else:
                text(c, bx + box / 2, by - box / 2 - 9, '?', 'ASB', 26, 'c')
        else:
            rect(c, bx, by - box, bx + box, by, 1.0 if not ans else 0.75, r=8)
            put_center(c, it, bx + box / 2, by - box / 2, box * 0.78, wt=1.0 if not ans else 0.8)

def r_count(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; dd = d['data']
    foot = 0 if ans else 50
    k = min((x1 - x0) / dd['W'], (y1 - y0 - foot) / dd['H'])
    ox = (x0 + x1) / 2 - dd['W'] * k / 2; oy = y1
    for it in dd['items']:
        put_center(c, it['icon'], ox + it['x'] * k, oy - it['y'] * k, it['s'] * k, flip=it['flip'], wt=1.0 if not ans else 0.8)
        if ans and it['icon'] == dd['target']:
            c.setLineWidth(1.2); c.circle(ox + it['x'] * k, oy - it['y'] * k, it['s'] * k * 0.62, stroke=1, fill=0)
    if ans:
        text(c, x1 - 4, y0 + 4, str(dd['n']), 'ASB', 16, 'r')
    else:
        text(c, x0 + 4, y0 + 14, 'Write how many here:', 'ASM', 14)
        rect(c, x0 + 150, y0 + 2, x0 + 210, y0 + 38, 1.4, r=6)

def shadow_prims(fig, drop):
    return [p for p in icons.get(fig) if p['tag'] not in drop]

def r_shadow(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; dd = d['data']; k = len(dd['options'])
    big = min(230, (y1 - y0) * 0.45) if not ans else (y1 - y0) * 0.42
    if not ans:
        put_center(c, dd['fig'], (x0 + x1) / 2, y1 - big / 2, big)
    gap = 12
    sz = 0.88 * min(((x1 - x0) - gap * (k - 1)) / k, (y1 - y0) - big - 40 if not ans else (y1 - y0) * 0.9)  # some outlines reach past their box
    tot = k * sz + (k - 1) * gap; sx = (x0 + x1) / 2 - tot / 2
    cy = (y0 + (y1 - big)) / 2 if not ans else (y0 + y1) / 2
    for i, drop in enumerate(dd['options']):
        cx = sx + i * (sz + gap) + sz / 2
        prims = render.place(shadow_prims(dd['fig'], drop), cx - sz / 2, cy + sz / 2, sz)
        prims = [dict(p, fill='k') if p['k'] == 'P' else dict(p, wt='x') for p in prims]
        render.draw_pdf(c, prims)
        if not ans:
            text(c, cx, cy - sz / 2 - 18, 'ABCDEFGH'[i], 'ASB', 14, 'c')
        elif i == dd['answer']:
            c.setLineWidth(1.4); c.circle(cx, cy, sz * 0.62, stroke=1, fill=0)

def r_spot(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; dd = d['data']
    gap = 18 if not ans else 0
    panels = 2 if not ans else 1
    k = min((x1 - x0) / Z.PW, (y1 - y0 - gap) / (Z.PH * panels))
    px = (x0 + x1) / 2 - Z.PW * k / 2
    tops = [y1 - ((y1 - y0) - (Z.PH * panels * k + gap)) / 2]
    if panels == 2: tops.append(tops[0] - Z.PH * k - gap)
    sets = [dd['a'], dd['b']] if not ans else [dd['b']]
    rects = []
    for top, objs in zip(tops, sets):
        c.saveState(); p = c.beginPath(); p.rect(px, top - Z.PH * k, Z.PW * k, Z.PH * k); c.clipPath(p, stroke=0, fill=0)
        prims = Z.ground_prims() + Z.scene_prims(objs)
        prims = [dict(q, pts=[(px + x * k, top - (Z.PH - y) * k) for x, y in q['pts']]) for q in prims]
        render.draw_pdf(c, prims, 1.0 if not ans else 0.8)
        c.restoreState()
        rect(c, px, top - Z.PH * k, px + Z.PW * k, top, 1.4 if not ans else 0.9, r=4)
        rects.append([px, top - Z.PH * k, px + Z.PW * k, top])
    if ans:
        res = Z.verify_spot(dd)
        s = 72.0 / 100.0
        for (cx0, cy0, cx1, cy1, _) in res['regions']:
            cx = px + (cx0 + cx1) / 2 * s * k; cy = tops[0] - (cy0 + cy1) / 2 * s * k
            hw = (cx1 - cx0) / 2 * s * k + 3; hh = (cy1 - cy0) / 2 * s * k + 3
            c.setLineWidth(1.3); c.ellipse(cx - hw, cy - hh, cx + hw, cy + hh, stroke=1, fill=0)
    if man is not None:
        man.update(panels=rects, k=k)

def r_dots(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; dd = d['data']; q = dd['pts']
    k = min((x1 - x0 - 30) / max(dd['W'], 1), (y1 - y0 - 30) / max(dd['H'], 1), 1.0 if not ans else 9)
    ox = (x0 + x1) / 2 - dd['W'] * k / 2; oy = (y0 + y1) / 2 + dd['H'] * k / 2
    T = lambda x, y: (ox + x * k, oy - y * k)
    # details (eyes etc.) in figure space
    s, (offx, offy) = dd['scale'], dd['offset']
    det = [p for p in icons.get(dd['fig']) if p['tag'] == 'det' or (p['fill'] == 'k' and p['wt'] == 'd')]
    det = [dict(p, pts=[T((x - offx) * s, (y - offy) * s) for x, y in p['pts']]) for p in det]
    render.draw_pdf(c, det, 1.0 if not ans else 0.8)
    if ans:
        # joins 1..n only: the last number shares dot 1, so no extra closing segment is drawn (G5 condition)
        c.setLineWidth(1.0); p = c.beginPath(); p.moveTo(*T(*q[0]))
        for pt in q[1:]: p.lineTo(*T(*pt))
        c.drawPath(p, stroke=1, fill=0)
        return
    # no pre-drawn closing line (G5 condition): the last number sits beside dot 1, which it shares
    for x, y in q[:-1]:
        X, Y = T(x, y); c.circle(X, Y, 2.3, stroke=0, fill=1)
    fs = Z.DOT_FS * k
    for i, bx in enumerate(dd['labels']):
        lx, ly = T((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2)
        text(c, lx, ly - fs * 0.34, str(i + 1), 'ASM', fs, 'c')
    if man is not None:
        man.update(k=k, ox=ox, oy=oy)

def r_finish(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; fig = d['prm']['fig']; mode = d['prm']['mode']
    sz = min(x1 - x0, y1 - y0) * (0.92 if not ans else 0.95)
    fx = (x0 + x1) / 2 - sz / 2; fy = (y0 + y1) / 2 + sz / 2
    prims = render.place(icons.get(fig), fx, fy, sz)
    if ans:
        render.draw_pdf(c, prims, 0.8); return
    if mode == 'grid':
        for i in range(11):
            line(c, fx + i * sz / 10, fy, fx + i * sz / 10, fy - sz, 0.75)
            line(c, fx, fy - i * sz / 10, fx + sz, fy - i * sz / 10, 0.75)
    c.saveState(); p = c.beginPath(); p.rect(fx - 5, fy - sz - 5, sz / 2 + 5, sz + 10); c.clipPath(p, stroke=0, fill=0)
    render.draw_pdf(c, prims, 1.4); c.restoreState()
    if mode in ('trace', 'dots'):
        c.saveState(); p = c.beginPath(); p.rect(fx + sz / 2, fy - sz - 5, sz / 2 + 5, sz + 10); c.clipPath(p, stroke=0, fill=0)
        c.setDash(*((5, 4) if mode == 'trace' else (0.1, 7)))
        render.draw_pdf(c, prims, 1.4 if mode == 'trace' else 1.8)
        c.setDash(); c.restoreState()
    line(c, fx + sz / 2, fy + 8, fx + sz / 2, fy - sz - 8, 1.0, dash=(6, 4))

def r_calm(c, d, R, ans=False, man=None):
    x0, y0, x1, y1 = R; objs = Z.CALM_SCENES[d['prm']['scene']]
    k = min((x1 - x0) / 520, (y1 - y0) / 640)
    ox = (x0 + x1) / 2 - 260 * k; oy = y1 - ((y1 - y0) - 640 * k) / 2
    line(c, x0 + 8, oy - 612 * k, x1 - 8, oy - 612 * k, 1.4)
    for o in objs:
        put(c, o['icon'], ox + (o['cx'] - o['s'] / 2) * k, oy - (o['base'] - o['s']) * k, o['s'] * k, flip=o.get('flip', False), wt=1.6)

R = dict(maze=r_maze, words=r_words, sudoku=r_sudoku, pattern=r_pattern, count=r_count, shadow=r_shadow, spot=r_spot,
         dots=r_dots, finish=r_finish, calm=r_calm)

# ======================= pages =======================
def footer(c, pno, glim=True):
    l, b, r, t = frame(pno)
    if pno % 2 == 1:
        text(c, r, b + 2, str(pno), 'ASM', 12, 'r')
        if glim: put(c, 'glim', r - 62, b + 38, 36)
    else:
        text(c, l, b + 2, str(pno), 'ASM', 12)
        if glim: put(c, 'glim', l + 26, b + 38, 36)

def activity_page(c, pno, d, first):
    l, b, r, t = frame(pno)
    text(c, l, t - 12, f"Stop {d['stop']}  {d['stop_name']}", 'SC', 13)
    text(c, r - 64, t - 12, f"Level {d['level']}", 'ASR', 11, 'r')
    flames(c, r, t - 16, d['level'])
    text(c, l, t - 32, spec.TYPE_NAMES[d['type']], 'ASR', 12)
    fs = 22 if d['level'] == 1 else 20
    lines = wrap(d['instr'], 'ASB', fs, r - l)
    y = t - 32 - fs - 4
    for ln_ in lines:
        text(c, l, y, ln_, 'ASB', fs); y -= fs + 4
    st = spec.STOPS[d['stop'] - 1]
    if first:
        text(c, l, y - 2, st['opener'], 'AL', 13); y -= 20
    line(c, l, y + 4, r, y + 4, 0.75)
    bottom = b + 48
    if first:
        # Glim with the stop's hint in a bubble, in the footer zone
        bx0 = (l + 70) if pno % 2 == 0 else l; bx1 = r - 80 if pno % 2 == 1 else r
        rect(c, bx0, b + 22, bx1, b + 62, 1.0, r=12)
        text(c, (bx0 + bx1) / 2, b + 37, 'Glim says: ' + st['hint'], 'AL', 13, 'c')
        bottom = b + 76
    area = (l, bottom, r, y - 8)
    man = dict(page=pno, type=d['type'], stop=d['stop'], pos=d['pos'], area=area)
    R[d['type']](c, d, area, False, man)
    footer(c, pno, glim=not first)
    if first:
        put(c, 'glim', (r - 66) if pno % 2 == 1 else (l + 10), b + 64, 54)
    MANIFEST.append(man)

def answer_page(c, pno, stop_i, items):
    l, b, r, t = frame(pno)
    text(c, l, t - 14, f"Answers  Stop {stop_i}  {spec.STOPS[stop_i - 1]['name']}", 'SC', 15)
    line(c, l, t - 22, r, t - 22, 0.75)
    cols, rows = 3, 4
    cw = (r - l) / cols; ch = (t - 30 - (b + 24)) / rows
    for i, (page_no, d) in enumerate(items):
        rr, cc = divmod(i, cols)
        x0 = l + cc * cw; ytop = t - 30 - rr * ch
        lab = f"Page {page_no}  {spec.TYPE_NAMES[d['type']]}"
        text(c, x0 + 4, ytop - 12, lab, 'ASM', 9)
        ANS_LABELS.append(dict(page=pno, type=d['type'], box=[x0 + 4, ytop - 12 + pdfmetrics.getDescent('ASM', 9),
                                                              x0 + 4 + pdfmetrics.stringWidth(lab, 'ASM', 9), ytop - 12 + pdfmetrics.getAscent('ASM', 9)]))
        # drawing box starts 6 pt below the label's descender (was 4 pt; G5 condition: labels clear of the drawings)
        cell = (x0 + 6, ytop - ch + 8, x0 + cw - 6, ytop - 20)
        if d['type'] in ('finish',):
            text(c, x0 + 4, ytop - 26, 'Example. Your drawing can look different.', 'ASR', 7.5)
            cell = (x0 + 6, ytop - ch + 8, x0 + cw - 6, ytop - 32)
        if d['type'] == 'words':   # the word grid's frame is drawn 4 pt outside its grid: keep it inside the box
            cell = (cell[0] + 5, cell[1] + 5, cell[2] - 5, cell[3] - 5)
        R[d['type']](c, d, cell, True)
        if d['type'] == 'pattern':
            text(c, x0 + 4, ytop - ch + 10, 'Answer: ' + d['data']['answer'], 'ASR', 8)
        if d['type'] == 'shadow':
            text(c, x0 + 4, ytop - ch + 10, 'Answer: ' + 'ABCDEFGH'[d['data']['answer']], 'ASR', 8)
    footer(c, pno, glim=False)

def para(c, l, y, r, s, font='AL', size=14, lead=1.35):
    for ln_ in wrap(s, font, size, r - l):
        text(c, l, y, ln_, font, size); y -= size * lead
    return y - size * 0.4

HOW_TO = [
    "Meet Glim, a small firefly who helps you find your way.",
    "Visit ten different places. Find hidden things, follow paths, join dots and solve puzzles.",
    "Look for the little flames on each page.",
    "Use a pencil for puzzles and crayons for pictures.",
    "Tick each word in the list when you find it in a word search.",
    "Look for repeating shapes in the pattern puzzles.",
    "Follow the dashed lines, dots or grid when you finish a picture.",
    "Start anywhere, or follow Glim from the first page.",
    "The puzzle answers are at the back.",
    "The calm drawing pages have blank backs.",
    "Take your time. Ask someone to help when you need it.",
]
COPYRIGHT = [
    "The Big Lantern Activity Book: 100 Puzzles Around the World",
    "Text, puzzles and pictures created with AI tools (ChatGPT and Claude) and computer programs, and reviewed by a person.",
    "Copyright © 2026 Acacia Lantern Publishing. All rights reserved.",
    "Published by Acacia Lantern Play. Ages 4 to 8.",
    "For pencils and crayons. No cutting, glue or small parts are needed.",
    "Grown-ups: the calm drawing pages are printed on one side so crayons do not show through.",
]
CERT = ["Puzzle Explorer", "This certificate is for", "first name (you can leave this blank)", "who travelled around the world with Glim."]
HOW_MADE = [
    "This book was made with AI tools and computer programs.",
    "AI tools helped plan the activities, write the instructions and draw the pictures.",
    "Computer programs made every puzzle and checked that each one has one right answer.",
    "The same programs drew the answers at the back, so the answers match the puzzles.",
    "A person reviewed the book before it was printed.",
    "Some pages ask you to draw. Your drawing may look different from the example.",
    "The calm drawing pages have no right or wrong answer. Use your crayons and make each picture your own.",
]

def build():
    pages = json.load(open(os.path.join(HERE, 'data', 'puzzles.json')))
    c = canvas.Canvas(OUT_PDF, pagesize=(PAGE_W, PAGE_H), initialFontName='ASR', initialFontSize=12)
    c.setTitle(spec.TITLE); c.setAuthor('Acacia Lantern Play'); c.setSubject(spec.SUBTITLE)
    c.setCreator('Acacia Lantern Play build/layout.py')
    # ---- plan page numbers ----
    # A calm page must share a leaf with a blank page: calm on a right-hand (odd) page, blank on its back (even).
    plan, pno = [], 5
    stop_start = {}
    for si in range(1, 11):
        items = [d for d in pages if d['stop'] == si]
        stop_start[si] = pno
        seq = []
        for d in items:
            if d['type'] == 'calm':
                if (pno + len(seq)) % 2 == 0:      # would land on a left-hand page: move it one place earlier
                    prev = seq.pop(); seq += [d, None, prev]
                else:
                    seq += [d, None]
            else:
                seq.append(d)
        for d in seq:
            plan.append((pno, d)); pno += 1
    for p_, d in plan:
        if d is not None and d['type'] == 'calm':
            assert p_ % 2 == 1 and any(q == p_ + 1 and e is None for q, e in plan), 'calm page leaf rule'
    ans_start = pno
    # ---- p1 title ----
    l, b, r, t = frame(1); cx = (l + r) / 2
    text(c, cx, t - 120, 'The Big Lantern', 'ASB', 46, 'c'); text(c, cx, t - 172, 'Activity Book', 'ASB', 46, 'c')
    text(c, cx, t - 214, spec.SUBTITLE, 'AL', 20, 'c'); text(c, cx, t - 244, spec.AGES, 'ASM', 18, 'c')
    put_center(c, 'glim', cx, (b + t) / 2 - 60, 230, wt=1.8)
    text(c, cx, b + 40, 'ACACIA LANTERN PLAY', 'SC', 16, 'c')
    c.showPage()
    # ---- p2 copyright ----
    l, b, r, t = frame(2); y = b + 230
    for s in COPYRIGHT:
        y = para(c, l, y, r, s, 'AL', 11, 1.3)
    footer(c, 2, glim=False); c.showPage()
    # ---- p3 how to use ----
    l, b, r, t = frame(3)
    text(c, l, t - 30, 'How to use this book', 'ASB', 28); y = t - 70
    for s in HOW_TO:
        y = para(c, l, y, r, s, 'AL', 15)
        if s.startswith('Look for the little flames'):
            for lv, s2 in ((1, 'One flame: Level 1. Start with simple puzzles.'), (2, 'Two flames: Level 2. Look a little closer.'),
                           (3, 'Three flames: Level 3. Try a bigger challenge.')):
                flames(c, l + 60, y - 6, lv, 14); text(c, l + 72, y, s2, 'AL', 14); y -= 24
            y -= 6
    footer(c, 3); c.showPage()
    # ---- p4 contents ----
    l, b, r, t = frame(4)
    text(c, l, t - 30, 'Contents', 'ASB', 28); y = t - 76
    for i, st in enumerate(spec.STOPS):
        text(c, l, y, f"Stop {i + 1}  {st['name']}", 'AL', 16); text(c, r, y, str(stop_start[i + 1]), 'ASM', 16, 'r'); y -= 30
    for s, p in (('Answers', ans_start), ('Puzzle Explorer certificate', ans_start + 10), ('How we made this book', ans_start + 11)):
        text(c, l, y, s, 'AL', 16); text(c, r, y, str(p), 'ASM', 16, 'r'); y -= 30
    footer(c, 4); c.showPage()
    # ---- activities ----
    for p, d in plan:
        if d is None:
            l, b, r, t = frame(p)
            text(c, (l + r) / 2, (b + t) / 2, 'This page is blank so crayons do not show through.', 'AL', 11, 'c')
            footer(c, p, glim=False); MANIFEST.append(dict(page=p, type='blank'))
        else:
            activity_page(c, p, d, d['pos'] == 1)
            d['_page'] = p
        c.showPage()
    # ---- answers ----
    pno = ans_start
    for si in range(1, 11):
        items = [(d['_page'], d) for d in pages if d['stop'] == si and d['type'] != 'calm']
        answer_page(c, pno, si, items); MANIFEST.append(dict(page=pno, type='answers')); c.showPage(); pno += 1
    # ---- certificate ----
    l, b, r, t = frame(pno); cx = (l + r) / 2
    rect(c, l + 10, b + 60, r - 10, t - 10, 2.2, r=18); rect(c, l + 20, b + 70, r - 20, t - 20, 0.9, r=14)
    text(c, cx, t - 110, CERT[0], 'ASB', 44, 'c')
    text(c, cx, t - 150, CERT[1], 'AL', 18, 'c')
    line(c, cx - 170, t - 210, cx + 170, t - 210, 1.0); text(c, cx, t - 228, CERT[2], 'AL', 11, 'c')
    text(c, cx, t - 280, CERT[3], 'AL', 18, 'c')
    put_center(c, 'glim', cx, (b + t) / 2 - 90, 200, wt=1.8)
    flames(c, cx + 34, b + 110, 3, 22)
    footer(c, pno, glim=False); MANIFEST.append(dict(page=pno, type='certificate')); c.showPage(); pno += 1
    # ---- how we made ----
    l, b, r, t = frame(pno)
    text(c, l, t - 30, 'How we made this book', 'ASB', 28); y = t - 72
    for s in HOW_MADE:
        y = para(c, l, y, r, s, 'AL', 15)
    footer(c, pno); MANIFEST.append(dict(page=pno, type='how-made')); c.showPage()
    c.save()
    json.dump(dict(pages=pno, manifest=MANIFEST, answer_labels=ANS_LABELS), open(os.path.join(HERE, 'data', 'layout-manifest.json'), 'w'), indent=0)
    print('pages', pno, '->', OUT_PDF)

if __name__ == '__main__':
    build()
