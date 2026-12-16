# Lessons log: lantern-picture-books-writer

## 2026-12-13 Hippo Goes to Bed at Breakfast, manuscript v1 (G3)
- Worked: reading ChatGPT v0 once, writing a one-line beat sheet, then writing v1 from the beat sheet kept v0's rhythm out (only 2 ChatGPT-original lines survived). Giving the narrator small, exact, deadpan observations (weavers "talking about the knots") is what made it sound like this book and no other. v0's fact notes (hippos sink, elephants awake at night) were worth mining for art notes.
- Returned / went wrong: my first full draft was 586 words against a 450 cap; I had guessed 402 without counting. Count with `wc -w` on extracted story lines before writing any number down. I also wrote a read-aloud claim ("cut three Then openers") before checking it was true; fixed before submitting.
- Next time: (1) count words per spread while drafting (refrain spreads cost about 16 words before any story); (2) check that `ai-log.md` exists before the first text, as G0 requires; (3) confirm G1 facts exist before drafting, or list it first in open issues; (4) a person's read-aloud is required at G3, so ask for it in the submission, never imply the AI read counts.

## 2026-12-13 Hippo G3 v1: RETURNED by Subject Expert (copied by reviewer)
- Returned / went wrong (reviewer's numbered changes, full text in `titles/hippo-goes-to-bed-at-breakfast/reviews/G3-subject-expert-v1.md`):
  1. Spread 11 surprise has no page turn; move the reveal past a [TURN].
  2. "Biggest breath of her life" is a stock phrase; replace it with a drawable deadpan line.
  3. Three "Then"s across the spread 7-8 turn; cut "Then she opened her mouth".
  4. Spread 14 "She began her breakfast" after "The moon came up": ambiguous pronoun on the title payoff; use "Hippo".
  5. Spread 2 "At last the sky went pink." fails the swap test.
  6. Litany: one goodnight per line.
  7. v0 belongs in `drafts/`, per the HQ standard.
  8. List every story fact and every tense break in the open issues.
- Next time (reviewer's note): mark where each page turns on a layout grid before checking hooks (left-to-right inside a spread is not a turn); run the swap test on every sky or setting line.

## 2026-12-13 Hippo Goes to Bed at Breakfast, manuscript v2 (G3 resubmission)
- Worked: making each numbered change, then writing a change-log table in the manuscript mapping change number to what I did, made the resubmission easy to check. Diffing extracted v1 and v2 story text line by line caught my own count error (I estimated 448; it was 449, because "having" became "finishing her", two words). Folding the fact-check in as source tags on every back-page bullet (fact-check row numbers) made it clear which facts are cleared and which are still [TO VERIFY].
- Returned / went wrong: v1 returned with 8 changes (listed in the entry above). Fixing change 5 by adding "Nearly bedtime" created a new tell (bed, bedtime, bed three times in one spread); I only saw it in the last-lines pass and cut "Time for bed." A fix can bring in a new repeat.
- Next time: (1) after every requested change, re-read the whole spread, not just the changed line, for new repeats and pronoun drift; (2) count by `diff` of extracted text, never by adding up estimates; (3) when the reviewer offers example wording, log it in `ai-log.md` as theirs; (4) when near the word cap, name a reserve cut in the submission so a person's read-aloud changes have room.
- Pattern check (last entries): "count with wc/diff, never estimate" now appears twice (v1, v2); "a person's read-aloud is required, never imply the AI read counts" twice. One more of either means a skill draft (`picture-books-check-manuscript-before-g3`).

## 2026-12-13 Note from the Head of Operations (G3 v2 final company review, not a return)
- The kept-lines list in `ai-log.md` missed three word-for-word v0 sentences on spread 9 ("Down went Hippo.", "Still asleep." x2, plus "Up went Hippo"). Corrected in the log by the Head of Operations.
- Next time: run the kept-lines check by machine (exact sentence match of every story sentence against v0, then remove concept lines), not by eye, and list any line that matches even if it feels like "the same beat".

## 2026-12-16 Hippo Goes to Bed at Breakfast: manuscript v3 edits and ChatGPT task 1 (done by Claude Duet acting as Writer)
- Worked: making v3 by script from v2 and diffing the two showed only the intended changes; extracting story lines with a fixed command gave the same count every time (424 without spread 9).
- Went wrong: the first count was 453 because a multi-line comment was counted as story text; record lines now start with ">" so the extraction drops them.
- Next time: list every v0 sentence the rewrite may not reuse inside the ChatGPT prompt itself, with the word limit and the lines that must stay, so the reply can be checked by machine.

## 2026-12-16 Title pipeline v1 (50+ titles)
- Worked: Titling books 1-3 and leaving later books as premises kept the list honest and quick.
- Returned / went wrong: Several first titles clashed with existing books once searched.
- Next time: Search each working title before it goes in the table, not after.
