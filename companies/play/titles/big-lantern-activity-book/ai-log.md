# AI log: The Big Lantern Activity Book

Per `hq/policies/ai-and-rights.md`. One row per AI output kept, and what a person changed. Newest at the bottom.

**Plain summary (16 Dec 2026): every word, puzzle and picture in this book so far was made by AI tools or by scripts that an AI agent wrote. No person has written, drawn, edited or checked any of it yet. Creation policy (Mr P, 15 Dec 2026): all parts AI-created and Mr P reviews everything. KDP disclosure: AI-generated text and images.**

| Date | Part | Tool / who | What it produced | What a person changed |
|---|---|---|---|---|
| 2026-12-13 | `drafts/chatgpt-transcript.md`, `manuscript/manuscript-v1-chatgpt.md` | ChatGPT (OpenAI), Mr P's ChatGPT Plus, chat linked in the files | 100-activity plan, instructions, Glim hints, word lists, answers, front pages, self-critique | none |
| 2026-12-16 | Check of the ChatGPT draft: `build/check_draft.py`, `build/data/check-draft-output.txt`, `reviews/puzzle-check-2026-12-16.md` Part A | Claude (Claude Duet acting as lantern-play-subject-expert; script by lantern-play-it-expert) | independent check by script: totals, instruction length, hints, pattern answers, count and difference limits, word banks, blocklist. Found 6 counts over limit, all 10 spot counts and 6 shadow counts off-concept, FISH inside STARFISH, and a false "How we made this book" | none |
| 2026-12-16 | `research/g1-brief-v1.md` word list | Claude (lantern-play-subject-expert) | Seaside FISH replaced by ROCK | none |
| 2026-12-16 | Scripts in `build/` (spec, icons, render, puzzles, blocklist, generate, layout, postcheck, test_all) | Claude (lantern-play-it-expert) | code that makes and checks every puzzle and the PDF | none |
| 2026-12-16 | All interior art: about 96 line-art pictures and Glim, drawn as vector shapes in `build/icons.py` | Claude (lantern-play-illustrator), code-drawn | original simple line art; Glim is an original firefly, not based on any character | none. Counts as AI-generated art for disclosure |
| 2026-12-16 | All 100 puzzles and the answer key (`build/data/puzzles.json`) | scripts above, seed 20261216 | mazes, word grids, sudoku, scenes, dots; each proved by its checker | none |
| 2026-12-16 | `manuscript/manuscript-v2.md` | Claude (lantern-play-writer) | ChatGPT text kept almost word for word; 12 fixes listed at its end (instructions for trace and dots pages, How to use, honest How we made this book, copyright page, certificate) | none |
| 2026-12-16 | `build/out/Big-Lantern-Activity-Book_Paperback-Interior_KDP.pdf` (120 pp) and `build/out/contact-sheet.png` | `build/layout.py` (Claude, lantern-play-book-designer) | interior layout with Alegreya fonts (SIL OFL, from github.com/google/fonts) | none |
| 2026-12-16 | G5 fixes: rebuilt interior PDF, contact sheet, `design/g5-fix-renders/` | `build/puzzles.py`, `build/layout.py`, `build/test_all.py`, `build/postcheck.py` changed by Claude (lantern-play-book-designer) | dot numbers 11.5 pt, closing line removed (last number shares dot 1), answer-key labels clear; new checks | none |
| 2026-12-16 | `chatgpt-tasks.md`, `art/prompts/chatgpt-image-prompts.md` | Claude (lantern-play-writer, lantern-play-illustrator) | prompts only; nothing sent to ChatGPT | none |

## Which ChatGPT words are in the book
Kept word for word from the ChatGPT draft (compared by script on 16 Dec 2026): 87 of 100 instructions (13 changed: 10 difference counts, 2 finish-the-picture lines for trace and dots pages, 1 shadow animal), all 10 stop openers, all 10 Glim hints, and most of "How to use this book" (two lines changed). Not kept: the draft's "How we made this book" (rewritten by the Writer to be true). Added by Claude: copyright page, certificate, blank-back line, page labels.

