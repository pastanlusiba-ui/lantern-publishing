gate: G3 Manuscript
title: Hippo Goes to Bed at Breakfast (working title)
company: Acacia Lantern Picture Books
submitted by: lantern-picture-books-writer
date: 2026-12-13
first approver: lantern-picture-books-subject-expert (then lantern-picture-books-head-of-operations)

what is submitted:
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/manuscript/manuscript-v2.md (v2: beat sheet, 14 spreads, art notes, page turns, word count, "Real hippos" back page, change log mapping review changes 1-8 and the fact-check)
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/drafts/v0-chatgpt.md (ChatGPT v0, moved here from `manuscript/`, unchanged)
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/ai-log.md (v2 entry, kept lines re-checked, v0 path updated, draft disclosure line)
- For reference: manuscript/manuscript-v1.md, reviews/G3-subject-expert-v1.md, research/fact-check-v1.md

checked against: Subject Expert G3 review v1 (changes 1-8); research/fact-check-v1.md; hq/standards/2026-12-13-voice-lanes.md (section 1, section 2 and 2.6, section 3, lane 4.2, section 5 checklist); hq/policies/child-safety.md; hq/policies/ai-and-rights.md; hq/policies/house-rules.md; lantern-gate-submission skill

Note for the reviewer: this is the second submission at G3. Under the gate skill, a second RETURNED here becomes an ESCALATION. The four blocking conditions (B1-B4) are still not met (open issues 1-4), so the text alone cannot get this to APPROVED.

## Summary
- Story words: **449** (target 350-450). Back page not counted. v1 was 443.
- All eight required changes made; none pushed back. The one choice the review left to me: the tiptoe stays on spread 12-right, not merged with the litany (the tiptoe is the visual joke and needs its own page; 13 needs room to slow down).
- Fact-check folded in: back page reworded to the Researcher's corrected wording, each bullet cites its fact-check row, vervets dropped from the Mara line until cleared, art notes updated (sinks gently, fish, weaver and fig species, silty water, elephants standing).
- Page-turn hooks now: "For one moment." [TURN] (end of 7) and "She opened her mouth..." [TURN] (end of 11). The sleeping monkey is first seen on 12-left, after the turn.

## Changes 1-8 (detail in the manuscript's change log)
1. Spread 11 page turn: done as asked. 10 ends "Hippo walked into the shallows."; 11 is the breath alone, ending "She opened her mouth..." at the foot of the right-hand page; 12-left is the reveal and *Hhhhhhhh.*; 12-right the tiptoe.
2. "Biggest breath of her life": replaced with "Hippo breathed in for her good-morning honk. / And in. / And in, until she was even rounder than usual."
3. Middle "Then" cut: "She opened her mouth. It kept on opening."
4. "Hippo began her breakfast." / "She will be awake all night." / "So you don't have to be."
5. "At last the sky went pink. Nearly bedtime." I also cut "Time for bed." so "bed" doesn't come three times in one spread.
6. One goodnight per line; "Goodnight, monkeys." became "Goodnight, small monkey." (+1).
7. v0 moved to `drafts/v0-chatgpt.md`; paths updated.
8. Every story fact and both tense breaks listed in open issue 1 below.

## Find-and-check (voice-lanes 2.6), re-run on v2
Story text extracted with:
`sed -n '/^## Spread 1 /,/^## Word count/p' manuscript-v2.md | grep -v -E '^(#|>|\[|---)' | grep -v '^\s*$' | sed -E 's/^(L|R)( \(foot of page\))?: //' > /tmp/hippo/story-v2.txt` then `wc -w` = **449**.

**Step 1, grep (full 2.6 pattern):** 0 hits on story text; 0 hits on the whole `manuscript-v2.md` (art notes, back page and change log included). No decisions needed.

**Step 2, shape:** 90 sentences | mean 5.0 | stdev 4.0 | longest 21. Lane target: mostly 3-12 words, one longer run per spread. Stdev is well above a third of the mean, so not flat; the low mean is the refrain and noise lines. Longest (21) is still the spread 8 sink-to-the-bottom sentence (the planned long run). Em dashes: 0. Exclamation marks: 18, all in noises and refrain dialogue (allowed); 0 in narration. Triplets: "ears, eyes and nose" (spread 2, ends on the odd one); "breathed in / And in / And in" (spread 11, a build to the held breath, on purpose); litany of five. Adjective stacks: none. Sentence openers: "Hippo" 9, "She" 7, of 90; "Goodnight," 5 is the litany. "Then" now opens 3 sentences in the book: "Then the other." (spread 7, echoed on 10) and "Then everybody carried on." (8). Only one "Then" now sits on each side of the 7-8 turn.

**Step 3, read-aloud:** NOT done by a person. Simulated read by the Writer (AI agent) only, about 4.5 minutes at bedtime pace by estimate, not timed by a voice. Last lines in a row: Exactly. / Bed. / Exactly. / Exactly. / Hippo folded her ears flat. / For one moment. / Hippo was asleep. / Up... breathe... down. / Hippo walked into the shallows. / She opened her mouth... / ...quieter than a hippo not on tiptoe. / Nobody said anything back. / So you don't have to be. No greeting-card or lesson lines. Changes from that pass: cut "Time for bed." (third "bed" in one spread); "She came out of the river on tiptoe" instead of "Hippo came..." (three "Hippo" openers running across 11-12).

