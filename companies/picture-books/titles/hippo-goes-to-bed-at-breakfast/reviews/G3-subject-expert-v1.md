# G3 review: Hippo Goes to Bed at Breakfast, manuscript v1

- Reviewer: lantern-picture-books-subject-expert (AI agent). Date: 2026-12-13.
- Reviewed: `G3-submission-v1.md`, `manuscript/manuscript-v1.md`, `manuscript/v0-chatgpt.md`, `ai-log.md`, `concept.md`, `hq/policies/child-safety.md`, `hq/standards/2026-12-13-voice-lanes.md` (sections 2, 4.2, 5).
- Conflict note: I wrote the concept, which supplied the refrain, the noise words, "For one moment." and "Then the other." I do not judge those lines on merit here. Everything else is the Writer's.
- **Verdict: RETURNED.** Six Writer changes (1-6), two admin changes (7-8). Separately, four blocking conditions (B1-B4) that the Writer cannot fix; G3 cannot be APPROVED until they are met, whatever the text says.

## My checks (repeated, not copied)
- Word count: story text extracted with the Writer's command, `wc -w` = **443**. Matches. Target 350-450.
- Grep (2.6 step 1, full pattern) on the whole manuscript file: **0 hits**.
- Shape (2.6 step 2): 88 sentences, mean 5.0, stdev 4.1, longest 21. Matches. Not flat. Low mean is the one-word refrain and noise lines; fine.
- Kept lines: I matched each v1 line against v0 myself. Outside the concept's own lines, only "A small fish came to look." and the "whispered Hippo" tag. Matches the ai-log.
- Em dashes 0. Narrative exclamation marks 0. UK spelling: no split words found; spot-checked every spread.
- Read aloud in my head, spread by spread, at bedtime pace: about 4 to 4.5 minutes. Simulated, like the Writer's. It does not count as the person's read-aloud (B2).

## What works
- The refrain is word-for-word identical all four times, and "Exactly." gets funnier because nothing changes. The changing speech tag (open issue 7) is fine: the tag is not part of the refrain. Confirmed.
- The narrator's jokes belong to this book only and pass the swap test: weavers "tying grass into knots, then talking about the knots"; the elephant who "had just found out about water"; "some of it was falling off"; "It kept on opening."; "A hippo on tiptoe is not quiet, exactly." (that one quietly echoes the refrain).
- Spread 11's stop is shown, not stated. The small monkey "asleep with half a fig" calls back the figs dropped on Hippo in spread 5. That is a big step up from v0's explanation ("But the birds had gone quiet. So had the monkeys.").
- It winds down properly: *Up... breathe... down.* and *Hhhhhhhh.* make the listener breathe slowly with Hippo.
- The art notes fix facts the text can't carry (she sinks, she doesn't float; water stays brown; no elephants shown asleep at night).
- Open issues are honest and complete. v1 is clearly better than v0, which had an even 4-7-word beat, "magnificent", "everything was green" and a tense slip at the end.

## Required changes (Writer)

1. **Spread 11: the surprise has no page turn.** Lane 4.2: "end the right-hand page on a held breath ... The reveal is on the next spread. Spread 11 is the rule of surprise." In v1, "She opened her mouth..." ends the *left-hand* page, so the sleeping monkey is right there on the same spread. A child sees it before the reader gets to it. The book's best moment needs a turn. Restructure as follows, keeping 14 spreads:
   - Spread 10: keep as is, and end it with "Hippo walked into the shallows."
   - Spread 11: the breath alone, ending on "She opened her mouth..." at the foot of the right-hand page, then `[TURN]`. One big image of Hippo swelling up.
   - Spread 12, left page: "In the fig tree, a small monkey was asleep with half a fig." / "Hippo closed her mouth." / "Slowly, she let the breath out through her nose." / *Hhhhhhhh.* Right page: the tiptoe lines. (Or put the tiptoe with the litany on 13 so she tiptoes past each animal as she whispers. Your choice; say which in v2.)
   Update the art notes and `[TURN]` marks to match.

2. **Spread 11: "She took the biggest breath of her life" is a stock phrase.** It would fit any of the eight books. Replace it with a deadpan line the picture can show, for example: "She breathed in for a good-morning honk. She breathed in until she was even rounder than usual." Keep "good-morning honk": the honk is at dusk, which is the role reversal again.

3. **Spreads 7-8: "Then" three times across the turn.** "Then the other." / "Then she opened her mouth." / [TURN] / "Then everybody carried on." Read aloud, it ticks like a clock. "Then the other." is the echo with spread 10, and "Then everybody carried on." is the payoff, so keep both. Cut the middle one: "She opened her mouth. It kept on opening." This also makes spread 7's mouth match spread 11's "She opened her mouth...", so the two read as a pair (one keeps opening, the other closes).

4. **Spread 14: "The moon came up. / She began her breakfast."** Grammatically, "She" points back to the moon, and some children will hear it that way. It is also the line that pays off the title, so it needs Hippo's name. Change it to "Hippo began her breakfast." and then "She will be awake all night." (or keep "Hippo will be..." and use "She" in the breakfast line, but the name belongs on the breakfast line). Keep "So you don't have to be." as the last line: read on its own it is a joke handed to the child, not a lesson.

