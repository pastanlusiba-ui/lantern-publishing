---
name: heart-review-manuscript-g3
description: Use when the Heart Subject Expert reviews a social-emotional picture-book manuscript at G3 (or a concept's sample text at G0) for psychological soundness, child safety and voice.
---
owner: lantern-heart-subject-expert
level: company
version: 0.1
last_tested: 2026-12-13 (Worry Came Too, G3 v1)

# Steps
1. Read the submission, manuscript, beat sheet, v0, concept, `child-safety.md` and the voice-lanes standard (sections 2, the title's lane, 5).
2. Re-run voice-lanes 2.6 yourself on story text only: word count per spread, blacklist grep, and sentence stats twice, all sentences and narration only (dialogue removed). The lane target applies to narration.
3. Count the theme word (worry, sad, cross...). If the child never hears the feeling named, the naming beat fails.
4. Tool fidelity: for each coping action the book models (breathing, naming, small steps), check the story, the jokes and the art notes. What will a child copy? A joke must not contradict the tool.
5. Arc check: the move the story shows failing (squashing, hiding) must not come back at the climax in another form. The feeling never vanishes and nothing promises it won't return.
6. Caregiver check: the adult listens, asks more than tells, never dismisses ("silly"), never rescues, and never lets the child skip the feared thing. The key idea is said once, in character.
7. Fear check: mirrors, the dark, creatures with eyes, bath or bedtime art. Each is lit, funny and clearly safe in the art notes.
8. Voice check: read only the last line of every spread in a row; run the swap test on the climax line and the last line; check that every callback is seeded earlier; look for fronted-place or inverted sentences and stock similes.
9. Compare with v0: name anything v0 did better.
10. Back matter: every claim tagged for G1; referral wording suits the edition's market. Approve no back matter before G1.
11. Write `reviews/G3-subject-expert-v<k>.md`: what works, rulings on the Writer's flags, numbered changes with a proposed line for each, optional notes, Researcher items, the section 5 checklist. Keep blocking items the Writer can't fix (G1, human read-aloud, paid readers) in a separate list for the Head of Operations.
12. Append the review form to the submission; copy the numbered changes to the Writer's lessons log.

# Checklist before returning the review
- [ ] Own counts, not the Writer's
- [ ] Theme word counted
- [ ] Every modelled tool checked in text, jokes and art
- [ ] Climax does not repeat the failed move
- [ ] Every callback seeded
- [ ] Fear-trope scenes have safe art notes
- [ ] Each required change quotes the line and proposes a fix
- [ ] Cost items listed for Mr P, not arranged

# Good example / bad example
- Good: "Spread 7: 'Oops. Strong breath.' praises a hard blow right after 'soft and long'. Fix: 'Grandpa's candle drooped. "Oops. Sleepy candle."'"
- Bad: "Tighten the breathing scene; some lines feel off."

# Test cases
1. Input: manuscript where the child covers the worry creature with her hand at the climax after squashing it earlier. Good output: flags the repeat of suppression and proposes "patted" or another acknowledging action.
2. Input: ending "What if... pancakes?" with no earlier pancakes. Good output: accepts the shape and requires a 6-words-or-fewer seed earlier.
3. Input: feelings book where the feeling word never appears in the story. Good output: requires the child to name it once, in her own words.
