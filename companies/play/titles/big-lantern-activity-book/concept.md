# Concept: The Big Lantern Activity Book

**By:** Subject Expert, Acacia Lantern Play | **Date:** 2026-12-13 | **Stage:** G0 | **Source:** Candidate A in `companies/play/research/2026-12-13-first-book-demand.md`, changed slightly (see "Why this one")

- **Working title:** *The Big Lantern Activity Book: 100 Puzzles Around the World for Ages 4-8*
- **Pitch:** A screen-free trip around the world with Glim the firefly: 100 mazes, dot-to-dots, spot-the-differences and puzzles that get harder as children grow, and every answer is proved correct.
- **Age band:** 4-8, with a difficulty level on every page (1 to 3 flames).
- **Format:** activity book, paperback, print on demand (KDP).
- **Trim / paper / pages:** 8.5 x 11 in, no bleed, black ink on white paper, matte cover. 120 pages. Interior costs $0 to make. Unit print cost is about $2.44 at 120 pages, not counted in our make cost [TO VERIFY with KDP calculator, Finance Expert].

## Why this one
- Best checked evidence ("activity books ages 3-5 / 6-8", "screen-free": Research v1), most achievable at $0, easiest to prove correct.
- **Portfolio:** six of nine company #1 picks are African-set, so a global book helps balance the group (rule 11). Play's African-centred title comes next: *Big Safari Activity Book* (Candidate C) on the same engine (rule 12).
- **Change from Candidate A:** 10 habitat "stops" (not countries) and a small original guide character.

## Reader need
Long-lasting, screen-free activities for travel and quiet time, at the child's level. KDP buyers complain of repetitive pages, wrong difficulty, wrong answer keys and AI-looking art [TO VERIFY reviews].

## Page plan (120 pp)
- **Front (4):** title page, copyright and AI note, "How to use this book" (flame levels, use pencils or crayons), contents.
- **Activities (100):** 10 stops of 10 pages: Home and garden, Farm, Seaside, Rainforest, Savanna, Mountains, City, Desert, Polar ice, Night sky.

| Activity | Count | Level 1 (4-5) | Level 2 (5-6) | Level 3 (7-8) |
|---|---|---|---|---|
| Mazes | 22 | 6x6-8x8, wide paths | 10x10-14x14 | 18x18-25x25, shaped |
| Dot-to-dot | 16 | 1-10 | 1-30 | 1-75, count by 2s, A-Z |
| Spot the difference | 10 | 3 differences | 5 | 7-8 |
| Word search | 12 | none | 6 words, across/down | 10 words, plus diagonals, never backwards |
| Picture sudoku | 8 | none | 4x4 | 6x6 |
| Patterns, what comes next | 8 | AB | ABC | growing patterns |
| Find and count | 8 | up to 5 | up to 10 | up to 20 |
| Shadow matching | 6 | 3 choices | 4 | 5 |
| Finish the picture / grid copy | 6 | trace | half-symmetry | grid copy |
| Calm colouring | 4 | one at the end of every second or third stop | | |

- **Difficulty curve:** rises from stop 1 (Level 1) to stop 10 (Level 3); each stop opens with an easier warm-up page.
- **Back (16):** answer key on 14 pages (6-8 large answers a page, labelled with page numbers), a "Puzzle Explorer" certificate, and "How we made this book".

## Theme and characters
**Glim**, a small firefly whose light shows the way, gives one hint per stop in speech bubbles of 12 words or fewer. Children in spot art come from many backgrounds and are drawn without costume clichés. Each habitat shows the right animals (no tigers on the savanna, no penguins in the Arctic). The name "Glim" needs a check for conflicts with other characters [TO VERIFY].

## How puzzles are made and proved correct
House Python scripts make each puzzle from a seed and save it as data; the answer key is drawn from that data, never by hand.
- **Mazes:** perfect-maze algorithm. A solver confirms exactly one path, and path length sets the level.
- **Word search:** a solver confirms each word appears exactly once. The filler letters are scanned in all 8 directions against a blocklist of rude words.
- **Sudoku:** a solver counts solutions and keeps only puzzles with exactly 1.
- **Dot-to-dot:** dots sit on the Illustrator's vector outline. Code checks dot spacing (at least 6 mm) and that labels never overlap, then draws the joined picture as the answer.
- **Spot the difference:** the artist draws both pictures. A pixel comparison counts the changed areas, and the count must equal the stated number.
- **Patterns and counting:** each has one stated rule or one tracked count, checked by code and a second agent.
- **People:** the Subject Expert solves every Level 3 puzzle and 1 in 5 of the rest by hand. We ask Mr P to arrange an informal test with 3-5 children aged 4-8, with no data recorded.
The scripts need approval from the Chief IT Officer and Chief Security Officer.

## Cultural notes
- Habitats, not countries: no national costumes or flags, and "Africa" is never used as if it were a country.
- Puzzle words are spelt the same in US and UK English (no colour/color, grey/gray), so one edition serves both. The instruction text follows the Chief Writer's house spelling.
- Researchers check each scene at G1.

## Child safety
- No cut-outs, scissors, stickers, glue or small parts. Everything is done with a pencil or crayon on the page.
- Low fear level: no "escape the monster" mazes, nothing dangerous shown (no child alone near roads or water).
- No QR codes or links. The certificate asks for a first name only, which is optional.
- Colouring pages are printed on one side only, because markers bleed through KDP paper. Puzzle pages are printed on both sides, since they are meant for pencil.

## AI-use plan
- **Code and AI do:** puzzle generators and solvers (written with AI help), word lists, first drafts of instructions, and layout automation.
- **Illustrator agent:** simple vector line art (Glim, spot art, dot-to-dot outlines, spot-the-difference scenes) in VectorCraft, if cleared, or SVG. These are AI-generated images, so we disclose them on KDP and log them in `ai-log.md`.
- **A person must:** decide how much art a person creates or finishes (Mr P, an open policy question), approve the cover, and approve the final proof at G7. We never say "hand-drawn" unless a person drew it.

## How it stands out from low-quality AI activity books
Every puzzle proved solvable, with a key from the same data; clean vector line art (no warped hands or fake letters); levels on every page; one-sided colouring; an honest "How we made this book" page.

## Sample activity specs
1. **p. 23, Seaside, Maze, Level 1:** a 7x7 grid with 12 mm paths. Start: Glim; finish: a sandcastle. Solution path 18-26 cells, one solution (solver). Text: "Help Glim fly to the sandcastle."
2. **p. 61, City, Word search, Level 2:** 10x10 grid, 6 words (BUS, TRAIN, PARK, SHOP, BRIDGE, MARKET), across and down only, each found once (solver), filler checked against the blocklist, 14 pt letters, word bank with small pictures.
3. **p. 88, Polar ice, Picture sudoku, Level 3:** 6x6 grid with icons (seal, whale, fox, owl, bear, fish), 14 givens, one solution (solver count = 1). Text: "Every row, column and box has each animal once."

## Series potential
*The Big Lantern Activity Book* Ages 3-5 and 8-10, plus themed books (*Big Safari*, *Big Space*, *Big Holiday Travel*).
One tested engine and checking process makes each new title cheap, fast and reliable.
