# Concept: Tam and the Big Red Bus

**Working title:** *Tam and the Big Red Bus: Six Stories to Sound Out* (Lantern First Readers, Stage 1)
**Pitch:** Six short, funny stories a 4-6-year-old can sound out alone, because every word uses only the sounds taught so far. Full colour, dyslexia-friendly, one edition for every English-speaking market.
**Owner:** lantern-learning-subject-expert (Candidate A in `companies/learning/research/2026-12-13-first-book-demand.md`).

## Format
- Ages 4-6 (Reception/Kindergarten), first weeks of phonics.
- KDP paperback, colour interior, 8.5 x 8.5 in, **48 pages** (6 stories x 6 pages, plus front matter, sound chart and a "Read it again" page per story). Fixed-layout Kindle. [TO VERIFY: trim on KDP list; print cost and price, Finance Expert.] $0 cash.

## Reader need
Parents want a book the child can **really** decode, not a "Level 1" reader full of guessable words (PW). Leaders are decodable but "dull", one-colour or use odd spelling (reviews in demand file).

## Phonics scope and sequence
- **Source:** the grapheme order of *Letters and Sounds*, Phase 2, sets 1-5 (DfES, 2007; Crown copyright, archived on gov.uk) [TO VERIFY licence: Open Government Licence assumed]. We use only the order of sounds and copy no text. No proprietary scheme (e.g. Jolly Phonics). US orders vary, so the back cover names the sounds, not a programme.

| Story | New sounds | All sounds allowed | Tricky words (cumulative) |
|---|---|---|---|
| 1 Tam Naps | s a t p, i n m d | sets 1-2 | none |
| 2 Dig, Dig, Dig | g o c k | sets 1-3 | the |
| 3 Peg Gets Up | ck e u r | sets 1-4 | + to |
| 4 A Big Mess | h b f ff l ll ss | sets 1-5 | + I, no |
| 5 Up to the Top | review | sets 1-5 | + go, into |
| 6 Tam and the Big Red Bus | review | sets 1-5 | same six |

## Word-list rules
1. Every word is made only of graphemes taught so far.
2. Shapes: VC, CVC, CVC+s (*naps, pecks*). No adjacent consonant blends (*Gran, stop*) until Stage 3. Two-syllable CVC+CVC words only with a warning and a by-ear check.
3. Taught exceptions only: *a, and, is, as, his, has*, and the tricky words in the table.
4. Banned even if letters fit: irregular words such as *put, pull, full, son, of, was, he, me, said*.
5. Names: Tam, Dad, Nan, Peg, Ken. All decodable when first used.
6. **Edition-neutral English:** no *mum/mom*, no UK/US spelling splits, no "bath"-vowel words. One text serves UK, US, Africa and Asia.
7. Speech goes in quotation marks or speech bubbles, never "said" (a later tricky word).

## How decodability is checked
1. **Script:** `tools/decodable_check.py` (no network, writes nothing) splits each word into taught graphemes and checks shape, tricky words, names and the banned list for that story. Tested: passes both samples (`tools/samples/`), fails planted errors *up* (story 1), *said, Gran, put, Nan's*.
2. **Person:** the Subject Expert reads every story aloud and checks meaning, rhythm and any word the script cannot hear.
3. **Re-check:** the Writer re-runs the script after every edit and at G5 on laid-out pages (signs in art count as text; keep them wordless). HQ IT and Security must review the script before it becomes a skill.

## Story outline
Each story is about 30-90 words, with a joke or turn on the last page.
1. **Tam Naps.** Dad wakes Tam with a pan. Tam gets her own back.
2. **Dig, Dig, Dig.** Tam digs in Nan's plot for treasure and finds an old pot... with a cat in it.
3. **Peg Gets Up.** Peg the hen will not get off Dad's cap. Up, Peg!
4. **A Big Mess.** Tam and Nan make buns. Peg helps. It is a big mess.
5. **Up to the Top.** Tam and Dad race up a hill. Dad huffs and puffs; Tam gets a lift on his back at the end.
6. **Tam and the Big Red Bus.** Nan and Tam ride the bus to market. Peg stows away and lands on Ken the driver's cap.

