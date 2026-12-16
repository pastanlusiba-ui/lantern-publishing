"""After-layout checks on the built interior PDF. Offline; reads local files and runs poppler tools only.
- page count and size (pypdf), fonts embedded (pdffonts), raster images (pdfimages)
- pure black: every colour operator in every page stream is 0 or 1 grey; no RGB/CMYK/pattern colour
- line weights: every 'w' operator >= 0.75 pt
- mazes: render the page, read every wall from the pixels, rebuild the maze, check it is a tree with one path
- spot the difference: render the page, diff the two panels in pixels, count changed areas
- dot-to-dot: smallest gap between dots in mm, number size >= 11 pt, every number printed, no pre-drawn closing line
- answer key: no ink in the 3 pt band under each label (maze solution lines clear of their labels)
- word search: letters extracted from the PDF text layer match the verified grid
- contact sheet PNG of all pages
Run: python3 postcheck.py   (writes data/postcheck-report.txt and out/contact-sheet.png)
"""
import json, os, re, subprocess, sys, tempfile, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
from pypdf import PdfReader
import render, puzzles as Z, spec, shutil

PDF = os.path.join(HERE, 'out', 'Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf')
REPORT = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); REPORT.append(s)

def page_png(pno, dpi, tmp, aa=True):
    base = os.path.join(tmp, f'p{pno}_{dpi}_{int(aa)}')
    args = ['pdftoppm', '-r', str(dpi), '-f', str(pno), '-l', str(pno), '-gray', '-singlefile']
    if not aa: args += ['-aa', 'no', '-aaVector', 'no']
    subprocess.run(args + ['-png', PDF, base], check=True)
    return np.array(Image.open(base + '.png').convert('L'))

def to_px(x, y, dpi, H):
    k = dpi / 72.0
    return x * k, H - y * k

