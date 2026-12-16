# Script review: build/ scripts for The Big Lantern Activity Book

Date: 2026-12-16. Plan step: the HQ Chief IT Officer and Chief Security Officer approve the scripts before anything is generated for the book.

## Part 1. Prepared by the IT Expert
(done by Claude Duet acting as lantern-play-it-expert)

**Honest note on order.** The scripts were written and run during development before this review existed (to find out whether the puzzles could be made and proved at all). That broke the plan's order. To repair it, the files below were frozen, their SHA-256 recorded, and the whole chain was run again from these exact versions after the review (16 Dec 2026, 09:25-09:26 container time). The book files in `build/out/` come from that run. Any later change to a script means a new hash table and a new review line here. Change log: postcheck.py gained a margin check after the first freeze (hash updated; re-run; CITO and CSO re-read the added lines, which only render pages and measure ink), and layout.py made shadow choices 12% smaller after that check found one page with ink 0.42 in from the edge (hash updated; whole chain re-run; all checks pass). G5 fixes, 16 Dec 2026 (done by Claude Duet acting as lantern-play-book-designer): puzzles.py, layout.py, test_all.py and postcheck.py changed for the three HQ Chief Book Designer G5 conditions (dot numbers 11.5 pt; last number shares dot 1 so no closing line is drawn; answer-key drawings kept clear of their labels) plus new checks and broken-puzzle tests for each. Hashes in the table updated. Re-scan of all .py files: no network, eval/exec, shell, pickle, environment or secrets; imports unchanged; one added poppler call (`pdftotext` on each dot page, fixed argument list, no shell). Whole chain re-run; all checks pass. CITO/CSO re-read of the changed lines: open (status.md).

### What runs, and what it touches