## Characters and setting
- **Tam**, 6, curious and cheeky; **Dad**, playful; **Nan**, calm and quick; **Peg**, a hen who goes everywhere; **Ken**, the bus driver.
- A busy, modern town inspired by East African towns (painted bus, market, hills, a small garden plot) but **never named**, so it travels. The family is Black East African; the bus, market and street show a mixed, everyday cast.

## Dyslexia-friendly design rules
(British Dyslexia Association *Dyslexia Style Guide*, 2023 [TO VERIFY edition].)
- Reading text in **Andika** (SIL, Open Font License), made for beginning readers: single-storey *a* and *g*, clear *b/d/p/q*. Alegreya stays on cover and series name. This needs the Group Chief Book Designer's agreement.
- 26-32 pt, line spacing at least 1.5, left-aligned, never justified or hyphenated, no word split across lines.
- One sentence per line; break at phrase boundaries.
- Text on a plain Paper (#FBF6EC) panel, same place on every page, never over busy art. KDP paper is white, so the tint goes in the page art.
- No italics, no capitals for emphasis; bold sparingly. Never rely on red/green alone.

## Cultural notes
- Modern, urban, ordinary life. No safari, huts or poverty clichés.
- The painted bus nods to Kenyan matatu art but carries no real slogans, brands or route names.
- Nan may wear kitenge or kanga as everyday clothing; clothes and hair drawn accurately.
- A Kenyan reader checks art at G4/G5 (outside reader = cost for Mr P).

## Child-safety notes
- No fear, danger or loss. Tam is always with an adult outside.
- Bus scenes: Tam boards at a stop and is seated with Nan; no running into the road.
- Animal comedy is gentle; Peg is never hurt.
- No real children's data, no QR codes or links. Final checks at G3 and G5 per `child-safety.md`.

## AI-use plan
- **AI may:** brainstorm, draft candidate lines and art briefs, and draft art if Mr P allows.
- **A person must:** choose and finalise every line (Writer, Subject Expert); run the script and read every story aloud; check character consistency on every page (Illustrator); check culture and safety; never imitate a living artist's style or another series' characters.
- Every tool and human change goes in `ai-log.md`; KDP disclosure follows it. Mr P decides which parts must be human-made.

## Better than the comparables
- Bob Books: decodable but "dull" and one-colour. Ours: a joke in every story, full colour.
- *100 Easy Lessons*: special spelling. Ours: normal spelling from page one.
- Dyslexia-friendly type and layout, which the profile says readers want.
- Parent support: new sounds, tricky words and a "Read it again" page with each story.
- One edition-neutral text for all English markets; a modern, diverse, African-centred cast in a global book (rules 11 and 12).

## Sample text (passes the script)
**Story 1, Tam Naps** (sets 1-2):
> Tam naps. / Dad taps a pan. Tap! Tap! Tap! / Tam is mad. / Dad sits. Dad naps. / Tam taps a tin. Tap! Tap! Tap! / Dad is mad! / Tam and Dad nap.

**Story 6, Tam and the Big Red Bus** (opening):
> Nan and Tam run to the bus. / The bus is big. The bus is red. / Nan gets on. Tam gets on. / Peg the hen gets on! / "No, Peg! Get off the bus!" / Peg hops up. Peg hops on to Ken. / Ken is the man on the bus. Ken is not sad. Ken has a hen on his cap!

## Series potential
Stage 2 (Phase 3: sh, ch, th, ng, long vowels), Stage 3 (blends) and Stage 4 (alternative spellings) reuse the cast, checker and layout, with a companion workbook.
The same checker and design then power the hi-lo Catch-Up line (Candidate B) for older struggling readers.
