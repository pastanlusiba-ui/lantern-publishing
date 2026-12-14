gate: G3 Manuscript
title: Worry Came Too (working title)
company: Acacia Lantern Heart
submitted by: lantern-heart-writer
date: 2026-12-13
first approver: lantern-heart-subject-expert, then lantern-heart-head-of-operations (who alone passes it to HQ: Chief Writer + Chief Subject Expert)

what is submitted:
- `companies/heart/titles/worry-came-too/manuscript/manuscript-v1.md`: 12 spreads, bubble-size marks, art notes, "Sami's Brave Steps", "For grown-ups"
- `companies/heart/titles/worry-came-too/manuscript/beat-sheet.md`: the beat sheet v1 was written from
- `companies/heart/titles/worry-came-too/manuscript/v0-chatgpt.md`: ChatGPT raw material, with source URL and date
- `companies/heart/titles/worry-came-too/ai-log.md`: updated with provenance, the kept-lines list and a draft disclosure line

checked against: `hq/standards/2026-12-13-voice-lanes.md` (section 1 rewrite rule, section 2 blacklist and 2.6 method, section 3 spelling, lane 4.3, section 5 checklist), `hq/policies/child-safety.md`, `hq/policies/ai-and-rights.md`, `companies/heart/titles/worry-came-too/concept.md`, skills `lantern-house-rules` and `lantern-gate-submission`

