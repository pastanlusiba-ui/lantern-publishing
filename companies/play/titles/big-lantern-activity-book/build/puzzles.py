"""Puzzle generators and independent solvers/verifiers. Offline, seeded, deterministic.
Every generator returns plain data (saved to data/puzzles.json); every verify_* re-derives the answer from
that data by a separate method and raises AssertionError on any failure.
"""
import math, random, itertools
import numpy as np
import icons, render, blocklist

# ======================= MAZE =======================
def gen_maze(size, rng):
    n = size
    walls_open = {}  # frozenset({a,b}) for open passages
    seen = {(0, 0)}; stack = [(0, 0)]
    while stack:
        r, c = stack[-1]
        nbrs = [(r + dr, c + dc) for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= r + dr < n and 0 <= c + dc < n and (r + dr, c + dc) not in seen]
        if not nbrs:
            stack.pop(); continue
        nxt = rng.choice(nbrs)
        walls_open[frozenset({(r, c), nxt})] = True
        seen.add(nxt); stack.append(nxt)
    passages = sorted([sorted(list(k)) for k in walls_open])
    return dict(size=n, passages=[[list(a), list(b)] for a, b in passages], start=[0, 0], end=[n - 1, n - 1])

def maze_graph(m):
    adj = {}
    for a, b in m['passages']:
        a, b = tuple(a), tuple(b)
        adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    return adj

def solve_maze_bfs(n, adj, start, end):
    from collections import deque
    prev = {start: None}; q = deque([start])
    while q:
        u = q.popleft()
        for v in adj.get(u, ()):
            if v not in prev:
                prev[v] = u; q.append(v)
    if end not in prev:
        return None
    path = [end]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1]

def count_paths(adj, start, end, cap=2):
    """Count simple paths start->end by DFS (stops at cap). Independent of the tree argument."""
    count = 0
    stack = [(start, frozenset([start]))]
    import sys
    while stack and count < cap:
        u, vis = stack.pop()
        if u == end:
            count += 1; continue
        for v in adj.get(u, ()):
            if v not in vis:
                stack.append((v, vis | {v}))
    return count

def verify_maze(m):
    n = m['size']; adj = maze_graph(m)
    cells = n * n
    edges = len(m['passages'])
    path = solve_maze_bfs(n, adj, tuple(m['start']), tuple(m['end']))
    assert path is not None, 'no path'
    reach = set()
    stack = [tuple(m['start'])]
    while stack:
        u = stack.pop()
        if u in reach: continue
        reach.add(u); stack.extend(adj.get(u, ()))
    assert len(reach) == cells, 'unreachable cells'
    assert edges == cells - 1, f'not a tree: {edges} passages for {cells} cells (would allow loops)'
    if True:   # count every simple path by DFS (cheap here because the maze graph is a tree)
        assert count_paths(adj, tuple(m['start']), tuple(m['end'])) == 1, 'more than one path'
    return dict(paths=1, path_len=len(path), path=[list(p) for p in path])

# ======================= WORD SEARCH =======================
LETTERS = 'AABCDEEEFGHIIJKLMNOOPRSTTUUVWY'   # no Q, X, Z in filler; vowels weighted
def find_all(grid, word):
    n = len(grid); hits = []
    for r in range(n):
        for c in range(n):
            for dr, dc in blocklist.DIRS8:
                cells = [(r + dr * i, c + dc * i) for i in range(len(word))]
                if all(0 <= a < n and 0 <= b < n for a, b in cells) and ''.join(grid[a][b] for a, b in cells) == word:
                    hits.append(cells)
    if len(word) > 1 and word == word[::-1]:
        hits = hits[::2]
    return hits