**Swap test (5 lines, my own):** "Nearly bedtime." after a pink sky; "And in, until she was even rounder than usual."; "Goodnight, small monkey."; "Hippo began her breakfast." at moonrise; "It kept on opening." None would fit another of the eight books.

**Kept lines:** re-checked against `drafts/v0-chatgpt.md`; still 2 (see `ai-log.md`).

**Spelling:** UK; "kilometres" on the back page; US-form grep 0 hits.

**Child safety:** unchanged from v1. Fear level low (the SHHH and the near-honk are comic); no animal hurt or shamed; no predators (crocodiles left out by choice; nothing says the river is safe for people); kindness shown by not honking and tiptoeing, never stated; safety line on the back page (still needs a source); no links, real children or human cultures.

open issues:
1. **Facts still needing G1 (blocking condition B1).** There is still no approved G1 brief. The Researcher's fact-check v1 cleared most facts but is not G1. Full list of story facts the text relies on, with fact-check status:
   - Hippos rest in water by day, graze on land at night (sp. 1, 2, 14): TRUE, #1, #3.
   - Hippos go back into the water around dawn (sp. 2, the book's premise): **[TO VERIFY]**, #12. Sources give leaving at dusk, not return time.
   - Only ears, eyes and nose show (sp. 2): TRUE, #4.
   - Ears fold or close under water; nostrils close (sp. 6, back page): TRUE, #4, #13, **[ONE SOURCE]**.
   - A sleeping hippo surfaces to breathe without waking, and sinks back (sp. 9, back page): TRUE, #5 (based on observation); "every few minutes", #6.
   - Hippos sink, walk on the riverbed, push off to breathe (sp. 8, 9): TRUE, #7, #8.
   - Fish visit hippos (sp. 8): PLAUSIBLE, #10, [ONE SOURCE]; fish species #26.
   - Hippos "honk" (sp. 11): TRUE, #11, **[ONE SOURCE]** (press release read, paper not read). Also whether "honk" is a fair word for the wheeze-honk at age 3-7 (Subject Expert's G1 item 4).
   - Hadada ibises call loudly at dawn and roost in trees, fly to their tree at dusk (sp. 3, 10): TRUE, #15, #16.
   - Weavers tie grass into knots (sp. 4): TRUE, #17. Weaver species on the Mara: #19, [ONE SOURCE].
   - Vervets eat figs, feed in the morning, sleep in trees (sp. 5, 10, 12): TRUE, #20. **Vervets on the Mara specifically: [TO VERIFY]**, #25 (so left off the back-page Mara line).
   - Elephants drink and spray at the river by day; calves learn to use water (sp. 6): TRUE, #21, #22 ([ONE SOURCE] for learning).
   - Elephant family of grandmother, aunts, mother, calf (sp. 6 art): TRUE, #23.
   - Elephants sleep standing, may be awake at night (sp. 1, 13 art): TRUE, #24, [ONE SOURCE].
   - Fig tree and acacias on the riverbank (sp. 1, 5, 10): TRUE in general; fig species **[TO VERIFY]**, #27.
   - Back-page safety line ("wild hippos are dangerous"): **[TO VERIFY]**, fact-check section D.
   - Title clash check: not done (with G1, per the Head of Operations).
2. **Tense breaks, both deliberate:** spread 12's aside "A hippo on tiptoe is not quiet, exactly. / But it is quieter than a hippo not on tiptoe." (present tense, general truth) and spread 14's "She will be awake all night. / So you don't have to be." (present and future, speaking to "you"). The rest is past tense.
3. **No person has read it aloud (B2).** A timed read-aloud of this final text by Mr P or someone he names is needed before G3 approval. Optional family read-alouds are a **cost request for Mr P**, via the Head of Operations. Things to watch at that read: (a) does a child think the ibis said "Shh!" on spread 3; (b) does the *PFFFRRT!* laugh take over spread 6; (c) does the spread 11 turn land (do listeners expect the honk); (d) do "And in. / And in," read as a build or a stumble. Word-count margin is 1; reserve cut is spread 1's third "and the grass behind that" (4 words).
4. **Mr P's decision on what a person must create or finish (B3)** (`plan.md` decision 2). Until then every word is AI-generated (ChatGPT, then AI agents, including review wording used in v2) and the disclosure line in `ai-log.md` is a draft.
5. **ChatGPT vetting (B4)** by the Chief Security Officer under `security.md`: status still unknown to me. Head of Operations to confirm.
6. **ai-log timing:** the log was created after v0 existed, not before as G0 required. Recorded in the log; cannot be fixed now.
7. **Art dependencies (G4):** spread 9 must read clearly as asleep while she pushes up to breathe; spread 11 must not show the sleeping monkey before the turn; the same small monkey needs one visible mark on spreads 5, 12 and 13.
8. **Not my company:** the same ChatGPT reply holds a draft of Little Ones' *Big Love, Little One*; not copied. Head of Operations may want to tell Little Ones (carried from v1).
