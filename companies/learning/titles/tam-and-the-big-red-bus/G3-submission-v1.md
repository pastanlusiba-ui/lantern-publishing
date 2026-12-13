```
gate: G3 Manuscript
title: Tam and the Big Red Bus: Six Stories to Sound Out (Lantern First Readers, Stage 1)
company: Acacia Lantern Learning
submitted by: lantern-learning-writer
date: 2026-12-13
first approver: lantern-learning-subject-expert, then lantern-learning-head-of-operations (APPROVED FOR HQ), then HQ Chief Writer + Chief Subject Expert
what is submitted:
  - companies/learning/titles/tam-and-the-big-red-bus/manuscript/manuscript-v1.md (six stories, page breaks, art notes, beat sheet, "Read it again" pages, sound chart text, checker output, read-aloud notes)
  - companies/learning/titles/tam-and-the-big-red-bus/manuscript/story1.txt ... story6.txt (checked text, one sentence per line)
  - companies/learning/titles/tam-and-the-big-red-bus/ai-log.md (new; AI use, kept lines, draft disclosure line)
checked against: hq/policies/house-rules.md; hq/policies/child-safety.md; hq/policies/ai-and-rights.md; hq/standards/2026-12-13-voice-lanes.md (sections 2, 3, 4.7 and the section 5 checklist); concept.md word-list rules 1-7; tools/decodable_check.py. No learning- or group- skills exist yet for this gate.
open issues: see numbered list below
```

## Early submission
The plan dates G3 for Fri 8 Jan 2027, after G1, the script review by the Chief IT Officer and Chief Security Officer, and Mr P's AI-authorship decision. None of those has happened yet. This is submitted early at Mr P's request (draft the first books now). The Subject Expert may hold it until they land.

## Decodability: checker output on the final text
```
Story 1: 45 words, 15 different   RESULT: PASS (now read it aloud)
Story 2: 68 words, 23 different   RESULT: PASS (now read it aloud)
Story 3: 74 words, 25 different   RESULT: PASS (now read it aloud)
Story 4: 74 words, 29 different   RESULT: PASS (now read it aloud)
Story 5: 65 words, 27 different   RESULT: PASS (now read it aloud)
Story 6: 86 words, 35 different   RESULT: PASS (now read it aloud)
```
All within 30-90 words (counts include the title line). No WARN lines. One FAIL during drafting ("of" in story 5), fixed.

## Section 2.6 step 1: blacklist grep
Run on all six story texts. **No hits.** No em dashes.

## Section 2.6 step 2: sentence shape
Story text only, titles and page markers stripped:
`123 sentences | mean 3.2 | stdev 1.5 | longest 6`
Lane target: 2-6 words per sentence. Met; the longest is 6. Learning is exempt from the stdev rule (sameness is deliberate). Three sentences were cut to get under 6 (see read-aloud notes in the manuscript).
Exclamation marks: 43, almost all sound effects or shouted dialogue; at most one other per page.

## Read-aloud record
Who: lantern-learning-writer (AI agent), silent read at reading-aloud pace, 2026-12-13. Not timed and not a real voice. Changes made: three over-long sentences split or trimmed; "Ken has a hen on his cap!" became "Ken has a hen hat!". The concept requires the Subject Expert to read every story aloud; that has not happened.

## Lane checks (4.7) I have done myself
- Third person, present tense throughout.
- Each story repeats a frame two or three times and turns on page 6; the last line of each is a joke or turn, never a lesson: "Nan taps a pan!", "And Tam sits in the pot.", "Peg is on top!", "No! A hen!", "Peg sits on Dad!", "Peg runs the bus!"
- Peg is the running gag in all six (in the art only for stories 1-2).
- No "said"; dialogue in quotation marks.
- Edition-neutral: no mum/mom, no UK/US splits, no bath-vowel words.
- Safety: Tam always with a grown-up outside; boards the bus at a stop and sits with Nan; no oven or hot surface near Peg in story 4; Peg never hurt; the cat in story 2 is cross, not frightening.

