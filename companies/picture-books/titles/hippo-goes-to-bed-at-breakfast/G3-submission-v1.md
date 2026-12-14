gate: G3 Manuscript
title: Hippo Goes to Bed at Breakfast (working title)
company: Acacia Lantern Picture Books
submitted by: lantern-picture-books-writer
date: 2026-12-13
first approver: lantern-picture-books-subject-expert (then lantern-picture-books-head-of-operations)

what is submitted:
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/manuscript/manuscript-v1.md (v1: beat sheet, 14 spreads, art notes, page turns, word count, "Real hippos" back page)
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/manuscript/v0-chatgpt.md (ChatGPT v0, reply only, raw material)
- companies/picture-books/titles/hippo-goes-to-bed-at-breakfast/ai-log.md (sources, kept lines, draft disclosure line)

checked against: hq/standards/2026-12-13-voice-lanes.md (section 1 rewrite rule, section 2 blacklist and 2.6 find-and-check, section 3 UK spelling, lane 4.2, section 5 checklist); hq/policies/child-safety.md; hq/policies/ai-and-rights.md; hq/policies/house-rules.md; concept.md and plan.md; lantern-gate-submission skill

## Summary
- Story words: **443** (target 350-450). Back page not counted.
- Stance: third person, past, deadpan; Hippo's feelings never named. One deliberate break: last two lines speak to "you" in present tense (concept's ending).
- Refrain identical on spreads 3-6: "Shh! It's my bedtime." / "But it's morning!" / "Exactly." Only the tag after line 2 changes (ibis, weaver, monkey, small elephant).
- Noises alone on 3-6, stacked on 7. Page-turn hook: "For one moment." [TURN] at the end of 7. Spreads 8-14 slow and soften. Spread 11 is the surprise stop, shown by a sleeping monkey, nothing stated.

## Biggest changes from v0
1. Gave Hippo a reason to stop on spread 11 that the picture shows (a small monkey asleep with half a fig), and dropped the line saying the birds had gone quiet.
2. Replaced v0's flat, even rhythm (mostly 3-7-word lines) with lane 4.2's pattern: one rolling sentence per spread, then a short one. Added deadpan narrator jokes that are only this book's: weavers "talking about the knots", the elephant "who had just found out about water", "A hippo on tiptoe is not quiet, exactly."
3. Turned the ending into the title's reversal (Hippo begins her breakfast at moonrise), fixed v0's tense slip ("You didn't have to be" to "So you don't have to be"), and added "Goodnight, little fish." / "Nobody said anything back." to the litany. Also fixed facts in the art: Hippo pushes off the riverbed rather than floating, elephants not shown asleep at night, water kept brown.

## Find-and-check (voice-lanes 2.6)
Run on story text only, extracted with:
`sed -n '/^## Spread 1 /,/^## Word count/p' manuscript-v1.md | grep -v -E '^(#|>|\[|---)' | grep -v '^\s*$' > /tmp/hippo/story.txt` then `wc -w`.

**Step 1, grep (full 2.6 pattern):** 0 hits on story text. 0 hits for the main tells on the whole file, including art notes and back page. Hits found and removed while drafting: none from the list; other tells cut (below).

