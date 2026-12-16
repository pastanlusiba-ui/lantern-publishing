"""Blocklist scan for word-search grids. Offline; reads blocklist.txt next to this file."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DIRS8 = [(0, 1), (1, 0), (1, 1), (1, -1), (0, -1), (-1, 0), (-1, -1), (-1, 1)]

def load(path=os.path.join(HERE, 'blocklist.txt')):
    out = []
    for line in open(path, encoding='utf-8'):
        w = line.strip().upper()
        if w and not w.startswith('#') and w.isalpha():
            out.append(w)
    return sorted(set(out))

def lines_all_directions(grid):
    """Every straight line of letters through the grid, in all 8 directions."""
    n = len(grid); m = len(grid[0])
    seen = []
    for dr, dc in DIRS8:
        for r in range(n):
            for c in range(m):
                pr, pc = r - dr, c - dc
                if 0 <= pr < n and 0 <= pc < m:
                    continue  # not a line start
                s = []
                rr, cc = r, c
                while 0 <= rr < n and 0 <= cc < m:
                    s.append(grid[rr][cc]); rr += dr; cc += dc
                seen.append(''.join(s))
    return seen

def scan_grid(grid, words=None):
    words = words or load()
    hits = []
    for line in lines_all_directions(grid):
        for w in words:
            if w in line:
                hits.append(w)
    return sorted(set(hits))

def scan_word(word, words=None):
    words = words or load()
    w = word.upper()
    return sorted({b for b in words if b in w or b in w[::-1]})