## 2026-12-16 Task 4, back-cover text (done by Claude Duet acting as lantern-play-writer)
- Asked in Mr P's ChatGPT in a new chat used only for this book. Both versions saved word for word in drafts/back-cover-chatgpt.md. Checked myself: 75 and 72 words, UK spelling, no banned claims, every fact matches manuscript v2. Changed "4–8" to "4 to 8" and "answers included" to "answers at the back". Version 2 chosen for the cover wrap. Tasks 1 to 3 (page polish) skipped: manuscript v2 already has checked text on those pages and the interior is built and approved at G5.

## COVER-FRONT v1 — checked 2026-12-16 (done by Claude Duet acting as lantern-play-illustrator)
- 1024 x 1536. Glim and all ten places present in a winding path; palette within brief; top 30% plain for the title; no text, people, penguins or faces on moon or stars. PASS on content.
- FAIL: Glim shows five legs, not six (ChatGPT also flagged this). FAIL: path and bottom vignettes run to about 2% of the width from the left and right edges; the brief asks 150 px of 2550 (about 6%).
- Verdict: RETURN. Fix sent (six legs; group shrunk to at least 7% from each side). v1 downloaded as activity-COVER-FRONT-v1.png for reference only.

## COVER-FRONT v2 — checked 2026-12-16 (done by Claude Duet acting as lantern-play-illustrator)
- Measured by script on the full image: ink starts 13.5% from the left, 13.3% from the right, 28.6% from the top (Glim's antenna tips) and ends 16.4% from the bottom. Side and bottom margins PASS; the top calm area is 28.6% against a 30% ask, enough for the title block (checked at layout).
- Glim: six legs, round head, dot eyes, closed smile, ball-tip antennae, two oval wings, yellow glowing tail with straight glow lines. All ten places present, same order. No text, people, penguins or faces. Background sampled #FBF3EB (brief #FBF6EC); the canvas will be extended to 8.5 x 11 with the sampled colour.
- Verdict: KEEP. Downloaded as activity-COVER-FRONT-v2.png. Activity art slot now free.

## 2026-12-16 COVER-BACK v1 check (done by Claude Duet acting as lantern-play-illustrator)
- Glim matches the front cover: white head, blue, rust and yellow body segments, two wings, glow rays; six legs counted (five down and one raised to wave).
- Ink bounds: left 55.7%, right margin 12.1%, top 11.5%, bottom 72% empty. Lower-right barcode area (14% x 27%) empty. Background #FCF5EB against the front's #FBF3EB: same within two levels, fine for the wrap.
- Dotted trail runs left from Glim, as briefed.
- Verdict: KEEP. Downloaded as activity-COVER-BACK-v1.png. Next: wrap cover build once the files are in Drive; spine width still needs the live KDP calculator.

## 2026-12-16 KDP listing text check (done by Claude Duet acting as lantern-play-marketer)
- ChatGPT drafted subtitles, description, 7 keywords, 2 browse paths, 4 social posts and a teachers' note. Checked against manuscript-v2 (all ten stops and every puzzle kind match) and budget-v1 (8.5 x 11, 120 pp, black ink). Two keywords changed (geography to habitat; travel to answer key) because they overclaimed. Result in kdp-metadata.md. KEEP with those changes.

## 2026-12-17 House art rules audit (done by Claude Duet acting as lantern-stories-illustrator)
- Checked all 3 images in the Activity chat: Glim the firefly (two antennae, not horns) and the map animals. No people, no piercings, no horns. PASS, nothing to redo.

- 2026-12-18 cover wrap (done by Claude Duet acting as lantern-play-book-designer). No new ChatGPT output. Kept COVER-FRONT-v2 and COVER-BACK-v1 downloaded from Mr P's Drive folder "New Images batch" (unchanged) and checked again against Mr P's 17 Dec art rules: no people, no horns, PASS. Back text is the Writer's chosen version from drafts/back-cover-chatgpt.md, word for word.