def gen_words(size, words, diag, rng, tries=4000):
    dirs = [(0, 1), (1, 0)] + ([(1, 1), (1, -1)] if diag else [])
    for attempt in range(200):
        grid = [[None] * size for _ in range(size)]
        placed = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            done = False
            # favour a spread of directions at Level 3
            for _ in range(tries):
                dr, dc = rng.choice(dirs)
                r = rng.randrange(size); c = rng.randrange(size)
                cells = [(r + dr * i, c + dc * i) for i in range(len(w))]
                if not all(0 <= a < size and 0 <= b < size for a, b in cells):
                    continue
                if all(grid[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                    for i, (a, b) in enumerate(cells):
                        grid[a][b] = w[i]
                    placed[w] = dict(cells=[list(x) for x in cells], dir=[dr, dc]); done = True
                    break
            if not done:
                ok = False; break
        if not ok:
            continue
        if diag and len({tuple(p['dir']) for p in placed.values()}) < 3:
            continue
        for refill in range(50):
            g = [[ch if ch else rng.choice(LETTERS) for ch in row] for row in grid]
            try:
                res = verify_words(dict(grid=[''.join(r) for r in g], words=words, placed=placed, diag=diag))
                return dict(grid=[''.join(r) for r in g], words=words, placed=placed, diag=diag), res
            except AssertionError:
                continue
    raise RuntimeError('could not build word search')

def verify_words(d):
    grid = d['grid']; n = len(grid)
    allowed_dirs = {(0, 1), (1, 0)} | ({(1, 1), (1, -1)} if d['diag'] else set())
    for w in d['words']:
        hits = find_all(grid, w)
        assert len(hits) == 1, f'{w} found {len(hits)} times'
        cells = hits[0]
        dr, dc = cells[1][0] - cells[0][0], cells[1][1] - cells[0][1]
        assert (dr, dc) in allowed_dirs, f'{w} runs in a direction the instruction does not allow'
        assert [list(x) for x in cells] == d['placed'][w]['cells'], f'{w} not where the key says'
    word_cells = [set(map(tuple, d['placed'][w]['cells'])) for w in d['words']]
    bad, inside = [], []
    for b in blocklist.load():
        for cells in find_all(grid, b):
            cs = set(cells)
            if any(cs <= wc for wc in word_cells):
                inside.append(b)
            else:
                bad.append(b)
    assert not bad, f'blocklist hits in filler: {bad}'
    return dict(each_once=True, blocklist_inside_words=sorted(set(inside)))

# ======================= SUDOKU =======================
def box_shape(n):
    return (2, 2) if n == 4 else (2, 3)

def candidates(g, r, c, n):
    br, bc = box_shape(n)
    used = set(g[r]) | {g[i][c] for i in range(n)}
    r0, c0 = r - r % br, c - c % bc
    used |= {g[i][j] for i in range(r0, r0 + br) for j in range(c0, c0 + bc)}
    return [v for v in range(1, n + 1) if v not in used]

def count_solutions(g, n, cap=2):
    g = [row[:] for row in g]
    cnt = [0]
    def rec():
        if cnt[0] >= cap: return
        best = None
        for r in range(n):
            for c in range(n):
                if g[r][c] == 0:
                    cs = candidates(g, r, c, n)
                    if best is None or len(cs) < len(best[2]):
                        best = (r, c, cs)
        if best is None:
            cnt[0] += 1; return
        r, c, cs = best
        for v in cs:
            g[r][c] = v; rec(); g[r][c] = 0
    rec()
    return cnt[0]

def gen_sudoku(n, givens, rng):
    g = [[0] * n for _ in range(n)]
    def fill(i=0):
        if i == n * n: return True
        r, c = divmod(i, n)
        cs = candidates(g, r, c, n); rng.shuffle(cs)
        for v in cs:
            g[r][c] = v
            if fill(i + 1): return True
        g[r][c] = 0
        return False
    fill()
    sol = [row[:] for row in g]
    cells = [(r, c) for r in range(n) for c in range(n)]
    for _ in range(100):
        puz = [row[:] for row in sol]
        rng.shuffle(cells)
        for (r, c) in cells:
            if sum(v > 0 for row in puz for v in row) <= givens:
                break
            keep = puz[r][c]; puz[r][c] = 0
            if count_solutions(puz, n) != 1:
                puz[r][c] = keep
        if sum(v > 0 for row in puz for v in row) == givens:
            return dict(n=n, puzzle=puz, solution=sol)
    return dict(n=n, puzzle=puz, solution=sol)

def verify_sudoku(d):
    n = d['n']; br, bc = box_shape(n)
    s = d['solution']
    for i in range(n):
        assert sorted(s[i]) == list(range(1, n + 1))
        assert sorted(s[r][i] for r in range(n)) == list(range(1, n + 1))
    for r0 in range(0, n, br):
        for c0 in range(0, n, bc):
            assert sorted(s[r][c] for r in range(r0, r0 + br) for c in range(c0, c0 + bc)) == list(range(1, n + 1))
    for r in range(n):
        for c in range(n):
            if d['puzzle'][r][c]:
                assert d['puzzle'][r][c] == s[r][c]
    k = count_solutions(d['puzzle'], n, cap=3)
    assert k == 1, f'{k} solutions'
    return dict(solutions=1, givens=sum(v > 0 for row in d['puzzle'] for v in row))

# ======================= PATTERN =======================
def gen_pattern(unit, L):
    seq = [unit[i % len(unit)] for i in range(L)]
    return dict(unit=unit, shown=seq, answer=unit[L % len(unit)])

def verify_pattern(d):
    seq = d['shown']; L = len(seq)
    # smallest period consistent with what is shown
    p = next(p for p in range(1, L + 1) if all(seq[i] == seq[i - p] for i in range(p, L)))
    assert p == len(d['unit']), f'shown items suggest a period of {p}, not {len(d["unit"])}'
    assert L >= 2 * p, 'fewer than two full repeats shown'
    ans = seq[L - p]
    assert ans == d['answer']
    # every period q < L/2 consistent with the sequence must give the same answer
    for q in range(1, L // 2 + 1):
        if all(seq[i] == seq[i - q] for i in range(q, L)):
            assert seq[L - q] == ans, f'period {q} gives another answer'
    return dict(answer=ans, period=p)

# ======================= FIND AND COUNT =======================
def gen_count(target, n, distract, rng, W=520, H=560):
    for attempt in range(500):
        items = []; tries = 0
        kinds = [target] * n + [rng.choice(distract) for _ in range(max(4, n // 2 + 3))]
        rng.shuffle(kinds)
        size = 78 if n <= 5 else 66 if n <= 10 else 56 if n <= 15 else 50
        ok = True
        for k in kinds:
            for _ in range(3000):
                s = size * rng.uniform(0.85, 1.1)
                x = rng.uniform(s / 2, W - s / 2); y = rng.uniform(s / 2, H - s / 2)
                if all(math.hypot(x - it['x'], y - it['y']) > (s + it['s']) / 2 + 8 for it in items):
                    items.append(dict(icon=k, x=x, y=y, s=s, flip=rng.random() < 0.5)); break
            else:
                ok = False; break
        if ok:
            return dict(target=target, n=n, items=items, W=W, H=H)
    raise RuntimeError('count placement failed')

def verify_count(d):
    k = sum(1 for it in d['items'] if it['icon'] == d['target'])
    assert k == d['n'], f'{k} placed vs {d["n"]} stated'
    for a, b in itertools.combinations(d['items'], 2):
        assert math.hypot(a['x'] - b['x'], a['y'] - b['y']) > (a['s'] + b['s']) / 2, 'overlap'
    return dict(count=k)

# ======================= SHADOW MATCH =======================
def mask_of(prims):
    m, _, _ = render.unit_mask(prims, 160)
    return m

def gen_shadow(fig, k, rng):
    base = icons.get(fig)
    m0 = mask_of(base)
    parts = sorted({p['tag'] for p in base if p['tag'] not in ('', 'det')})
    cands = []
    for r in (1, 2):
        for combo in itertools.combinations(parts, r):
            prims = [p for p in base if p['tag'] not in combo]
            m = mask_of(prims)
            diff = int((m ^ m0).sum())
            if diff >= 0.04 * m0.sum():
                cands.append((combo, m, diff))
    rng.shuffle(cands)
    chosen = []
    for combo, m, diff in cands:
        if all(int((m ^ cm).sum()) >= 0.03 * m0.sum() for _, cm, _ in chosen):
            chosen.append((combo, m, diff))
        if len(chosen) == k - 1:
            break
    assert len(chosen) == k - 1, f'only {len(chosen)} distinct wrong shadows for {fig}'
    options = [[]] + [list(c) for c, _, _ in chosen]
    order = list(range(k)); rng.shuffle(order)
    opts = [options[i] for i in order]
    return dict(fig=fig, options=opts, answer=opts.index([]))

def verify_shadow(d):
    base = icons.get(d['fig']); m0 = mask_of(base)
    masks = [mask_of([p for p in base if p['tag'] not in o]) for o in d['options']]
    exact = [i for i, m in enumerate(masks) if int((m ^ m0).sum()) == 0]
    assert exact == [d['answer']], f'exact matches {exact}'
    for i, j in itertools.combinations(range(len(masks)), 2):
        assert int((masks[i] ^ masks[j]).sum()) >= 0.03 * m0.sum(), f'choices {i} and {j} look the same'
    return dict(answer=d['answer'] + 1, choices=len(masks))

# ======================= SPOT THE DIFFERENCE =======================
PW, PH = 520.0, 272.0   # panel size in points
GROUND = 236.0
def O_(icon, cx, base, s, flip=False):
    return dict(icon=icon, cx=cx, base=base, s=s, flip=flip)

SCENES = {
 'garden': dict(ground=True, objs=[O_('sun', 50, 80, 64), O_('cloud', 210, 70, 70), O_('cloud', 380, 62, 56), O_('bee', 300, 120, 40),
     O_('butterfly', 450, 130, 48), O_('fence', 80, GROUND, 96), O_('flower', 170, GROUND, 84), O_('snail', 250, GROUND, 52),
     O_('pot', 330, GROUND, 64), O_('flower', 400, GROUND, 74), O_('wateringcan', 470, GROUND, 62)],
     extras=[O_('apple', 130, 150, 34), O_('leaf', 380, 140, 34), O_('egg', 40, 200, 30)]),
 'farm': dict(ground=True, objs=[O_('sun', 470, 70, 60), O_('cloud', 300, 60, 66), O_('barn', 80, GROUND, 130), O_('hen', 200, GROUND, 64),
     O_('chick', 260, GROUND, 40), O_('sheep', 340, GROUND, 74), O_('fence', 450, GROUND, 90), O_('tree', 180, 150, 70)],
     extras=[O_('egg', 300, 150, 30), O_('duck', 420, 130, 40), O_('pot', 40, 70, 34)]),
 'seaside': dict(ground=True, objs=[O_('sun', 60, 70, 56), O_('gull', 200, 90, 52), O_('boat', 330, 140, 76), O_('cloud', 460, 60, 60),
     O_('rock', 60, GROUND, 70), O_('crab', 150, GROUND, 60), O_('starfish', 240, GROUND, 48), O_('shell', 310, GROUND, 44),
     O_('pool', 410, GROUND, 90), O_('fish', 470, 170, 44)],
     extras=[O_('octopus', 110, 150, 40), O_('shell', 470, GROUND, 36), O_('gull', 420, 100, 40)]),
 'rainforest': dict(ground=True, objs=[O_('sloth_full', 120, 110, 100), O_('toucan', 300, 140, 78), O_('butterfly', 430, 70, 46),
     O_('leaf', 40, GROUND, 60), O_('frog', 140, GROUND, 56), O_('flower', 230, GROUND, 70), O_('ant', 320, GROUND, 40),
     O_('leaf', 400, GROUND, 56), O_('frog', 480, GROUND, 44)],
     extras=[O_('monkey', 460, 160, 46), O_('butterfly', 230, 90, 36), O_('flower', 40, 130, 44)]),
 'savanna': dict(ground=True, objs=[O_('sun', 470, 70, 58), O_('tree', 90, GROUND, 120), O_('giraffe_full', 220, GROUND, 130),
     O_('elephant_full', 360, GROUND, 110), O_('ostrich_full', 470, GROUND, 90), O_('rock', 30, GROUND, 40), O_('cloud', 300, 60, 60)],
     extras=[O_('cloud', 120, 60, 46), O_('rock', 300, GROUND, 30), O_('lion', 160, 150, 40)]),
 'mountains': dict(ground=True, objs=[O_('sun', 40, 60, 48), O_('cloud', 160, 60, 60), O_('eagle', 300, 90, 70), O_('cloud', 450, 56, 54),
     O_('pine', 40, GROUND, 90), O_('pine', 110, GROUND, 70), O_('cabin', 200, GROUND, 96), O_('ibex_full', 300, GROUND, 80),
     O_('rock', 380, GROUND, 56), O_('pine', 450, GROUND, 96), O_('marmot', 500, GROUND, 36)],
     extras=[O_('hare', 380, 150, 36), O_('cone', 250, 150, 28), O_('fox', 120, 140, 36), O_('pine', 340, 170, 40)]),
 'city': dict(ground=True, objs=[O_('building', 50, GROUND, 140), O_('building', 160, GROUND, 120), O_('clock', 160, 80, 40),
     O_('tree', 260, GROUND, 96), O_('lamp', 330, GROUND, 96), O_('bench', 400, GROUND, 60), O_('bus', 460, 150, 96),
     O_('bicycle', 300, 150, 50), O_('dog', 480, GROUND, 50), O_('cloud', 400, 50, 56)],
     extras=[O_('cloud', 260, 50, 46), O_('sun', 490, 40, 36), O_('tree', 210, 160, 40), O_('lamp', 30, 120, 30)]),
 'desert': dict(ground=True, objs=[O_('sun', 470, 70, 64), O_('cloud', 300, 50, 50), O_('dune', 80, GROUND, 130), O_('camel', 230, GROUND, 110),
     O_('rock', 330, GROUND, 52), O_('lizard', 390, GROUND, 50), O_('scorpion', 460, GROUND, 50), O_('jerboa', 140, 150, 50),
     O_('oasis', 380, 160, 70)],
     extras=[O_('ant', 40, 120, 30), O_('rock', 30, GROUND, 30), O_('lizard', 160, 70, 30), O_('fennec', 300, 120, 36)]),
 'polar': dict(ground=True, objs=[O_('moon', 60, 70, 48), O_('owl', 180, 100, 64), O_('cloud', 300, 60, 56), O_('iceberg', 440, 120, 100),
     O_('polarbear_full', 80, GROUND, 110), O_('walrus_full', 220, GROUND, 96), O_('seal', 320, GROUND, 52), O_('fish', 400, GROUND, 44),
     O_('arcticfox', 480, GROUND, 52)],
     extras=[O_('fish', 330, 150, 30), O_('star', 120, 40, 26), O_('arctichare', 40, 150, 40), O_('owl', 400, 60, 30)]),
 'night': dict(ground=True, objs=[O_('moon', 60, 80, 64), O_('star', 160, 50, 30), O_('star', 230, 90, 26), O_('planet', 330, 70, 70),
     O_('rocket', 450, 110, 80), O_('tree', 60, GROUND, 100), O_('house', 160, GROUND, 96), O_('telescope', 270, GROUND, 90),
     O_('fence', 380, GROUND, 70), O_('rover', 470, GROUND, 56)],
     extras=[O_('star', 400, 40, 24), O_('cloud', 250, 140, 40), O_('star', 120, 140, 22), O_('rock', 330, GROUND, 30)]),
}
SWAPS = {'flower': 'leaf', 'leaf': 'flower', 'snail': 'egg', 'pot': 'apple', 'sun': 'moon', 'hen': 'duck', 'chick': 'egg',
         'sheep': 'tree', 'crab': 'octopus', 'starfish': 'shell', 'shell': 'starfish', 'fish': 'shell', 'frog': 'leaf', 'ant': 'leaf',
         'toucan': 'monkey', 'rock': 'cone', 'pine': 'tree', 'marmot': 'hare', 'lamp': 'tree', 'bench': 'dog', 'dog': 'bench', 'bicycle': 'bus',
         'lizard': 'ant', 'scorpion': 'lizard', 'jerboa': 'fennec', 'seal': 'fish', 'arcticfox': 'seal', 'owl': 'arcticfox',
         'star': 'moon', 'planet': 'moon', 'rover': 'rock', 'cloud': 'sun', 'bee': 'butterfly', 'butterfly': 'bee', 'gull': 'fish'}
ASYM = {'snail', 'hen', 'chick', 'duck', 'gull', 'fish', 'dolphin', 'toucan', 'ant', 'camel', 'jerboa', 'bus', 'dog', 'telescope',
        'giraffe_full', 'elephant_full', 'ostrich_full', 'ibex_full', 'walrus_full', 'polarbear_full', 'sloth_full', 'wateringcan', 'rover', 'boat', 'moon'}

def scene_prims(objs, x0=0.0, ytop=PH):
    out = []
    for o in objs:
        out += render.place(icons.get(o['icon']), x0 + o['cx'] - o['s'] / 2, ytop - (o['base'] - o['s']), o['s'], flip=o.get('flip', False))
    return out

def ground_prims(x0=0.0, ytop=PH):
    return [dict(k='L', pts=[(x0 + 6, ytop - GROUND), (x0 + PW - 6, ytop - GROUND)], fill='n', wt='m', tag='')]

def gen_spot(scene, n, rng):
    sc = SCENES[scene]
    for attempt in range(400):
        a = [dict(o) for o in sc['objs']]
        b = [dict(o) for o in sc['objs']]
        ops = []
        idxs = list(range(len(a))); rng.shuffle(idxs)
        extras = list(range(len(sc['extras']))); rng.shuffle(extras)
        kinds = ['remove', 'swap', 'flip', 'add'] * 4
        rng.shuffle(kinds)
        for kind in kinds:
            if len(ops) == n: break
            if kind == 'add':
                if not extras: continue
                e = dict(sc['extras'][extras.pop()])
                b.append(e); ops.append(dict(op='add', obj=e)); continue
            if not idxs: continue
            i = idxs[-1]
            o = b[i]
            if kind == 'remove':
                b[i] = None; ops.append(dict(op='remove', obj=a[i])); idxs.pop()
            elif kind == 'swap' and o['icon'] in SWAPS:
                b[i] = dict(o, icon=SWAPS[o['icon']]); ops.append(dict(op='swap', obj=a[i], to=SWAPS[o['icon']])); idxs.pop()
            elif kind == 'flip' and o['icon'] in ASYM:
                b[i] = dict(o, flip=not o.get('flip', False)); ops.append(dict(op='flip', obj=a[i])); idxs.pop()
        if len(ops) != n:
            continue
        b = [o for o in b if o]
        d = dict(scene=scene, n=n, a=a, b=b, ops=ops)
        try:
            res = verify_spot(d)
            return d, res
        except AssertionError:
            continue
    raise RuntimeError(f'spot scene {scene} failed')

def diff_regions(ma, mb, grow=5, min_px=40):
    x = (ma ^ mb).astype(np.uint8)
    xd = render.dilate(x, grow)
    lab, k = render.label(xd)
    sizes = np.bincount(lab.ravel())[1:] if k else []
    regs = []
    for i in range(k):
        if sizes[i] >= min_px:
            rr, cc = np.nonzero(lab == i + 1)
            regs.append((int(cc.min()), int(rr.min()), int(cc.max()), int(rr.max()), int(sizes[i])))
    return regs

def verify_spot(d, dpi=100):
    box = (0, 0, PW, PH)
    ma = render.raster(ground_prims() + scene_prims(d['a']), box, dpi)
    mb = render.raster(ground_prims() + scene_prims(d['b']), box, dpi)
    regs = diff_regions(ma, mb)
    assert len(regs) == d['n'], f'{len(regs)} changed areas found, {d["n"]} stated'
    k = dpi / 72.0
    for r in regs:
        assert (r[2] - r[0]) >= 10 * k and (r[3] - r[1]) >= 10 * k, 'a difference is smaller than 10 pt'
    # two changes must not sit on top of or right next to each other (a child would see one change):
    # the boxes of any two changed areas must be at least 8 pt apart
    g = 8 * k
    for i in range(len(regs)):
        for j in range(i + 1, len(regs)):
            a, b = regs[i], regs[j]
            assert a[2] + g < b[0] or b[2] + g < a[0] or a[3] + g < b[1] or b[3] + g < a[1], 'two differences overlap'
    return dict(differences=len(regs), regions=regs)

# ======================= DOT-TO-DOT =======================
SHARED_GAP = 8.0   # pt kept between "1" and the last number where they share dot 1 and sit side by side
DOT_FS = 11.5   # printed size of the dot numbers in pt (HQ Chief Book Designer G5 condition: 11-12 pt); layout uses k = 1

def gen_dots(fig, n_numbers, box=470.0, min_gap=17.0):
    """n_numbers numbers on n_numbers - 1 distinct dots: the last number shares dot 1, so joining 1..n closes
    the picture and no closing line is pre-drawn (G5 condition)."""
    n = n_numbers - 1
    prims = icons.get(fig)
    mask, k, pad = render.unit_mask(prims, 420)
    cont = render.trace_outline(mask)
    # unit coords
    pts = [((c / k) - 100 * pad, (r / k) - 100 * pad) for c, r in cont]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    s = box / max(max(xs) - min(xs), max(ys) - min(ys))
    P = [((x - min(xs)) * s, (y - min(ys)) * s) for x, y in pts]
    lo, hi = 0.1, 200.0
    for _ in range(40):
        mid = (lo + hi) / 2
        q = render.simplify(P, mid)
        if len(q) > n: lo = mid
        else: hi = mid
    q = render.simplify(P, hi)
    pos = {p: i for i, p in enumerate(P)}
    idx = sorted({pos[p] for p in q if p in pos})
    def dist(i, j):
        return math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1])
    for _ in range(2000):
        bad = next(((u, v) for u, v in itertools.combinations(idx, 2) if dist(u, v) < min_gap), None)
        if bad:
            idx.remove(bad[1]); continue
        if len(idx) >= n:
            break
        # add the outline point farthest from every dot so far
        best, bd = None, -1
        for j in range(0, len(P), 2):
            d0 = min(dist(j, i) for i in idx)
            if d0 > bd:
                best, bd = j, d0
        if bd < min_gap:
            break
        idx = sorted(idx + [best])
    while len(idx) > n:   # too many corners: drop the dot whose removal changes the shape least
        k = min(range(len(idx)), key=lambda t: abs(dist(idx[t - 1], idx[(t + 1) % len(idx)]) - dist(idx[t - 1], idx[t]) - dist(idx[t], idx[(t + 1) % len(idx)])))
        idx.pop(k)
    q = [P[i] for i in idx]
    # start at the top-most point, go clockwise (y down)
    st = min(range(len(q)), key=lambda i: (q[i][1], q[i][0]))
    q = q[st:] + q[:st]
    area = sum(q[i][0] * q[(i + 1) % len(q)][1] - q[(i + 1) % len(q)][0] * q[i][1] for i in range(len(q)))
    if area < 0:
        q = [q[0]] + q[1:][::-1]
    W = max(p[0] for p in q); H = max(p[1] for p in q)
    labels = place_labels(q)
    q = q + [q[0]]
    return dict(fig=fig, n=n_numbers, pts=[[round(x, 2), round(y, 2)] for x, y in q], labels=labels, scale=s,
                offset=[min(xs), min(ys)], W=W, H=H)

def seg_box(a, b, bx, pad=0.0):
    """True if segment a-b passes through box bx (x0, y0, x1, y1) grown by pad (exact, Liang-Barsky)."""
    x0, y0, x1, y1 = bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad
    dx, dy = b[0] - a[0], b[1] - a[1]; t0, t1 = 0.0, 1.0
    for p, q_ in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q_ < 0: return False
        else:
            t = q_ / p
            if p < 0: t0 = max(t0, t)
            else: t1 = min(t1, t)
            if t0 > t1: return False
    return True

def box_dist(bx, p):
    """Distance from point p to box bx (0 if inside)."""
    return math.hypot(max(bx[0] - p[0], 0, p[0] - bx[2]), max(bx[1] - p[1], 0, p[1] - bx[3]))

def place_labels(q, fs=DOT_FS):
    """Put each number outside the shape near its dot, avoiding dots, edges and other labels.
    q is the ring of distinct dots; one more label (number len(q) + 1) is placed beside dot 1, which it shares."""
    n = len(q); placed = []
    cx = sum(p[0] for p in q) / n; cy = sum(p[1] for p in q) / n
    def wbox(i, x, y):
        w = fs * 0.55 * len(str(i + 1)); h = fs * 0.75
        return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    def seg_hits(bx, a, b):
        return seg_box(a, b, bx, 1.0)
    # candidates for each number, best first, that clear every dot and joining line and sit nearer their own dot
    # (margin tiers 3, 1.5, 0.5 pt); then place the numbers with the fewest choices first, avoiding other numbers
    cands = []
    for i in range(n + 1):
        x, y = q[i % n]
        a = q[(i - 1) % n]; b = q[(i + 1) % n]
        tx, ty = b[0] - a[0], b[1] - a[1]
        L = math.hypot(tx, ty) or 1
        nx, ny = ty / L, -tx / L          # right-hand normal = outward for clockwise (y down)
        cs = []
        for margin in (3.0, 1.5, 0.5):
            for rad in (8, 9, 10, 11, 12, 14, 16, 19, 22, 26, 30):
                for ang in [0] + [s_ * a_ for a_ in range(15, 180, 15) for s_ in (1, -1)] + [180]:
                    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                    dx, dy = nx * ca - ny * sa, nx * sa + ny * ca
                    bx = wbox(i, x + dx * rad, y + dy * rad)
                    if any(bx[0] - 2.5 <= p[0] <= bx[2] + 2.5 and bx[1] - 2.5 <= p[1] <= bx[3] + 2.5 for p in q): continue
                    if any(seg_hits(bx, q[j], q[(j + 1) % n]) for j in range(n)): continue
                    if any(box_dist(bx, p) < box_dist(bx, (x, y)) + margin for j, p in enumerate(q) if j != i % n): continue
                    if bx not in cs: cs.append(bx)
        cands.append(cs or [wbox(i, x + nx * 14, y + ny * 14)])
    placed = [None] * (n + 1)
    order = [t for t in sorted(range(n + 1), key=lambda t: len(cands[t])) if t != n]
    order.insert(order.index(0) + 1, n)   # the shared last number goes right after number 1
    for i in order:
        free = [bx for bx in cands[i] if all(o is None or bx[2] < o[0] or bx[0] > o[2] or bx[3] < o[1] or bx[1] > o[3] for o in placed)]
        if i == n:   # keep it well apart from "1" so the two never read as one number (e.g. "1 60" as 160)
            o = placed[0]
            apart = [bx for bx in free if bx[2] + SHARED_GAP < o[0] or bx[0] > o[2] + SHARED_GAP or bx[3] < o[1] or bx[1] > o[3]]
            apart.sort(key=lambda bx: bx[3] < o[1] or bx[1] > o[3], reverse=True)   # prefer above or below "1"
            free = apart or free
        placed[i] = (free or cands[i])[0]
    return [[round(v, 2) for v in b] for b in placed]

def verify_dots(d, min_gap=17.0):
    pts = d['pts']; N = len(pts)
    assert N == d['n'], f'{N} numbers, {d["n"]} stated'
    assert pts[-1] == pts[0], 'the last number must share dot 1 (no pre-drawn closing line)'
    q = pts[:-1]; n = len(q)
    gmin = min(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in itertools.combinations(q, 2))
    assert gmin >= min_gap - 0.01, f'two dots only {gmin:.1f} pt apart (need {min_gap} pt = 6 mm)'
    L = d['labels']
    assert len(L) == N, f'{len(L)} labels for {N} numbers'
    over = [(i, j) for i, j in itertools.combinations(range(N), 2)
            if not (L[i][2] < L[j][0] or L[i][0] > L[j][2] or L[i][3] < L[j][1] or L[i][1] > L[j][3])]
    assert not over, f'labels overlap: {over[:3]}'
    on_dot = [i for i in range(N) if any(L[i][0] - 1.5 <= p[0] <= L[i][2] + 1.5 and L[i][1] - 1.5 <= p[1] <= L[i][3] + 1.5 for p in q)]
    assert not on_dot, f'labels cover a dot: {on_dot[:3]}'
    on_line = [i for i in range(N) if any(seg_box(pts[j], pts[j + 1], L[i]) for j in range(N - 1))]
    assert not on_line, f'labels sit on a joining line: {on_line[:3]}'
    unclear = [i for i in range(N) if any(box_dist(L[i], p) < box_dist(L[i], pts[i]) + 0.5 - 0.01 for j, p in enumerate(q) if j != i % n)]
    assert not unclear, f'numbers nearer another dot than their own: {[u + 1 for u in unclear[:5]]}' 
    assert not on_line, f'labels sit on a joining line: {on_line[:3]}'
    A, B = L[0], L[-1]
    assert B[3] < A[1] or B[1] > A[3] or B[2] + SHARED_GAP - 0.01 <= A[0] or B[0] >= A[2] + SHARED_GAP - 0.01, \
        f'"1" and "{N}" share dot 1 and sit too close side by side (could read as one number)'
    h = float(min(b[3] - b[1] for b in L))
    assert h >= 11.0 * 0.75 - 0.01, f'label box sized for {h / 0.75:.1f} pt type (need 11-12 pt)'
    return dict(numbers=N, dots=n, min_gap_pt=round(gmin, 1), min_gap_mm=round(gmin / 72 * 25.4, 1), label_pt=round(h / 0.75, 1))

# ======================= CALM =======================
CALM_SCENES = {
 'garden': [O_('sun', 80, 130, 110), O_('cloud', 300, 120, 120), O_('butterfly', 420, 230, 90), O_('glim', 230, 260, 80),
            O_('fence', 260, 520, 300), O_('flower', 70, 600, 170), O_('flower', 190, 610, 140), O_('snail', 320, 610, 100),
            O_('flower', 450, 600, 160)],
 'rainforest': [O_('sloth_full', 160, 190, 220), O_('butterfly', 420, 120, 90), O_('toucan', 400, 360, 160), O_('glim', 120, 330, 80),
                O_('leaf', 70, 610, 140), O_('frog', 230, 610, 120), O_('flower', 360, 610, 130), O_('leaf', 470, 600, 110)],
 'polar': [O_('moon', 80, 120, 90), O_('iceberg', 330, 300, 280), O_('owl', 110, 330, 120), O_('walrus_full', 150, 610, 200),
           O_('walrus_full', 380, 620, 170, True), O_('arcticfox', 470, 470, 80)],
 'night': [O_('moon', 90, 140, 120), O_('star', 230, 90, 50), O_('star', 330, 170, 40), O_('planet', 430, 130, 120),
           O_('star', 300, 300, 36), O_('glim', 120, 330, 80), O_('tree', 90, 610, 170), O_('telescope', 300, 610, 220),
           O_('house', 450, 610, 150)],
}
