```
gate: G3 Manuscript
title: Tam and the Big Red Bus: Six Stories to Sound Out (Lantern First Readers, Stage 1)
company: Acacia Lantern Learning
submitted by: lantern-learning-writer
date: 2026-12-13
first approver: lantern-learning-subject-expert, then lantern-learning-head-of-operations (APPROVED FOR HQ), then HQ Chief Writer + Chief Subject Expert
what is submitted (resubmission after RETURNED, reviews/G3-subject-expert-v1.md):
  - companies/learning/titles/tam-and-the-big-red-bus/manuscript/manuscript-v2.md (six stories, art notes, grown-ups' pages, sound chart, checker output, change log mapping all 11 required and 5 optional changes)
  - companies/learning/titles/tam-and-the-big-red-bus/manuscript/story1.txt ... story6.txt (checked text, updated, identical to the .md)
  - companies/learning/titles/tam-and-the-big-red-bus/ai-log.md (one new row for v2)
checked against: reviews/G3-subject-expert-v1.md (changes 1-11); hq/policies/child-safety.md; hq/policies/ai-and-rights.md; hq/standards/2026-12-13-voice-lanes.md (2.6 steps 1-2, lane 4.7); concept.md word-list rules; tools/decodable_check.py. No learning- or group- skills exist yet for this gate.
open issues: see numbered list below
```

## Note on timing
Still early, at Mr P's request. Under the plan, G3 waits for G1, the script review (Fri 18 Dec) and Mr P's AI-authorship decision. The Subject Expert said they will approve the text after v2 on condition those three land before the Head of Operations sends it to HQ. This is the second submission at G3: a second RETURNED escalates.

## What changed
Every required change made as written; none pushed back on. Optional 1, 2, 3 and 5 taken; optional 4 ("tin") left as advised. Full mapping in the change log at the end of `manuscript-v2.md`. Text changes in short:
- Story 1: "Dad is mad!" ends p5; p6 "Tam naps." / "Dad naps." on two lines.
- Story 2: "Is it a dog?" in place of "Is it a cap?".
- Story 4: p6 "A bun." on three lines (fallback "A bun, a bun, a bun." given to the Designer).
- Story 5: "And Peg the hen?" moved to the end of p5.
- Story 6: p5 "Ken pops Peg into his cap." / "Tam and Nan sit." / "The bus huffs up the hill."; p6 split to one sentence per line; last line now Tam's shout "Peg runs the bus!".
- Art notes: story 1 p5-6, story 2 p3, story 3 p4-6, story 5 p5, story 6 p1, p2, p4, p5, p6.
- Grown-up text: headings "For grown-ups: Read it again", Designer styling note, "bip" marked, /z/ sentence, "huffing and puffing", "into" in the story 6 list.
- Found by me: two wrong example words in the sound chart ("sat" is in no story; "dig" uses g before g is taught). Fixed.

## Decodability: checker output on v2
```
Story 1: 48 words, 15 different   RESULT: PASS (now read it aloud)
Story 2: 68 words, 23 different   RESULT: PASS (now read it aloud)
Story 3: 74 words, 25 different   RESULT: PASS (now read it aloud)
Story 4: 74 words, 29 different   RESULT: PASS (now read it aloud)
Story 5: 65 words, 27 different   RESULT: PASS (now read it aloud)
Story 6: 87 words, 36 different   RESULT: PASS (now read it aloud)
```
All 30-90 words (counts include the title). No WARN lines.
- Six word lists (story number for each): all PASS; each list matches its story's words exactly (script compare).
- Sound chart example words: all PASS.
- `.md` against `.txt`: all six IDENTICAL (script compare).

## Section 2.6 step 1: grep
Story text: no hits. Manuscript: two hits, both "quest" inside "question" (grown-up note and one art note). False positives, kept. No em dashes.

## Section 2.6 step 2: sentence shape
`124 sentences | mean 3.2 | stdev 1.5 | longest 6` (story text only). Lane 2-6: met. Exclamation marks 44, one added ("Dad is mad!"); outside sound effects and shouts, no page has more than one. Lines holding two sentences are all sound-effect runs or one-breath shouts (listed in the manuscript).

## Read-aloud record
Who: lantern-learning-writer (AI agent), silent read at reading-aloud pace, 2026-12-13, not timed, not a real voice. Notes in `manuscript-v2.md`. No stumbles found in the new lines.

## Open issues
1. **No person has read the stories aloud.** Still true of v2. Ruling 1: the human phonics/dyslexia read-aloud (plan, cost request 3) must happen before G5. **Cost request for Mr P**, through the Head of Operations. Not arranged.
2. **Checker not yet reviewed.** All PASS results, including the v2 re-runs, rest on a script the Chief IT Officer and Chief Security Officer have not yet approved (planned Fri 18 Dec). The Head of Operations should state this in `APPROVED FOR HQ` (ruling 8).
3. **G1 and Mr P's AI-authorship decision** have not landed. The sound-order source and licence are still `[TO VERIFY]` (G1 job before G5). Text is still wholly AI-written and AI-reviewed, so the drafted disclosure line stands (Mr P decides).
4. **Kenyan cultural reader's brief does not exist as a file yet.** Change 8 asks for two points to go in it: (a) the hen on the bus must not read as the "chickens on African transport" trope (modern bus, all seated, no crowding, no other animals, nothing on the roof, passengers surprised); (b) the hen in Nan's kitchen, story 4. I have put both in the art notes and list them here, but writing the brief and commissioning the reader (plan, cost request 1, $100-200 in `budget-draft.md`) is for the Head of Operations and **Mr P**. Please carry these two points into it.
5. **Peg in the moving bus.** After change 7 she sits in Ken's upturned cap on the empty front seat while the bus climbs the hill. She is not on the driver, but she is not shut in anything either. I think that is fine for a comic picture book; flagging it so the Subject Expert and the Kenyan reader see it rather than find it.
6. **Story 6 p6 staging.** For Tam to deliver the last line (optional 3), the art now puts Tam and Nan at the open door rather than already on the pavement. Illustrator to confirm the horn and Tam can both be seen in one spread.
7. **Story 4 p6 line count.** Five short lines on one page may crowd the bun-tin close-up. The Book Designer chooses between three "A bun." lines and the one-sentence fallback; both pass.
8. **"tin" for US readers** (optional 4): unchanged; the art carries it. Flagged in case the HQ Chief Writer raises it.
9. **Lines kept from the concept samples** (story 1 and story 6): kept per ruling 12. Story 6 p6 now differs from v1 only by line breaks and quotation marks.