| File | SHA-256 (first 16) | Reads | Writes | Runs other programs |
|---|---|---|---|---|
| spec.py | c565d9cbc83e57ed | nothing | nothing | no |
| icons.py | f4e60e584d8480ca | nothing | nothing | no |
| render.py | d8f1a5ea3616f84d | nothing | nothing (memory only) | no |
| puzzles.py | bb666b476642d7b3 | blocklist.txt | nothing | no |
| blocklist.py | 5251179e07edffaf | blocklist.txt | nothing | no |
| blocklist.txt | 5544e3227d30ee34 | data (88 words) | | |
| check_draft.py | 37d56a285fb8eac6 | manuscript/manuscript-v1-chatgpt.md | prints; saved to data/check-draft-output.txt | no |
| generate.py | fbd78a663f7f17e2 | spec | data/puzzles.json, data/verify-report.txt | no |
| test_all.py | d9ac76af4861b3f3 | data/puzzles.json | prints only | no |
| layout.py | 8e5e315a7ec28831 | data/puzzles.json, fonts/ | out/*.pdf, data/layout-manifest.json | no |
| postcheck.py | ead8fb7b4d9723f7 | out/*.pdf, data/*, manuscript/manuscript-v2.md | data/postcheck-report.txt, out/contact-sheet.png; temporary page images in a system temp folder, deleted at the end | yes: `pdftoppm`, `pdffonts`, `pdfimages`, `pdftotext` (poppler), called with a fixed argument list, no shell |

Full hashes: `sha256sum build/*.py build/blocklist.txt` (run 16 Dec 2026, output kept in this review's history; first 16 characters above).

### Scans run on all .py files (grep, 16 Dec 2026)
- Network modules or calls (socket, urllib, http, requests, ftplib, smtplib, urlopen, webbrowser): **none**.
- `eval`, `exec`, `os.system`, `shell=True`, `pickle`, dynamic `__import__`: **none** (one dynamic import in postcheck.py was replaced with a plain import before the freeze).
- Environment variables, tokens, passwords, keys, secrets: **none**.
- Personal data: none. The certificate prints a blank line for a first name; the book collects nothing.

### Libraries and outside files
- Python libraries already in the container: reportlab 5.0.1, Pillow 13.0.0, numpy 2.5.3, pypdf 6.17.0. **Nothing was installed** for this book.
- Fonts brought in from the internet (the only download): Alegreya and Alegreya Sans, SIL Open Font License 1.1, fetched from github.com/google/fonts (the official Google Fonts repository) on 16 Dec 2026, licence texts kept beside them. They are data files read by reportlab, not code.

| Font file | SHA-256 |
|---|---|
| Alegreya-VF.ttf (variable; reportlab uses its default Regular) | ba5564634b93a8f8ba57b48cd4f1ae7417d2b4656fbac779028679b00de3cf12 |
| AlegreyaSans-Regular.ttf | 8fab634196007afca839f1e5a6fb300976daff55d8528b590ef032f01b14ea10 |
| AlegreyaSans-Medium.ttf | 4b89fe7804fd1485ec2757795a53ffdb66e1206dd56f844c2d72b3c944815b43 |
| AlegreyaSans-Bold.ttf | a3055a1893759bdbd7504bb22abc583769e7974c49353176eac0b03792c9fb8e |
| AlegreyaSC-Medium.ttf | fa896222115cc9a41c0695a3ee6feafbaba97932e9bb6240520b3feeb560ea2c |

### Quality evidence
- `test_all.py`: re-checks all 90 answer-bearing puzzles and proves each checker catches a deliberately broken puzzle (9 cases). PASS.
- `postcheck.py`: checks the finished PDF, including mazes and spot-the-difference read back from rendered pixels. PASS. It caught one real puzzle fault during development (see `reviews/puzzle-check-2026-12-16.md` Part C).

### Points for the reviewers
1. House location: the IT Expert role file says title scripts go in `tools/`; the coordinator's brief for this book says `build/`. They are in `build/`.
2. Size in git: the interior PDF is 3.7 MB and the contact sheet 0.35 MB, both under `build/out/` as the brief requires. The fonts are 1.6 MB.
3. The joint verdict belongs in `hq/security/tool-reviews.md`; workers may not edit hq/, so it is queued in `hq-lessons-pending.md`.

## Part 2. HQ Chief IT Officer review
(done by Claude Duet acting as hq-chief-it-officer)

Read: every file in the table above, the README and the run outputs.
- Offline: yes. No network, account or secret use found in the code, and the scans above agree with my own reading.
- Runs in the repo: yes, from `build/` with relative paths only (`HERE`), writing only to `build/data/`, `build/out/` and a temp folder it deletes.
- Reproducible: fixed seed 20261216; a second run from scratch produced the same 100 puzzles and all checks passed.
- Environment record: cloud container, Python 3 with the four libraries above and poppler. Mr P's Mac would need the same; not tested there.
- Checker quality: good. The negative tests in `test_all.py` are the right standard for any company puzzle generator.

Conditions:
1. Record the frozen hashes again whenever a script changes, before the next build that goes to KDP.
2. Move to `tools/` only if HQ makes that a rule; not needed for this title.
3. Add this review to `hq/security/tool-reviews.md` (queued in hq-lessons-pending.md).

**Verdict: APPROVED WITH CONDITIONS** (conditions 1-3; none blocks the build).

## Part 3. HQ Chief Security Officer review
(done by Claude Duet acting as hq-chief-security-officer)

Threat model: a script that reaches the network, leaks data, runs untrusted code, or writes outside its folder; untrusted input (the ChatGPT draft, downloaded fonts) steering a script.
- Untrusted input: the ChatGPT draft is only parsed as text by `check_draft.py` (regular expressions, no execution); nothing in it changes what the code does. The book's words come from `spec.py`, written by the Writer, not read from the draft at build time. Good.
- Downloaded fonts: from the official Google Fonts repository, under OFL, hashes recorded. Font files are parsed by reportlab; that is ordinary, accepted risk.
- Subprocess use: four poppler tools with fixed arguments, no shell, local files only. Acceptable.
- Least privilege: no accounts, no keys, no personal data; the certificate collects nothing.
- Order: the scripts ran before approval. Impact here was nil (offline, local files), but the rule exists so that code is read before it runs on real work. Recorded as a lesson for the IT Expert, not a block.

Conditions:
1. Same as CITO 1 (hash table on any change).
2. If ChatGPT output is ever read by a script at build time, that script needs a new review (ChatGPT is still not vetted by CSO/CIO; open item).

**Verdict: APPROVED WITH CONDITIONS.**