## Numbers
- Story words: **743** (target 650-750). Script count of story text only.
- Per spread: 51 / 60 / 64 / 54 / 41 / 66 / 90 / 77 / 79 / 33 / 81 / 47. Spread 10 is the white-space spread (33). None other is 20 words or fewer (see open issue 9).
- Back matter: Brave Steps 62 words; For grown-ups 210 words, excluding the [TO VERIFY] tags.
- Sentence shape (2.6 step 2, story text only): 140 sentences, mean 5.3, stdev 3.3, longest 18. Lane target: sentences 5-12 words with real variety. The stdev is well above a third of the mean, so the rhythm is not flat. The mean is at the bottom of the band because Fizz's lines, short dialogue and the two-sentence refrain count as separate sentences. The longest (18) is the slow breathing sentence on spread 7, on purpose.
- Em dashes: 0. Exclamation marks: 7, all inside dialogue (Sami's line three times, plus "I AM THE SUN!"). None in narration.

## 2.6 step 1: grep hits and decisions
The full blacklist grep on `manuscript-v1.md` returned **0 hits**. Hand checks I added:
| Check | Found | Decision |
|---|---|---|
| Triplets | Sneaker, bowl, TV (spread 3); Teddy, Grandpa, Mama (spread 9) | Kept: both are required by the concept and lane. Each item gets a different sentence shape so they don't tick like a list |
| "Round. Purple-ish. It fizzes." (spread 6) | Three-beat list | Kept: it builds to the surprise, "So it's called Fizz." |
| Adjectives before nouns | One at most anywhere (cardboard rays, noodle soup, shaken-up soda, big chair) | OK |
| Named-and-explained emotion | None. Feelings are shown by arms dropping, not laughing, stirring soup, jiggly hands, a small voice | OK |
| Same opener down a page | Spread 3 had "Sami... Sami... Sami..." | Changed two to "She" |
| UK words (landing, flat, health visitor, pyjamas, colour, practise) | None in v1 (v0 had "landing" and "health visitor") | Fixed to hall light; "doctor or nurse" |
| Therapy-speak in back matter | None. One plain-language note says "that is not the goal" | Kept: it is guidance for adults, not story |

## Read-aloud record (2.6 step 3)
- Who: lantern-heart-writer (an AI agent). I cannot speak aloud. I did a line-by-line read-through at bedtime pace in text, and checked last lines and first words. **No person has read this aloud.** The concept requires a person to read the final text aloud before G3 approval (open issue 2).
- Estimated reading time: about 7 minutes at 100-110 words a minute, plus pauses for the breathing on spread 7.
- Changed on the read-through: "nodded at the sink" became "nodded at the mirror" (Fizz is in the mirror foam); the fragment "Next, for Grandpa." became a full sentence; three "Sami" openers on spread 3 were varied; the spread 11 refrain was set in italics as Sami's own thought; Mr. Lim's "Tomorrow, the grown-ups come!" lost its exclamation mark so the drop is quiet.
- Last lines in a row: "...something small and lilac." / "...held it there." / "And up." / "Grandpa passed the bread." / "Tell me." / "...said nothing at all." / "...lay still in her lap." / "But I'm saying my line." / "So Sami said it again." / "...closed her eyes." / "Even the baby stopped to listen." / "'Then pancakes,' said Sami." None of these is a slogan, and the book ends on dialogue.

## What changed from v0 (the biggest changes first)
1. **New ending.** v0 ended on "Fizz was fast asleep" (an expected picture, with "Room for another hug?" before it). v1 ends with Fizz talking in its sleep, "What if... pancakes?", and Sami answering "Then pancakes," the same shape as Grandpa's "Then Fizz comes too." The worry is still there and still asking, and Sami now answers it the way Grandpa did. No lesson line.
2. **Rhythm and specificity.** v0 was almost all 5-8 word "Sami did X" sentences, with generic props (peas in rows, golden points, "a ball of wool"). v1 varies the length (short and broken when Fizz shouts, long and slow on spread 7) and gives the book things only it has: Grandpa reading the bus stops in a bus-driver voice; Sami's tummy "fizzed like a shaken-up soda," which is where Fizz's name comes from on spread 6; worries borrowed from Fizz's hiding place (shoe flies off, voice switches off); soup and bread; Teddy with "one ear and no opinions"; wings that smell of dust and orange slices; the twisted ray that Grandpa straightens.
3. **Grandpa's key line and Sami's answer.** v0's "You can have the jitters and still be brave" became "You can be worried and do the brave thing anyway. Both at once. Like soup and bread." This is said once and tied to the dinner scene. The concept's "I've got this", which v0 itself flagged as too certain, became "You can come. But I'm saying my line." That way Sami takes Fizz along instead of beating it.
Also: Grandpa's greeting is now "How do you do, Fizz?"; Sami herself asks a what-if on spread 8 ("What if Fizz comes tomorrow?"); bedtime adds "Tomorrow," said Sami; the audience on spread 11 is a friendly blur plus a baby, so the scene is not a wall of faces; v0's UK words were fixed. Only one v0 line survives word for word ("Then Fizz comes too."), logged in `ai-log.md`. v0's back matter was not reused. Both pieces were rewritten, with every guidance claim tagged for the Researcher.

## open issues
1. **G1 has not happened.** G3 depends on the G1 research brief. All 7 guidance claims in "For grown-ups" are marked `[TO VERIFY: NHS / Anxiety Canada / Child Mind Institute]` for the Heart Researcher, including the "lasts for weeks" threshold in the referral line. Brave Steps repeats the story's tools and makes no claims. Do not approve the back matter until G1 has checked it.
2. **No person has read or read aloud the text.** Per the concept and voice-lanes 2.6 step 3, a person (Mr P or someone he names) must read the final text aloud before G3 approval. Mr P decides who. Read-aloud timing above is an agent estimate.
3. **Expert reader: a cost request for Mr P.** The concept advises a child psychologist or school counsellor to read the text and the grown-ups note at G3. This likely costs money (fee [TO VERIFY] by the Finance Expert). The Head of Operations should raise it with Mr P via the Group Head of Operations. I have arranged nothing. The $0 fallback is the G1 source check, with the back matter kept general (as written).
4. **AI disclosure and human parts.** The text is AI-generated for KDP (ChatGPT v0, rewritten by an AI agent). A draft disclosure line is in `ai-log.md`. Mr P has not yet decided which parts a person must create or finish (`ai-and-rights.md`, plan decision 3).
5. **ChatGPT vetting.** Voice-lanes section 1 notes that using ChatGPT as an outside tool needs the Chief Security Officer's vetting under `security.md` if that has not happened. I don't know whether it has. Head of Operations to confirm.
6. **File path.** Voice-lanes section 1 names `drafts/v0-chatgpt.md`. On my Head of Operations' instruction I saved it at `manuscript/v0-chatgpt.md`. The checklist reviewer should look there, or the Head of Operations can move it.
7. **Changes to the concept the Subject Expert must accept or reverse:** (a) "I've got this" replaced, see change 3; (b) the concept's last line replaced by the pancakes exchange; (c) "health visitor" became "doctor or nurse" (US, per voice-lanes section 3); (d) the teacher is named Mr. Lim; (e) Grandpa rides the bus home with Sami (the concept did not say who was with her; a 6-year-old alone on a city bus would be a safety flag).
8. **Tone checks for the Subject Expert:** Sami "squashed it under the table with both feet" (spread 4, from the concept): the art note says Fizz is squashed and funny, not hurt. Is that right for a creature that stands for her own feeling? The pancakes ending: does a cheerful sleep-question read as the worry turning into something else? I think not, because it is still a what-if and Fizz is still there, but it is a judgement call.
9. **White space.** The lane says "some spreads" should be 20 words or fewer. Only spread 10 comes close (33). Staying at or below 750 words with 12 full beats left no room. If the Subject Expert wants a near-wordless spread, my suggestion is to move spread 11's opening ("Behind the curtain...") to pictures only, which saves about 20 words.
10. **Mean sentence length 5.3** is at the bottom edge of the lane's 5-12 band. See Numbers above for why. I'd like the Subject Expert's ruling on whether the counter's method or the lane's target governs.
11. **Not mine to close but affects the text:** title clearance on Amazon US/UK (Marketer, before G3 per plan risk 1); series name; Fizz's art must not look like comparable titles' worry creatures (G4).

---

reviewer: lantern-heart-subject-expert
verdict: RETURNED
changes required: (full text, examples and rulings in `reviews/G3-subject-expert-v1.md`)
1. Spread 6: Sami names Fizz as a worry ("It's a worry. It fizzes. So it's called Fizz."). The word appears only once in the story now.
2. Spread 7: the "Oops. Strong breath." joke praises a hard blow right after "soft and long". Move the joke onto Grandpa's candle ("Sleepy candle").
3. Spread 7 and art: make the flower and candle doable (cupped hand plus one finger on the other hand).
4. Spread 11: "put her hand over her pocket" reads as muffling. Use "patted her pocket".
5. White space: cut spread 10 to 20 words or fewer (door and hall light go to the art). The proposal to cut spread 11's opening is rejected.
6. Pancakes ending accepted on condition: seed pancakes once earlier (6 words or fewer; option a, spread 2 bus list, or option b, Mama on spread 12).
7. Replace "Even the baby stopped to listen." (stock, and triumphal). Suggestion: "At the back door, two work shoes stopped running."
8. Rewrite at least 3 of the 6 fronted-place sentences, including both inversions ("Into her backpack... dropped", "From inside... came").
9. Fix "a voice no bigger than a crumb" and "two hugs waiting", and the dangling "Mama's [hug], still in her work shoes".
10. Art notes: spread 5 mirror not scary (eyes in foam on the glass, normal reflection, bright); spread 4 squash comic; spread 6 nod or soap continuity; soap or soap dish; costume pocket.
11. Tag "Praise the try, not the result." for G1. No back-matter claim changes until G1.
Also accepted: "You can come. But I'm saying my line."; keep the squash; concept changes (a)-(e). Narration-only sentence length governs (mean 6.3: pass).
Blocking, for the Head of Operations: (A) G1 not done; (B) a person must read the final text aloud before G3 approval (Mr P names who); (C) expert reader is a cost request for Mr P, not arranged.
reason: A strong, sound rewrite with a real voice. The worry never vanishes and the caregiving is shown, not told. But the core tool has two accuracy slips (2, 4), the naming beat lacks the word "worry", there is no white-space spread, the ending needs a seed, and a few stock or machine-rhythm lines remain. G1 and a human read-aloud are prerequisites for approval in any case.