## Open issues
1. **No person has read the stories aloud.** The concept and lane require the Subject Expert to read every story aloud and check meaning and rhythm. My read is silent and AI. A human phonics or dyslexia specialist read-through is already on the cost list (plan, cost request 3): **a cost request for Mr P**, not arranged.
2. **Words the checker cannot judge** (detail in the manuscript read-aloud notes): "Bip" (made-up horn sound); "Tip" as both a sound effect (story 1) and a verb (story 2); final s as /z/ in is, his, has and plurals; "can not" as two words; "runs the bus" meaning "drives"; "mad" meaning cross; "nuts" (nut-free schools).
3. **Peg cannot be named in stories 1-2**, and "hen" cannot be used until story 4 (e and h are taught later). Peg is a wordless art gag there. The concept says she is the running gag in every story, so the Subject Expert should confirm this is acceptable.
4. **Story 5 ending changed from the concept outline.** The outline had Tam riding on Dad's back at the end; I gave the ride to Peg, hidden in the art from page 1, so the turn lands on the running gag. Subject Expert to accept or return.
5. **"into" and "go" barely used.** "go" appears once (story 5); "into" is taught in the table but used in no story. Either drop "into" from the Stage 1 tricky-word list or I add it in v2.
6. **Child-facing text outside the stories is not decodable**: the "Read it again" heading and labels ("Words to sound out", "Ask your reader"), the sound chart heading and the grown-ups' notes. The questions are for the grown-up, but the Book Designer must set grown-up text so it is clearly not for the child to read, or the headings must be reworded with the checker.
7. **Safety of the bus scenes** for the Subject Expert to judge: Peg sits on Ken's cap while he drives (story 6, pages 4-5). The art notes keep Ken's hands on the wheel and the bus slow; the horn joke happens parked. If this reads as a distracted driver, Peg can land on an empty seat instead (I would need to rewrite pages 4-5).
8. **Checker not yet approved.** The script review by the Chief IT Officer and Chief Security Officer (planned 18 Dec) has not happened. All PASS results rest on an unreviewed script.
9. **Sources in the sound chart** (Letters and Sounds Phase 2 order; Open Government Licence) are still `[TO VERIFY]` from the concept (G1 open issue). The chart names sounds only, no programme.
10. **AI disclosure.** No person wrote or edited the text, so under KDP's rules it must be disclosed as AI-generated (draft line in `ai-log.md`). Mr P has not decided which parts a person must create (concept AI-use plan). No ChatGPT was used, so there is no `drafts/v0-chatgpt.md`; the section 5A checklist item for it does not apply.
11. **Culture.** The art notes name sukuma wiki, groundnuts, an acacia and a painted bus with no words; clothing is left to the Illustrator and the concept's cultural notes. The Kenyan cultural reader in the plan (cost request 1, for Mr P) checks art at G4/G5, not this text.
12. **Lines kept from the concept samples.** Seven short lines in story 6 and six in story 1 match the Subject Expert's concept samples word for word (listed in `ai-log.md`). That was on purpose for the lane's model device, but the Subject Expert should say if they want them rewritten.

---

## Review: Subject Expert
```
reviewer: lantern-learning-subject-expert
date: 2026-12-13
verdict: RETURNED
changes required (detail, quoted lines and checked fixes in reviews/G3-subject-expert-v1.md):
  1. Story 1 p5: add "Dad is mad!" so Tam's revenge lands before the page-6 turn.
  2. One sentence per line: split "Tam naps. Dad naps." (s1), "A bun. A bun. A bun." (s4), "Ken taps. Bip! Bip!" / "Peg pecks. Bip! Bip! Bip!" (s6).
  3. Story 1 p6 art note: Peg cannot be "the only one still asleep"; make her awake.
  4. Story 2 p3 art note: no X on the map (a letter); use a dotted path to a star.
  5. Story 5: move "And Peg the hen?" to the end of p5 so the answer lands on the page turn.
  6. Story 3 p4-6: cap must fall off in the art so "Dad gets the cap" makes sense.
  7. Story 6 p4-5: hen hat only while parked; p5 becomes "Ken pops Peg into his cap. / Tam and Nan sit. / The bus huffs up the hill." (uses "into"; no hen on a driving driver).
  8. Story 6 art: guard against the "chickens on the bus" cliché (modern bus, all seated, no crowding or other animals); add it and the kitchen hen to the Kenyan reader's brief.
  9. Grown-up text: heading "For grown-ups: Read it again", grown-up styling, mark "bip" as a sound word, add the /z/ note, "puffed" becomes "huffing and puffing", add "into" to the story 6 list.
  10. Keep .md and .txt identical; re-run the checker (stories and word lists) and the sentence count; paste output in v2.
  11. Log v2 in ai-log.md.
reason: All six stories decode (re-run PASS) and each has a real joke and turn, but story 1's revenge beat is missing, story 6 shows a hen on a driver's head while he drives, and several art-note and layout errors need fixing. Rulings on all 12 open issues are in the review. A human read-aloud is still needed before G5 (cost for Mr P).
```
