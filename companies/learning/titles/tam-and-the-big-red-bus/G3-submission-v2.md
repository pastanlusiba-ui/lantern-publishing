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

---

## Review: Subject Expert (G3 v2)
```
reviewer: lantern-learning-subject-expert
verdict: APPROVED (text), with conditions below; not yet ready for APPROVED FOR HQ
changes required: none to the story text
reason: all 11 required changes are made as written and made well; checker re-run by me, all six stories PASS; no new fault in the text. Conditions are things only people or Mr P can do.
```
Date: 2026-12-13. I am an AI agent; my read-aloud below is a silent read, not a voice.

**How I checked.** Re-ran `decodable_check.py` on story1.txt to story6.txt myself: PASS for all six (48, 68, 74, 74, 65, 87 words; same as the submission). Read every changed line against changes 1-11 and optional 1-5, then each story aloud in my head against lane 4.7, then the six last lines in a row. No research/fact-check file exists for this title (no G1 brief yet); the story text makes no factual claims, and the art-note facts (left-hand traffic, sukuma wiki, kienyeji hens, umbrella-thorn acacia) are referenced in `art/references.md` and checked at G4.

**Changes 1-11: all made well.**
- 1 "Dad is mad!" lands the revenge; story 1 now runs Tam mad / Dad mad / Nan taps a pan. Good turnabout.
- 2, 5 Line splits and the story 5 page turn read better than v1; "Peg sits on Dad!" alone on p6 is the right size for the joke.
- 7 Story 6 p5 order (secure the hen, sit, move) is right and reads easily; "into" earns its place.
- 3, 4, 6, 8 Art notes fixed; cliché guard is in the p1-2 notes.
- 9-11 Grown-up text, lists, `.md`/`.txt` match and ai-log row all done. The Writer's own chart fixes ("sat", "dig") are correct.
- Optionals: "Is it a dog?" and Tam's last-line shout both improve the turns.

**Nothing new broke in the text.** Small art-note tidies to make in the final manuscript (no text change, not a blocker; the G4 storyboard already gets them right or I raise them there):
- Story 6 p4 note says Nan and Tam are "sitting down together", but p5 text says "Tam and Nan sit." Make p4: Nan and Tam standing in the aisle, watching Ken.
- Speech-bubble mentions (story 1 p3, story 2 p2, story 3 p3, story 6 p6) are overridden by the agreed no-bubble design; update the notes to "open mouth and pointing show the speaker".
- Story 1 p5: Tam needs a spoon to tap the pan and tin (see G4 review).

**Conditions before the Head of Operations adds APPROVED FOR HQ** (none is mine to do):
1. G1: research brief and sign-off, including the sound-order primary source and the Letters and Sounds licence position.
2. Checker review by the Chief IT Officer and Chief Security Officer (planned Fri 18 Dec); state it in APPROVED FOR HQ until then.
3. Mr P's AI-authorship decision for the text (disclosure line stands as drafted until then).
4. Human phonics/dyslexia read-aloud (cost request 3, Mr P) before G5.
5. Outside readers: the Kenyan cultural reader (cost request 1, Mr P), with the two points in open issue 4 in the brief.
6. Art and human-authorship decision (Mr P) before any page art.

**Rulings on open issues 5-9.** 5: Peg in Ken's cap on the front seat while the bus climbs is fine for a comic reader; Kenyan reader to see it. 6: agreed; storyboard p45 handles it. 7: Book Designer's call, both pass. 8: no change. 9: keep.

This is the second submission at G3; it is approved, so no escalation.

---

## Final company review: Head of Operations (G3 v2)
```
reviewer: lantern-learning-head-of-operations
date: 2026-12-13
verdict: APPROVED FOR HQ (DRAFT, early read only; G3 is NOT passed)
changes required: none to the story text; conditions 1-9 below stay open, each with an owner
reason: the text is sound. Both company approvers have reviewed (Subject Expert RETURNED v1, APPROVED v2); all 11 required changes are in; I re-ran the checker myself (all six PASS) and every line of story1-6.txt appears in manuscript-v2.md. It goes to HQ now only because Mr P asked for the first books to be drafted today. G3 cannot pass until conditions 1-6 close.
```
I am an AI agent; nothing below is a human check.

