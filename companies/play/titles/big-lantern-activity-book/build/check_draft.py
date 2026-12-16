"""Independent check of manuscript/manuscript-v1-chatgpt.md (the unchecked ChatGPT plan).
Parses every activity row, then checks counts, instruction patterns, word counts, word banks (fit, duplicates,
blocklist, edition-neutral spelling), pattern answers, count targets and stated difference counts.
Usage: python3 check_draft.py ../manuscript/manuscript-v1-chatgpt.md   (offline; prints a report)
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocklist

TYPES = {'Maze': 'maze', 'Dot-to-dot': 'dots', 'Spot the difference': 'spot', 'Word search': 'words', 'Picture sudoku': 'sudoku',
         'Patterns': 'pattern', 'Find and count': 'count', 'Shadow match': 'shadow', 'Finish the picture': 'finish', 'Calm drawing': 'calm'}
REQUIRED = dict(maze=22, dots=16, spot=10, words=12, sudoku=8, pattern=8, count=8, shadow=6, finish=6, calm=4)
PATTERNS = dict(maze=r"^Help .+ get to .+\.$", dots=r"^Join the dots from 1 to \d+\.$", spot=r"^Find \d+ differences\.$",
                words=r"^Find the words\. They go across and down( and corner to corner)?\.$",
                sudoku=r"^Every row, column and box has each .+ once\.$", pattern=r"^Draw what comes next\.$",
                count=r"^How many .+ can you find\?$", shadow=r"^Which shadow matches .+\? Circle it\.$",
                finish=r"^Draw the missing half\.$", calm=r"^Use your crayons\. Take your time\.$")
SPLIT = {'COLOUR', 'COLOR', 'GREY', 'GRAY', 'MUM', 'MOM', 'CENTRE', 'CENTER', 'FAVOURITE', 'FAVORITE', 'TYRE', 'TIRE',
         'JEWELLERY', 'JEWELRY', 'ALUMINIUM', 'ALUMINUM', 'PYJAMAS', 'PAJAMAS', 'NAPPY', 'DIAPER', 'AEROPLANE', 'AIRPLANE'}
# Concept caps (concept.md activity table)
COUNT_CAP = {1: 5, 2: 10, 3: 20}
SPOT_CONCEPT = {1: (3, 3), 2: (5, 5), 3: (7, 8)}
# Pattern units as described in the draft spec text (transcribed), with the item after which the blank sits.
PATTERN_UNITS = {
    (1, 4): (['leaf', 'flower'], 'leaf'), (2, 4): (['egg', 'egg', 'leaf'], 'egg2'), (4, 4): (['leaf', 'frog', 'flower'], 'frog'),
    (5, 4): (['zebra', 'zebra', 'elephant', 'giraffe'], 'elephant'), (6, 4): (['cone', 'leaf', 'leaf', 'cone', 'cone'], 4),
    (7, 4): (['bus', 'bicycle', 'lamp', 'bicycle'], 'lamp'), (8, 4): (['beetle', 'rock', 'lizard', 'rock', 'beetle'], 4),
    (10, 4): (['crescent Moon symbol', 'star', 'star', 'ringed planet', 'crescent Moon symbol'], 4)}

def parse(path):
    lines = [l.strip() for l in open(path, encoding='utf-8') if l.strip()]
    stops, i = [], 0
    while i < len(lines):
        m = re.match(r"^Stop (\d+): (.+)$", lines[i])
        if m and 'Difficulty' in ' '.join(lines[i + 1:i + 3]):
            st = dict(n=int(m.group(1)), name=m.group(2), rows=[], banks=[], extra=[])
            j = i + 1
            while j < len(lines) and not re.match(r"^Stop \d+: ", lines[j]) and not lines[j].startswith('Part III'):
                l = lines[j]
                if l.startswith("Glim's hint:"):
                    st['hint'] = l.split(':', 1)[1].strip()
                if l.startswith('Stop opener:'):
                    st['opener'] = l.split(':', 1)[1].strip()
                if l.startswith('Word-search bank'):
                    st['banks'].append(l)
                if l.startswith(('Find-and-count target', 'Pattern answer', 'Finish-the-picture target')):
                    st['extra'].append(l)
                if l == 'Scene and production specification':
                    k = j + 1
                    while k + 4 < len(lines) and re.fullmatch(r"\d+", lines[k]) and lines[k + 1] in TYPES:
                        st['rows'].append(dict(page=int(lines[k]), type=TYPES[lines[k + 1]], level=int(lines[k + 2]),
                                               instr=lines[k + 3], spec=lines[k + 4]))
                        k += 5
                    j = k - 1
                j += 1
            stops.append(st)
            i = j
        else:
            i += 1
    return stops

def wc(s):
    return len(re.findall(r"[A-Za-z0-9']+", s))

def main(path):
    stops = parse(path)
    out = []; P = out.append
    rows = [(s['n'], r) for s in stops for r in s['rows']]
    P(f"Parsed {len(stops)} stops, {len(rows)} activity rows.")
    for s in stops:
        P(f"  Stop {s['n']} {s['name']}: {len(s['rows'])} rows")
    tot = {}
    for _, r in rows:
        tot[r['type']] = tot.get(r['type'], 0) + 1
    P("\nTotals vs required:")
    for t, req in REQUIRED.items():
        P(f"  {t:8s} draft {tot.get(t, 0):3d} required {req:3d} {'OK' if tot.get(t, 0) == req else 'MISMATCH'}")
    P("\nInstruction pattern and length (max 12 words):")
    bad = 0
    for n, r in rows:
        ok = re.match(PATTERNS[r['type']], r['instr']) is not None
        w = wc(r['instr'])
        if not ok or w > 12:
            bad += 1; P(f"  FAIL stop {n} p{r['page']} {r['type']}: '{r['instr']}' ({w} words)")
    P(f"  {len(rows) - bad} of {len(rows)} instructions follow the table and are 12 words or fewer.")
    P("\nGlim hints (max 12 words, first person, no answer given):")
    for s in stops:
        h = s.get('hint', '')
        P(f"  Stop {s['n']}: '{h}' = {wc(h)} words {'OK' if wc(h) <= 12 and re.match(r'^I ', h) else 'CHECK'}")
    P("\nWord banks:")
    words_all = []
    for s in stops:
        for b in s['banks']:
            if not re.search(r'Page (\d+)', b):
                P(f"  Stop {s['n']}: '{b}' (no word search)"); continue
            words = [w.strip(' .') for w in b.split(':', 1)[1].split(',')]
            page = re.search(r"Page (\d+)", b).group(1)
            row = [r for r in s['rows'] if r['page'] == int(page)][0]
            g = re.search(r"(\d+) . (\d+) grid", row['spec'])
            size = int(g.group(1)) if g else None
            need = 6 if row['level'] == 2 else 10
            longest = max(len(w) for w in words)
            subs = [(a, b2) for a in words for b2 in words if a != b2 and (a in b2 or a[::-1] in b2)]
            bl = {w: blocklist.scan_word(w) for w in words}
            bl = {k: v for k, v in bl.items() if v}
            split = [w for w in words if w in SPLIT]
            P(f"  Stop {s['n']} p{page} L{row['level']} grid {size}: {len(words)} words (need {need}); longest {longest} "
              f"{'fits' if size and longest <= size else 'DOES NOT FIT'}; inside-another {subs or 'none'}; "
              f"blocklist {bl or 'none'}; US/UK split {split or 'none'}")
            words_all += [(s['n'], w) for w in words]
    P("\nPattern answers (computed from the unit; blank after the stated item):")
    for s in stops:
        stated = [e for e in s['extra'] if e.startswith('Pattern answer')]
        for r in s['rows']:
            if r['type'] != 'pattern':
                continue
            unit, after = PATTERN_UNITS[(s['n'], r['page'])]
            if isinstance(after, int):
                idx = after          # blank after the fourth item of a unit -> answer is item index 4
            elif after == 'egg2':
                idx = 2
            else:
                idx = (unit.index(after) + 1) % len(unit)
            ans = unit[idx % len(unit)]
            P(f"  Stop {s['n']} p{r['page']}: unit {unit} -> answer '{ans}'; draft says {stated[0].split(':', 1)[1].strip() if stated else 'n/a'}")
    P("\nFind-and-count targets vs concept caps (L1<=5, L2<=10, L3<=20):")
    for s in stops:
        for r in s['rows']:
            if r['type'] == 'count':
                m = re.search(r"[Ee]xactly (\w+)", r['spec'])
                nums = dict(six=6, eight=8, ten=10, twelve=12, fourteen=14, sixteen=16, eighteen=18, twenty=20)
                v = nums.get(m.group(1).split('-')[0], None) if m else None
                if m and m.group(1).startswith('twenty'):
                    v = 24 if 'four' in r['spec'] else 20
                cap = COUNT_CAP[r['level']]
                P(f"  Stop {s['n']} p{r['page']} L{r['level']}: {v} -> {'OK' if v and v <= cap else 'OVER CAP ' + str(cap)}")
    P("\nSpot-the-difference counts vs concept (L1 3, L2 5, L3 7-8):")
    for s in stops:
        for r in s['rows']:
            if r['type'] == 'spot':
                v = int(re.search(r"(\d+)", r['instr']).group(1)); lo, hi = SPOT_CONCEPT[r['level']]
                P(f"  Stop {s['n']} L{r['level']}: {v} -> {'OK' if lo <= v <= hi else 'OUTSIDE ' + str((lo, hi))}")
    P("\nShadow-match choices vs concept (L1 3, L2 4, L3 5):")
    for s in stops:
        for r in s['rows']:
            if r['type'] == 'shadow':
                v = re.search(r"(\w+) silhouette choices", r['spec']).group(1)
                P(f"  Stop {s['n']} L{r['level']}: {v} choices -> concept says {3 if r['level']==1 else 4 if r['level']==2 else 5}")
    print('\n'.join(out))
    return stops

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'manuscript', 'manuscript-v1-chatgpt.md'))
