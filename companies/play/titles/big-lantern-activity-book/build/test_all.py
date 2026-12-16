"""Self-tests for the checkers: re-verify every saved puzzle, and show that each checker catches a broken puzzle.
Offline. Run: python3 test_all.py"""
import copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import puzzles as Z, blocklist

def must_fail(fn, d, what):
    try:
        fn(d)
    except AssertionError:
        print(f'  caught: {what}'); return
    raise SystemExit(f'CHECKER MISSED: {what}')

pages = json.load(open(os.path.join(HERE, 'data', 'puzzles.json')))
V = dict(maze=Z.verify_maze, words=Z.verify_words, sudoku=Z.verify_sudoku, pattern=Z.verify_pattern, count=Z.verify_count,
         shadow=Z.verify_shadow, spot=Z.verify_spot, dots=Z.verify_dots)
n = 0
for p in pages:
    if p['type'] in V:
        V[p['type']](p['data']); n += 1
print(f'1. re-verified {n} saved puzzles from data/puzzles.json: all pass')

print('2. each checker catches a broken puzzle:')
m = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'maze'))
adj = Z.maze_graph(m)
extra = next(([[r, c], [r, c + 1]] for r in range(m['size']) for c in range(m['size'] - 1) if (r, c + 1) not in adj[(r, c)]))
m['passages'].append(extra); must_fail(Z.verify_maze, m, 'maze with one extra gap (two routes)')
w = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'words'))
first = w['words'][0]; cells = w['placed'][first]['cells']
row = (cells[0][0] + 1) % len(w['grid']); w['grid'][row] = first + w['grid'][row][len(first):]
must_fail(Z.verify_words, w, f'word search with {first} written twice')
w2 = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'words' and len(p['data']['grid']) >= 10))
used = {tuple(c) for x in w2['words'] for c in w2['placed'][x]['cells']}
r = next(r for r in range(len(w2['grid'])) if all((r, c) not in used for c in range(3)))
w2['grid'][r] = 'POO' + w2['grid'][r][3:]
must_fail(Z.verify_words, w2, 'word search with a blocked word in the filler letters')
s = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'sudoku'))
for rr in range(s['n']):
    for cc in range(s['n']):
        if s['puzzle'][rr][cc]:
            s['puzzle'][rr][cc] = 0; break
    else: continue
    break
while Z.count_solutions([row[:] for row in s['puzzle']], s['n']) < 2:
    rr, cc = next((a, b) for a in range(s['n']) for b in range(s['n']) if s['puzzle'][a][b])
    s['puzzle'][rr][cc] = 0
must_fail(Z.verify_sudoku, s, 'picture sudoku with too few pictures (two solutions)')
sp = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'spot'))
sp['n'] += 1; must_fail(Z.verify_spot, sp, 'spot the difference with the wrong count stated')
c = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'count'))
c['items'].append(dict(next(it for it in c['items'] if it['icon'] == c['target']), x=-999, y=-999))
must_fail(Z.verify_count, c, 'find-and-count with one more target than stated')
dt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'dots'))
dt['pts'][1] = [dt['pts'][0][0] + 3, dt['pts'][0][1]]; must_fail(Z.verify_dots, dt, 'dot-to-dot with two dots 1 mm apart')
dt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'dots'))
dt['pts'][-1] = [dt['pts'][-1][0] + 40, dt['pts'][-1][1]]; must_fail(Z.verify_dots, dt, 'dot-to-dot whose last number does not share dot 1 (needs a closing line)')
dt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'dots'))
dt['labels'] = [[b[0], (b[1] + b[3]) / 2 - 9 * 0.375, b[2], (b[1] + b[3]) / 2 + 9 * 0.375] for b in dt['labels']]
must_fail(Z.verify_dots, dt, 'dot-to-dot with 9 pt numbers (need 11-12 pt)')
dt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'dots'))
mx, my = (dt['pts'][1][0] + dt['pts'][2][0]) / 2, (dt['pts'][1][1] + dt['pts'][2][1]) / 2
dt['labels'][5] = [mx - 4, my - 4.3, mx + 4, my + 4.3]; must_fail(Z.verify_dots, dt, 'dot-to-dot with a number sitting on a joining line')
dt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'dots'))
dt['labels'][2], dt['labels'][5] = dt['labels'][5], dt['labels'][2]; must_fail(Z.verify_dots, dt, 'dot-to-dot with two numbers swapped (each nearer the wrong dot)')
sh = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'shadow'))
sh['options'].append([]); must_fail(Z.verify_shadow, sh, 'shadow match with two right answers')
pt = copy.deepcopy(next(p['data'] for p in pages if p['type'] == 'pattern'))
pt['answer'] = 'zzz'; must_fail(Z.verify_pattern, pt, 'pattern with a wrong answer in the key')
print('3. blocklist file loads:', len(blocklist.load()), 'words')
print('ALL SELF-TESTS PASSED')