**Step 2, shape:** 88 sentences | mean 5.0 | stdev 4.1 | longest 21. Lane target: mostly 3-12 words, one longer run per spread. Stdev is above a third of the mean, so not flat. Longest (21) is the spread 8 sink-to-the-bottom sentence, which is the planned long run. Em dashes: 0. Exclamation marks outside sound effects and dialogue: 0 (18 in noises and refrain dialogue, allowed). Triplets: "ears, eyes and nose" (spread 2, the picture's joke, ends on the odd one); goodnight litany has five, deliberate. Adjective stacks: none. Sentence openers: "Hippo" 9 of 88, the rest varied.

**Other tells cut from v0:** explaining why she stops ("But the birds had gone quiet. So had the monkeys."); "magnificent" (filler praise); "pressed softly around her"; v0's even 4-7-word lines; the repeated "She ate her way..." pair; the tense slip at the end; "everything was green" (fact and continuity risk).

**Step 3, read-aloud:** NOT done by a person. The Writer (an AI agent) did a simulated read: last line of each spread read in a row (Exactly. / Bed. / Exactly. / Exactly. / Exactly. Hippo folded her ears flat. / For one moment. / Hippo was asleep. / Up... breathe... down. / Then the other. / Hhhhhhhh. / ...quieter than a hippo not on tiptoe. / Nobody said anything back. / So you don't have to be.): no greeting-card or lesson lines. Changes from that pass: changed one of four "Then" openers (spread 6, now "Down came the elephants"), moved spread 11's "She opened her mouth..." to the end of the left-hand page, made Hippo the subject less often on spread 14. No timing recorded, because no one read it aloud.

**Lane "never" lines:** no one says what Hippo learned; the joke is never explained in the story (the back page carries the facts, "just like Hippo" is the only link); no rhyme.

**Spelling:** UK. No US forms found ("color|center|gray|mom|realize" grep: 0). Few split words in the text.

**Child safety:** fear level low (the SHHH and the near-honk are comic); no animal hurt or shamed; no predators; ending hands sleep to the child; safety line on the back page; no links, no real children, no human cultures shown.

open issues:
1. **No G1 research brief yet.** The G0 approvals and `plan.md` set "no manuscript until G1 sources every fact". This v1 was written early at Mr P's request to draft now. It cannot pass G3 until G1 exists. Every back-page line is marked [TO VERIFY: source], and these story facts too: hippos rest in water by day and graze at night; they surface to breathe asleep (and sink, not float); they walk on the riverbed; hadada ibises call loudly at dawn and roost in trees; weavers, vervets, figs and acacias all on the Mara; elephants sleep standing; the Mara is in Kenya and Tanzania.
2. **No person has read or written any of it.** Lane 4.2 and the concept require a person to read the final text aloud before G3 approval. The Writer's read-aloud was simulated. A read-aloud by Mr P or someone he names, and optionally a few real families, is needed: **cost request for Mr P** (families), via the Head of Operations.
3. **Mr P's decision on what a person must create or finish** is still open (`plan.md` decision 2, needed before G3). Until then the text is 100% AI-generated (ChatGPT plus Claude agents) and the disclosure line in `ai-log.md` is a draft.
4. **ChatGPT vetting:** I do not know whether the Chief Security Officer has vetted ChatGPT as an outside tool (`security.md`, voice-lanes section 1 note). Head of Operations to confirm.
5. **ai-log timing:** the log was created in the same session as the first text, after the v0 already existed, not before as G0 required. Recorded in the log.
6. **File location:** the standard says `drafts/v0-chatgpt.md`; the task brief said `manuscript/`. I used `manuscript/`. Subject Expert or Head of Operations to say which; I will move it if needed.
7. **Refrain tag:** the three refrain lines are identical, but the speech tag after line 2 changes animal each time. I think this keeps the joke clear for listeners; Subject Expert to confirm it meets "identical each time".
8. **Word count margin:** 443 of a 450 maximum. Any added line at review means a cut elsewhere.
9. **Spread 9** depends on art: a sleeping hippo that pushes up to breathe has to read clearly as asleep. Illustrator to confirm at G4.
10. **Title clash check** still not done (moved to G1 by the Head of Operations).
11. **Not my company:** the same ChatGPT reply also contains a full draft of Little Ones' *Big Love, Little One*. I did not copy it. Head of Operations may want to tell Little Ones it exists, so it is logged in their `ai-log.md` too.

---

## Review: Subject Expert

```
reviewer: lantern-picture-books-subject-expert
date: 2026-12-13
verdict: RETURNED
changes required:
  1. Spread 11: the surprise has no page turn ("She opened her mouth..." ends the left-hand page). Restructure: spread 10 ends "Hippo walked into the shallows."; spread 11 is the breath alone, ending "She opened her mouth..." at the foot of the right-hand page [TURN]; the sleeping monkey, mouth closing and Hhhhhhhh open spread 12 (tiptoe on 12-right or merged with the litany on 13). Update art notes and [TURN] marks.
  2. Spread 11: replace the stock phrase "the biggest breath of her life" with a deadpan, drawable line (e.g. "She breathed in until she was even rounder than usual."). Keep "good-morning honk".
  3. Spreads 7-8: three "Then"s across the turn. Cut the middle one: "She opened her mouth. It kept on opening."
  4. Spread 14: "The moon came up. / She began her breakfast." "She" points back to the moon, and this is the title payoff. Use "Hippo began her breakfast." Keep "So you don't have to be." as the last line.
  5. Spread 2: "At last the sky went pink." fails the swap test. Rewrite so the narrator treats dawn as bedtime as if obvious (e.g. "At last the sky went pink. Nearly bedtime.").
  6. Spread 13: one goodnight per line (split "Goodnight, weavers. Goodnight, monkeys."). Re-run 2.6 checks and recount; stay at or under 450.
  7. Move v0 to drafts/v0-chatgpt.md per the voice-lanes standard; update paths in ai-log, the manuscript header and v2 submission.
  8. Open issues must list every story fact (ear and nostril closing, honk, weaver knots, hadada dawn calls and roosts, vervets sleeping in trees) and spread 12's present-tense aside as a second deliberate tense break.
blocking conditions (Head of Operations to raise with Mr P; G3 cannot be approved until met): B1 G1 brief approved and every [TO VERIFY] sourced; B2 a person's timed read-aloud of the final text (family read-alouds are a cost request); B3 Mr P's decision on what a person must create or finish; B4 Chief Security Officer's vetting of ChatGPT.
reason: Strong, specific deadpan draft with an identical refrain and a true wind-down. But the book's key surprise has no page turn, a few lines are generic or ambiguous, and G1 facts and a person's read-aloud are missing. Full review: reviews/G3-subject-expert-v1.md
```