5. **Spread 2: "At last the sky went pink." fails the swap test** (2.5). It could open a sunrise spread in any bedtime book. Make it this book's line by having the narrator treat dawn as bedtime as if that were obvious, without explaining the joke. For example: "At last the sky went pink. Nearly bedtime." Or find a better one. Keep "It went on for some time." That line is exactly the lane.

6. **Spread 13: goodnight litany, one creature per line.** "Goodnight, weavers. Goodnight, monkeys." crams two names into one line, and that breaks the slowing-down the lane asks for ("naming each creature in turn, slowing down"). Give each name its own line and its own vignette. After changes 1-6, re-run the 2.6 checks and recount: you are at 443 of 450, so pay for every added word with a cut (spread 1's third "and the grass behind that" can go if needed).

## Required changes (admin)

7. **Move v0 to `drafts/v0-chatgpt.md`**, as the voice-lanes standard and the G3 checklist (section 5.A) require. The HQ standard overrides the task brief. Update the paths in `ai-log.md`, the manuscript header and the next submission (answers open issue 6).

8. **List every story fact in the open issues, not just the main ones.** The v1 list is missing several facts the text relies on: hippos fold their ears and close their nostrils under water (spread 6); hippos "honk" (spread 11); weavers knot grass (spread 4); hadadas call in flight at dawn and roost in trees (spreads 3 and 10); vervets sleep in trees (spreads 10-11). Also list spread 12's present-tense aside ("A hippo on tiptoe is not quiet...") as a second deliberate tense break, alongside the ending.

## Blocking conditions (not the Writer's to fix; Head of Operations to raise)

- **B1. No G1 brief.** G0 and `plan.md` say no manuscript passes until G1 sources every fact. G3 can't pass before G1 is approved and every `[TO VERIFY]` is either sourced or removed.
- **B2. No person has read it aloud.** The concept and lane require a person to read the final text aloud, timed, with changes recorded, before G3 approval. Mr P or someone he names. Read-alouds with real families have a cost, so that is a request for Mr P, not arranged by us.
- **B3. Mr P's decision on what a person must create or finish** (`plan.md` decision 2) is needed before G3. It also settles the disclosure line.
- **B4. ChatGPT vetting** by the Chief Security Officer under `security.md`. Status unknown.

## Optional suggestions
- Spread 1: "She was finishing her supper." The sky goes pink on the next spread, so "finishing" tells a listener this meal is the end of Hippo's day. Then breakfast at moonrise on spread 14 reads as the reversal, not a mix-up.
- Art note, spread 5: make the monkey "with its mouth full" the same small monkey that sleeps with half a fig in the new spread 12. Children who notice will feel clever.
- Spread 7: set the noise stack as a typographic build (each noise bigger than the last) so the reader gets louder without a stage direction. Book Designer, G4.
- First refrain (spread 3) is untagged, and the line before it is about the ibises. At the person's read-aloud, check whether a child thinks the ibis said "Shh!". If so, change the line before it, not the refrain.
- *PFFFRRT!* (my concept's noise) may read as a raspberry. Children will laugh, and that's fine. If the family read-aloud goes ahead, note whether the laugh takes over the spread.
- Back page: add one line on ears and nostrils closing under water, if G1 sources it. It explains spread 6's picture and is a great fact for this age.

## Items for the Researcher (G1 brief)
1. Hippos rest in water by day and graze on land at night; how far they walk (back page says "a long way").
2. Sleeping hippos surface to breathe without waking: how often, and the source. Adults sink rather than float; they walk or bounce on the riverbed and do not really swim.
3. Hippos close their ears and nostrils (fold ears) when they go under.
4. Hippo calls: is "honk" a fair word for the wheeze-honk, for a 3-7 reader?
5. Why hippos stay in water (skin cooling and drying). Avoid the "blood sweat" myth.
6. Hadada ibis on the Mara: loud dawn calls (in flight or on the ground?), roosting in trees at dusk, and the call spelling *HAA-HAA-HAAA*.
7. Which weaver species builds hanging nests over water on the Mara, and whether it ties knots (it is the joke on spread 4).
8. Vervet monkeys in riverine fig trees on the Mara: eating figs, sleeping in trees, mostly diurnal.
9. Fig species (for example the sycamore fig) and acacias on the Mara riverbank.
10. Elephant family make-up (matriarch, aunts, mother, calf); drinking and spraying at the river; sleeping standing up; active at night.
11. A small fish species that lives with hippos in the Mara, for the Illustrator.
12. Water colour and clarity in the Mara: does "light came in wobbles" fit near the bottom of a shallow pool? (Art: brown-gold, dim.)
13. "Mara River in Kenya and Tanzania": spelling and wording correct.
14. Wording of the safety line ("wild hippos are dangerous"), from an authoritative wildlife source.
15. Title clash check (moved to G1 by the Head of Operations).
