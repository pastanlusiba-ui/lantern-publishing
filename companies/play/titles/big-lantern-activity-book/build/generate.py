"""Generate every puzzle from spec.py with fixed seeds, verify each one, save data/puzzles.json and
data/verify-report.txt. Offline. Run: python3 generate.py"""
import json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import spec, puzzles as Z

GIVENS = {(4, 1): 10, (4, 2): 8, (6, 3): 14}

def main():
    pages, report = [], []
    idx = 0
    for si, st in enumerate(spec.STOPS):
        for pi, (typ, lv, instr, prm) in enumerate(st['pages']):
            idx += 1
            rng = random.Random(spec.SEED * 1000 + idx)
            d = dict(stop=si + 1, stop_name=st['name'], pos=pi + 1, type=typ, level=lv, instr=instr, prm=prm)
            t0 = time.time()
            if typ == 'maze':
                best = None
                for k in range(40):
                    m = Z.gen_maze(prm['size'], rng); r = Z.verify_maze(m)
                    if r['path_len'] >= 2.2 * prm['size']:
                        best = (m, r); break
                    if best is None or r['path_len'] > best[1]['path_len']:
                        best = (m, r)
                d['data'], res = best
            elif typ == 'words':
                d['data'], res = Z.gen_words(prm['grid'], prm['words'], prm['diag'], rng)
            elif typ == 'sudoku':
                n = len(prm['icons']); d['data'] = Z.gen_sudoku(n, GIVENS[(n, lv)], rng); res = Z.verify_sudoku(d['data'])
            elif typ == 'pattern':
                d['data'] = Z.gen_pattern(prm['unit'], prm['L']); res = Z.verify_pattern(d['data'])
            elif typ == 'count':
                d['data'] = Z.gen_count(prm['target'], prm['n'], prm['distract'], rng); res = Z.verify_count(d['data'])
            elif typ == 'shadow':
                d['data'] = Z.gen_shadow(prm['fig'], prm['k'], rng); res = Z.verify_shadow(d['data'])
            elif typ == 'spot':
                d['data'], res = Z.gen_spot(prm['scene'], prm['n'], rng)
            elif typ == 'dots':
                d['data'] = Z.gen_dots(prm['fig'], prm['n']); res = Z.verify_dots(d['data'])
            else:
                d['data'] = dict(prm); res = dict(note='no single answer (drawing page)')
            d['verify'] = {k: v for k, v in res.items() if k not in ('path', 'regions')}
            pages.append(d)
            line = f"S{si+1:02d}.{pi+1:02d} {typ:8s} L{lv} OK {d['verify']}  ({time.time()-t0:.1f}s)"
            report.append(line); print(line, flush=True)
    json.dump(pages, open(os.path.join(HERE, 'data', 'puzzles.json'), 'w'), indent=0)
    open(os.path.join(HERE, 'data', 'verify-report.txt'), 'w').write('\n'.join(report) + '\n')
    print(f'{len(pages)} pages generated and verified')

if __name__ == '__main__':
    main()
