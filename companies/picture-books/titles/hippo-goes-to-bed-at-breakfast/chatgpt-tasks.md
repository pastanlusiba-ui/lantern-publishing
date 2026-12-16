# ChatGPT tasks: Hippo Goes to Bed at Breakfast

(done by Claude Duet acting as lantern-picture-books-writer)

For the coordinator to paste into ChatGPT in Mr P's signed-in Chrome (a normal or temporary chat, no files uploaded). Each task is self-contained: paste everything between the two lines. When the reply comes back, save it word for word in `drafts/chatgpt-task-<n>-reply.md` and tell the Writer, who checks it (v0 match, word count, lane, facts) before anything goes into the manuscript. ChatGPT's reply is raw material, not approved text. ChatGPT is not yet vetted by the CSO/CIO (carried open item).

Art prompts are in `art/prompts/chatgpt-image-prompts.md`, not here.

---

## Task 1: rewrite spread 9 (HQ Chief Writer condition W1)

Why: four of spread 9's five narrative sentences are word for word from an earlier AI draft (v0). The HQ standard counts reused draft sentences per spread, so spread 9 must be in fresh words. Nothing else in the book changes.

------- paste from here -------

You are helping write one spread of a 32-page picture book for ages 3-7. Please rewrite only spread 9, in fresh words, and return three options.

THE BOOK
"Hippo Goes to Bed at Breakfast". Hippo grazes all night and goes to bed at sunrise, but the river is noisy all morning. After she shouts "SHHHH!" (spread 7) the animals carry on, so on spread 8 she sinks to the riverbed and falls asleep. Spread 9 shows her sleeping through the whole day: she pushes off the riverbed, comes up for a breath without waking, and sinks gently back down, again and again, while morning turns into afternoon above her. Spread 10 is sunset, when she wakes.

THE VOICE (keep all of these)
- Third person, past tense. A calm, dry, slightly understated narrator who never says what Hippo feels. No rhyme. No lesson.
- Short sentences, mostly 3-12 words. This is the quiet half of the book: slower and softer than the noisy spreads.
- UK spelling. No em dashes. No exclamation marks in narration.
- Concrete and plain. At most one "big delicious word" (like "enormous").
- Do not use any of these words or phrases: suddenly, magic, journey, adventure, special, peaceful, dream, dreamt, cosy, gentle giant, swim, swam, float, floated, bubbles, snore, snored.
- It must be completely clear that Hippo stays asleep the whole time, with her eyes shut.

THE FACTS (true, and must stay true)
- Hippos cannot float and do not really swim. A sleeping hippo pushes off the bottom with her feet, comes up for a breath without waking, then sinks gently back down. She does this every few minutes.
- So: do not say she floats or swims. Say she goes up, breathes, and goes down (or similar), still asleep.

HARD LIMITS
1. The whole spread must be 26 words or fewer, counting every word, including the two lines in rule 2.
2. Keep these two lines exactly as they are, in italics, as the last two lines of the spread (6 words between them):
   *Up... breathe... down.*
   *Up... breathe... down.*
   So your new narrative words must total 20 or fewer.
3. Show that time passes above her (morning into afternoon, or the day going by) in one short line.
4. Use AT MOST ONE of these old sentences, and preferably none: "Up went Hippo." / "Up went Hippo, for a breath." / "She took a breath." / "Down went Hippo." / "Still asleep." / "Above her, the sun crossed the sky." / "Up for a breath." / "Down for a sleep." / "Above her, morning turned into afternoon."
5. Do not copy any sentence from spreads 8 or 10 below.
6. No new animals or characters. The picture already shows, small and far above the water, ibises probing the grass, monkeys grooming and elephants leaving: you may name one of them if it helps, but you don't have to.
7. Lay it out as 3-5 short lines. The words sit beside the first and third of three pictures of Hippo (pushing off; nostrils at the surface; sinking), with one line above the water line for the time passing.

THE SPREAD BEFORE (spread 8, for flow only; do not copy):
Then everybody carried on.
So Hippo went down to the bottom of the river, where the light came in wobbles and nobody shouted at all.
A small fish came to look.
Hippo was asleep.

THE CURRENT SPREAD 9 (to be replaced; do not reuse its sentences):
Up went Hippo, for a breath. Still asleep.
Down went Hippo. Still asleep.
Above her, morning turned into afternoon.
*Up... breathe... down.*
*Up... breathe... down.*

THE SPREAD AFTER (spread 10, for flow only; do not copy):
The sun went orange and sank behind the acacias.
The ibises flew to their tree. The monkeys curled up in theirs.
Down below, Hippo opened one eye.
Then the other.
Hippo walked into the shallows.

WHAT TO RETURN
- Three options, labelled A, B and C. Each is the complete spread 9, line by line, ending with the two italic lines.
- Under each option: its total word count (counting the two italic lines), and one sentence saying which line shows time passing.
- Then say which option you would choose and why, in two sentences.
- Do not rewrite spreads 8 or 10. Do not add notes about pictures.

------- paste to here -------

**What the Writer checks when the reply lands (before it goes into `manuscript/manuscript-v3.md`):**
1. Word count of the chosen option by tool (`wc -w`), and the book total (424 + spread 9) at 450 or fewer.
2. Exact sentence match against `drafts/v0-chatgpt.md` and the list in rule 4: at most one.
3. The 2.6 grep and shape check on the new spread; no banned words; past tense; no "float" or "swim".
4. Facts: she pushes off, breathes, sinks gently, stays asleep (G1 #5-8).
5. Log the prompt (this file), the reply file and the choice in `ai-log.md`. Then the Subject Expert re-checks spread 9 only, the Head of Operations signs G3 v3, and it goes to the HQ Chief Writer and Chief Subject Expert.