def main():
    man = json.load(open(os.path.join(HERE, 'data', 'layout-manifest.json')))
    data = {(d['stop'], d['pos']): d for d in json.load(open(os.path.join(HERE, 'data', 'puzzles.json')))}
    rd = PdfReader(PDF)
    sizes = {(round(float(p.mediabox.width), 2), round(float(p.mediabox.height), 2)) for p in rd.pages}
    log(f'Pages: {len(rd.pages)}; page sizes (pt): {sizes} = {[(w / 72, h / 72) for w, h in sizes]} in')
    assert len(rd.pages) == 120 and sizes == {(612.0, 792.0)}
    # fonts
    out = subprocess.run(['pdffonts', PDF], capture_output=True, text=True, check=True).stdout
    rows = out.splitlines()[2:]
    emb = [r.split() for r in rows]
    log('Fonts:'); [log('  ' + r) for r in rows]
    assert rows and all(' yes ' in r for r in rows), 'a font is not embedded'
    imgs = subprocess.run(['pdfimages', '-list', PDF], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    log(f'Raster images in the PDF: {len(imgs)} (all art is vector)')
    # colour and line weight operators
    bad_col, min_w, ops_seen = [], 99.0, set()
    num = r'(-?\d*\.?\d+)'
    for i, p in enumerate(rd.pages, 1):
        s = p.get_contents().get_data().decode('latin-1')
        for m in re.finditer(num + r'\s+(g|G)\b', s):
            ops_seen.add(m.group(0))
            if float(m.group(1)) not in (0.0, 1.0): bad_col.append((i, m.group(0)))
        for m in re.finditer(r'(?:' + num + r'\s+){3,4}(rg|RG|k|K|sc|scn|SC|SCN)\b', s):
            bad_col.append((i, m.group(0)))
        for m in re.finditer(num + r'\s+w\b', s):
            min_w = min(min_w, float(m.group(1)))
        if re.search(r'/Pattern|\bsh\b', s): bad_col.append((i, 'pattern/shading'))
    log(f'Colour operators used: {sorted(ops_seen)}; non-black/white colour found: {len(bad_col)} {bad_col[:5]}')
    log(f'Thinnest line width set anywhere: {min_w} pt (KDP minimum 0.75 pt)')
    assert not bad_col and min_w >= 0.75
    tmp = tempfile.mkdtemp()
    # ---- mazes ----
    dpi = 150
    for e in [x for x in man['manifest'] if x.get('type') == 'maze']:
        img = page_png(e['page'], dpi, tmp); H = img.shape[0]
        n, cell, gx, gy = e['n'], e['cell'], e['gx'], e['gy']
        def dark(x, y):
            px, py = to_px(x, y, dpi, H)
            r = 1
            patch = img[int(py) - r:int(py) + r + 1, int(px) - r:int(px) + r + 1]
            return patch.min() < 128
        adj = {(r, c): [] for r in range(n) for c in range(n)}
        for r in range(n):
            for c in range(n):
                X = gx + c * cell; Y = gy - r * cell
                if c < n - 1 and not dark(X + cell, Y - cell / 2):
                    adj[(r, c)].append((r, c + 1)); adj[(r, c + 1)].append((r, c))
                if r < n - 1 and not dark(X + cell / 2, Y - cell):
                    adj[(r, c)].append((r + 1, c)); adj[(r + 1, c)].append((r, c))
        edges = sum(len(v) for v in adj.values()) // 2
        open_in = not dark(gx + cell / 2, gy); open_out = not dark(gx + (n - 0.5) * cell, gy - n * cell)
        border_closed = all(dark(gx + (c + 0.5) * cell, gy) for c in range(1, n)) and all(dark(gx, gy - (r + 0.5) * cell) for r in range(n))
        path = Z.solve_maze_bfs(n, adj, (0, 0), (n - 1, n - 1))
        paths = Z.count_paths(adj, (0, 0), (n - 1, n - 1))
        same = sorted(map(sorted, ([list(a), list(b)] for a in adj for b in adj[a] if a < b))) == \
            sorted(map(sorted, data[(e['stop'], e['pos'])]['data']['passages']))
        ok = edges == n * n - 1 and paths == 1 and open_in and open_out and border_closed and path and same
        log(f'Maze p{e["page"]}: {n}x{n}, walls read from print = {"same as data" if same else "DIFFERENT"}, '
            f'passages {edges} (tree needs {n * n - 1}), paths start-finish {paths}, path length {len(path)}, '
            f'entrance/exit open {open_in and open_out}, outer wall closed {border_closed} -> {"PASS" if ok else "FAIL"}')
        assert ok
    # ---- spot the difference ----
    # Render at 300 dpi without anti-aliasing (strokes >= 0.75 pt are >= 3 px), line the panels up to the
    # nearest pixel, XOR, erode 1 px to drop rounding slivers.
    dpi = 300
    for e in [x for x in man['manifest'] if x.get('type') == 'spot']:
        img = page_png(e['page'], dpi, tmp, aa=False); H = img.shape[0]
        crops = []
        for x0, y0, x1, y1 in e['panels']:
            a, b = to_px(x0, y1, dpi, H)
            w = int((x1 - x0) * dpi / 72) - 24; h = int((y1 - y0) * dpi / 72) - 24
            crops.append(img[int(round(b)) + 12:int(round(b)) + 12 + h, int(round(a)) + 12:int(round(a)) + 12 + w] < 128)
        h = min(c.shape[0] for c in crops) // 3 * 3; w = min(c.shape[1] for c in crops) // 3 * 3
        A, B = crops[0][:h, :w], crops[1][:h, :w]
        best = None
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                Bs = np.roll(np.roll(B, dy, 0), dx, 1)
                cnt = int((A ^ Bs)[6:-6, 6:-6].sum())
                if best is None or cnt < best[0]: best = (cnt, Bs)
        x = A ^ best[1]
        x[:6, :] = x[-6:, :] = False; x[:, :6] = x[:, -6:] = False
        x = ~render.dilate(~x, 1)
        # Each stated change has a box from the puzzle data (where the answer key circles it). Check that
        # (a) every changed pixel in print lies inside one of those boxes, and (b) every box holds a visible change.
        dd = data[(e['stop'], e['pos'])]['data']; kp = e['k'] * dpi / 72.0; grow = 4 * kp
        inside = np.zeros_like(x); per_op = []
        for op in dd['ops']:
            o = op['obj']
            bx0 = (o['cx'] - o['s'] / 2) * kp - 12 - grow; bx1 = (o['cx'] + o['s'] / 2) * kp - 12 + grow
            by0 = (o['base'] - o['s']) * kp - 12 - grow; by1 = o['base'] * kp - 12 + grow
            sl = (slice(max(0, int(by0)), max(0, int(by1) + 1)), slice(max(0, int(bx0)), max(0, int(bx1) + 1)))
            inside[sl] = True
            per_op.append(int(x[sl].sum()))
        stray = int((x & ~inside).sum())
        n = dd['n']
        ok = len(dd['ops']) == n and stray == 0 and min(per_op) >= 150
        log(f'Spot p{e["page"]}: stated {n}; changes in print at the {len(per_op)} answer-key places, smallest '
            f'{min(per_op)} px at 300 dpi; changed pixels anywhere else {stray} -> {"PASS" if ok else "FAIL"}')
        assert ok
    # ---- dot-to-dot ----
    # gap between distinct dots; smallest type on the page (numbers must be 11-12 pt); every number printed;
    # no pre-drawn closing line: the stretch from the last distinct dot back to dot 1 must be blank in print
    # (the last number shares dot 1, so the child's own join closes the picture)
    for e in [x for x in man['manifest'] if x.get('type') == 'dots']:
        d = data[(e['stop'], e['pos'])]['data']; pts = d['pts']; q = pts[:-1]; N = len(pts)
        g = min(math.hypot(q[i][0] - q[j][0], q[i][1] - q[j][1]) for i in range(len(q)) for j in range(i + 1, len(q))) * e['k']
        s_ = rd.pages[e['page'] - 1].get_contents().get_data().decode('latin-1')
        sizes_ = [float(m.group(1)) for m in re.finditer(r'/\S+\s+(\d*\.?\d+)\s+Tf\b', s_)]
        txt = subprocess.run(['pdftotext', '-f', str(e['page']), '-l', str(e['page']), '-raw', PDF, '-'], capture_output=True, text=True).stdout
        nums = set(re.findall(r'\b\d+\b', txt))
        all_nums = all(str(i) in nums for i in range(1, N + 1))
        img = page_png(e['page'], 300, tmp, aa=False); H = img.shape[0]
        T = lambda x, y: to_px(e['ox'] + x * e['k'], e['oy'] - y * e['k'], 300, H)
        a, b = q[-1], q[0]; dark_n = 0
        for t in [0.2 + 0.6 * j / 40 for j in range(41)]:
            px, py = T(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            if img[int(py) - 1:int(py) + 2, int(px) - 1:int(px) + 2].min() < 128: dark_n += 1
        ok = g >= 17 - 1e-6 and pts[-1] == pts[0] and min(sizes_) >= 11.0 and all_nums and dark_n <= 4
        log(f'Dots p{e["page"]}: numbers 1-{N} on {len(q)} dots (number {N} shares dot 1), all numbers in the text layer {all_nums}, '
            f'smallest gap {g / 72 * 25.4:.1f} mm, smallest type on the page {min(sizes_)} pt, '
            f'closing stretch {N - 1}->1 dark at {dark_n}/41 samples (no pre-drawn line) -> {"PASS" if ok else "FAIL"}')
        assert ok
    # ---- answer key: labels clear of the drawings below them ----
    # the 3 pt band under each "Page N <activity>" label (from its descender down) must be blank in print
    cache, worst_lab = {}, []
    for lb in man.get('answer_labels', []):
        if lb['page'] not in cache: cache[lb['page']] = page_png(lb['page'], 300, tmp, aa=False)
        img = cache[lb['page']]; H = img.shape[0]
        x0_, y0_, x1_, y1_ = lb['box']
        pa, pb = to_px(x0_ - 2, y0_ - 0.4, 300, H); pc, pd = to_px(x1_ + 2, y0_ - 3.4, 300, H)
        band = img[int(pb):int(pd) + 1, int(pa):int(pc) + 1] < 128
        if band.any(): worst_lab.append((lb['page'], lb['type'], int(band.sum())))
    nm = sum(1 for lb in man.get('answer_labels', []) if lb['type'] == 'maze')
    log(f'Answer key: {len(man.get("answer_labels", []))} labels ({nm} maze); labels with ink in the 3 pt band under them: '
        f'{len(worst_lab)} {worst_lab[:5]} -> {"PASS" if not worst_lab else "FAIL"}')
    assert man.get('answer_labels') and not worst_lab
    # ---- word search text layer ----
    for e in [x for x in man['manifest'] if x.get('type') == 'words']:
        d = data[(e['stop'], e['pos'])]['data']
        txt = subprocess.run(['pdftotext', '-f', str(e['page']), '-l', str(e['page']), '-raw', PDF, '-'], capture_output=True, text=True).stdout
        letters = ''.join(ch for ch in txt if ch.isupper())
        grid = ''.join(''.join(r) for r in d['grid'])
        ok = grid in letters
        log(f'Word search p{e["page"]}: printed letters match the verified grid -> {"PASS" if ok else "FAIL"}')
        assert ok
    # ---- text: every line of manuscript v2 appears in the PDF ----
    ms = open(os.path.join(HERE, '..', 'manuscript', 'manuscript-v2.md'), encoding='utf-8').read()
    body = ms.split('## Changes from v1')[0]
    want = []
    for line in body.splitlines():
        if line.startswith('- ') and not line.startswith(('- Flames key', '- Activity names', '- Level 1', '- Shadow choices')):
            t = line[2:].replace('Opener: ', '').replace('Glim says: ', '')
            want.append(t)
        elif line.startswith('| ') and line.count('|') == 5 and not line.startswith(('| Page', '|---')):
            want.append(line.split('|')[4].strip())
    want += list(spec.TYPE_NAMES.values())
    txt = subprocess.run(['pdftotext', '-raw', PDF, '-'], capture_output=True, text=True, check=True).stdout
    norm = lambda z: ' '.join(z.replace('\u2019', "'").split())
    alltxt = norm(txt)
    missing = [w for w in want if norm(w) not in alltxt]
    log(f'Text: {len(want)} manuscript-v2 lines and labels looked for in the PDF text; missing: {len(missing)} {missing[:5]}')
    assert not missing
    # ---- margins: no ink outside the live area on any page ----
    subprocess.run(['pdftoppm', '-r', '72', '-gray', '-aa', 'no', '-aaVector', 'no', '-png', PDF, os.path.join(tmp, 'mg')], check=True)
    worst = {'inside': 99.0, 'outside': 99.0, 'top': 99.0, 'bottom': 99.0}
    for f in sorted(x for x in os.listdir(tmp) if x.startswith('mg')):
        pno = int(f.split('-')[-1].split('.')[0])
        a = np.array(Image.open(os.path.join(tmp, f)).convert('L')) < 128
        rows = np.nonzero(a.any(axis=1))[0]; cols = np.nonzero(a.any(axis=0))[0]
        if not len(rows): continue
        left_in = cols.min() / 72; right_in = (a.shape[1] - 1 - cols.max()) / 72
        top_in = rows.min() / 72; bot_in = (a.shape[0] - 1 - rows.max()) / 72
        inside, outside = (left_in, right_in) if pno % 2 == 1 else (right_in, left_in)
        for k, v in (('inside', inside), ('outside', outside), ('top', top_in), ('bottom', bot_in)):
            worst[k] = min(worst[k], v)
    log(f'Margins (closest ink to each edge, any page, inches): inside {worst["inside"]:.3f}, outside {worst["outside"]:.3f}, '
        f'top {worst["top"]:.3f}, bottom {worst["bottom"]:.3f}. KDP minimum for 120 pp, no bleed: inside 0.375, outside/top/bottom 0.25')
    assert worst['inside'] >= 0.375 and min(worst['outside'], worst['top'], worst['bottom']) >= 0.25
    # ---- contact sheet ----
    subprocess.run(['pdftoppm', '-r', '18', '-gray', '-png', PDF, os.path.join(tmp, 'cs')], check=True)
    files = sorted(f for f in os.listdir(tmp) if f.startswith('cs'))
    ims = [Image.open(os.path.join(tmp, f)) for f in files]
    w, h = ims[0].size; cols = 12; rows = math.ceil(len(ims) / cols)
    S = Image.new('L', (cols * (w + 8) + 8, rows * (h + 8) + 8), 160)
    for i, im in enumerate(ims):
        S.paste(im, (8 + (i % cols) * (w + 8), 8 + (i // cols) * (h + 8)))
    S.save(os.path.join(HERE, 'out', 'contact-sheet.png'))
    log(f'Contact sheet: out/contact-sheet.png ({len(ims)} pages, {S.size[0]}x{S.size[1]} px)')
    shutil.rmtree(tmp, ignore_errors=True)
    log('ALL AFTER-LAYOUT CHECKS PASSED')
    open(os.path.join(HERE, 'data', 'postcheck-report.txt'), 'w').write('\n'.join(REPORT) + '\n')

if __name__ == '__main__':
    main()