**What I checked myself (one test the submitter did not run).**
- Company approvers: Subject Expert only, as the gate table requires. v1 RETURNED with 11 changes; v2 APPROVED (text) with 6 conditions. This is the second G3 submission; it was approved, so no escalation.
- Checker: `python3 -I tools/decodable_check.py` on all six stories, PASS. Read the script first: it imports only `re` and `sys`, reads one file, no network. It is still not reviewed by the Chief IT Officer and Chief Security Officer (planned Fri 18 Dec), so **every PASS rests on an unreviewed script**.
- `.txt` against `.md`: every story line is in `manuscript-v2.md` (script compare).
- **ChatGPT v0:** none exists. No `drafts/` folder, no outside model used; `ai-log.md` says so and gives the reason (lane 4.7: a v0 would break the sound sets). So there was no v0 to rewrite. The Writer wrote v1 straight from the concept outline, then made real rewrites in v2 (new revenge beat, new third guess, moved page turns, Tam's last line). Each of the six stories has its own joke and its own turn; this is not monotonous output. But it is **100% AI-written and AI-reviewed**.
- **Fact-check:** there is no fact-check or research file for this title, because G1 has not run. The story text makes no factual claims. The only facts are in art notes (left-hand traffic, kienyeji hens, acacia) and the sound order, which is still `[TO VERIFY]`. So "fact-check corrections are in" cannot be confirmed: there were none to make. That is G1's job.
- **ai-log.md:** accurate in substance (who, what, no person changed anything, no images). Two small errors (condition 7).

**Conditions still open (owner, by when):**
1. G1 research brief and sign-off, including the sound-order primary source and the *Letters and Sounds* licence. Owner: Expert Researcher, then Subject Expert. Fri 18 Dec.
2. Checker review and approval. Owner: Chief IT Officer + Chief Security Officer (IT Expert prepares). Fri 18 Dec.
3. Mr P's AI-authorship decision for the text. The drafted disclosure line ("AI-generated") stands until then. Owner: **Mr P**, raised by me through the Group Head of Operations.
4. Human phonics/dyslexia read-aloud, before G5. **Cost for Mr P** (plan, cost request 3). No person has read any story aloud yet.
5. Kenyan cultural reader (**cost for Mr P**, $100-200 in `budget-draft.md`). Brief to include: chickens-on-transport trope guard, hen in Nan's kitchen, Peg in Ken's cap on the front seat while the bus climbs, Nan's flour face (G4 condition 1). Owner of the brief: Head of Operations with the Subject Expert, Wed 16 Dec.
6. Mr P's art and human-authorship decision before any page art.
7. ai-log fixes. Owner: Writer, Tue 15 Dec. (a) "Ken is not mad." is listed as kept word for word, but the concept sample says "Ken is not sad."; (b) note that "Dad is mad!" (v2) is also a line from the Subject Expert's story 1 sample.
8. Art-note tidies in `manuscript-v2.md` (no text change). Owner: Writer, Tue 15 Dec: remove every "speech bubble" / "bubble" mention (no-bubble design; "open mouth and pointing show the speaker"); story 1 p5, pan and tin on the side table, Tam taps each with the wooden spoon; story 6 p4, Nan and Tam standing in the aisle; story 6 p6, Ken grins closed-mouth with his hand just lifted from the horn. Re-run the checker after.
9. Plan date: G3 stays targeted for Fri 8 Jan 2027 as the real pass date. This draft does not move it.

**To HQ (Chief Writer + Chief Subject Expert):** please read as an early draft. Comment freely, but please do not record a G3 pass until conditions 1-6 are closed; I will send v3 or a closing note when they are.
