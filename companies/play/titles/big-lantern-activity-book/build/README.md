# build/: scripts for The Big Lantern Activity Book

(done by Claude Duet acting as lantern-play-it-expert)

Every puzzle, every picture and the answer key in this book are made by these scripts. They run offline: no network, accounts, keys or personal data. They read and write files in this folder only. Python 3 with reportlab 5.0.1, Pillow, numpy and pypdf (already in the container), plus poppler's `pdftoppm`, `pdffonts`, `pdfimages` and `pdftotext` for the after-layout checks.

## Run in this order

| Step | Command | Writes |
|---|---|---|
| 1 | `python3 check_draft.py > data/check-draft-output.txt` | `data/check-draft-output.txt`: check of the ChatGPT draft table (`manuscript/manuscript-v1-chatgpt.md`) |
| 2 | `python3 generate.py` | `data/puzzles.json` and `data/verify-report.txt`: 100 pages made from `spec.py` with fixed seeds (seed 20261216), each checked |
| 3 | `python3 test_all.py` | prints: re-checks every saved puzzle and shows each checker catches a broken puzzle |
| 4 | `python3 layout.py` | `out/Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf` (120 pages) and `data/layout-manifest.json` |
| 5 | `python3 postcheck.py` | `data/postcheck-report.txt` and `out/contact-sheet.png`: checks run on the finished PDF |

## Files

| File | What it does |
|---|---|
| `spec.py` | The book plan: 10 stops, 10 pages each, with instruction, level and settings. Changes from the ChatGPT draft are listed in `reviews/puzzle-check-2026-12-16.md` |
| `icons.py` | About 96 line-art pictures drawn from code (shapes in a 100 x 100 box), including Glim, an original firefly |
| `render.py` | Draws pictures into the PDF in pure black and white only (line weights 0.8 to 2.2 pt, never below 0.75 pt) and into pixel masks for checking |
| `puzzles.py` | Makers and checkers: maze (one path, by search), word search (each word once, blocklist), picture sudoku (one solution), pattern, find and count, shadow match, spot the difference (pixel diff), dot-to-dot (6 mm spacing) |
| `blocklist.txt`, `blocklist.py` | 88 rude or unsafe words; every straight line in a grid is scanned in all 8 directions |
| `check_draft.py` | Reads the ChatGPT draft's tables and checks counts, instructions, hints and answers |
| `generate.py` | Runs the makers with fixed seeds and refuses to save a puzzle that fails its checker |
| `layout.py` | Lays out the interior: 8.5 x 11 in, no bleed, inside margin 0.625 in, outside, top and bottom 0.5 in; fonts embedded; answer key drawn from the same data |
| `postcheck.py` | Checks the finished PDF: size, fonts, colour, line weight, mazes and spot-the-difference read back from the printed pixels, dot spacing, word grids |
| `fonts/` | Alegreya and Alegreya Sans (SIL Open Font License, texts included), from github.com/google/fonts; SHA-256 in `reviews/script-review-2026-12-16.md` |

## Folder note
The house IT Expert brief puts title scripts in `tools/`. This title's brief from the coordinator says `build/`, so they are here. Moving them is a one-line change if HQ prefers `tools/`.
