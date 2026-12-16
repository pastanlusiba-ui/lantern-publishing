# Puzzle check, 16 Dec 2026

(done by Claude Duet acting as lantern-play-subject-expert; checker scripts written by Claude Duet acting as lantern-play-it-expert and run by the Subject Expert)

What was checked: `manuscript/manuscript-v1-chatgpt.md` (ChatGPT draft, unchecked) and every puzzle the scripts made from the corrected plan. Every result below comes from a script run today, not from reading. Outputs: `build/data/check-draft-output.txt`, `build/data/verify-report.txt`, `build/data/postcheck-report.txt`.

## Part A. The ChatGPT draft, checked independently

| Check | Result |
|---|---|
| Rows read | 10 stops x 10 pages = 100 activities |
| Totals by type | maze 22, dot-to-dot 16, spot 10, word search 12, picture sudoku 8, pattern 8, find and count 8, shadow 6, finish the picture 6, calm 4: all match the concept |
| Instructions | 100 of 100 follow the table and are 12 words or fewer |
| Glim hints | 10 of 10 are 7 to 9 words, first person, and give no answer |
| Pattern answers | 8 of 8 computed answers match the draft's answer key |
| Riddles | The draft has none, so there is nothing to check. The Glim hints are tips, not riddles |
| Find-and-count targets | 6 of 8 are over the concept's limits (L1 up to 5, L2 up to 10, L3 up to 20): S1 6, S2 8, S4 12, S5 14, S6 16, S9 24 |
| Spot-the-difference counts | 10 of 10 outside the concept (L1 3, L2 5, L3 7-8). The draft had 4, 5, 6, 7, 8, 9, 9, 10, 11, 12 |
| Shadow choices | 6 of 6 above the concept: the draft had 5 to 8 choices |
| Word banks | All words fit their grids; no US/UK spelling splits. FISH sits inside STARFISH (it would be found twice). Blocked words inside real words: SHEEP (PEE), SHELL (HELL), CHEETAH (HATE), ACACIA (CACA), COMPASS (ASS). These are allowed because they are inside the listed word; the checker rejects them anywhere else |
| Mazes, dot-to-dots, spot pictures | The draft only describes them; it cannot be checked for one answer. The scripts make and prove them (Part B) |

### Changes made because of Part A (now in `build/spec.py` and `manuscript/manuscript-v2.md`)

| Item | Draft | Now | Why |
|---|---|---|---|
| Spot counts S1-S10 | 4, 5, 6, 7, 8, 9, 9, 10, 11, 12 | 3, 3, 5, 5, 5, 7, 7, 8, 8, 8 | concept levels |
| Find-and-count | 6, 8, 10, 12, 14, 16, 18, 24 | 4 snails, 5 eggs, 8 shells, 10 frogs, 12 zebras (now L3), 15 cones (now L3), 18 lizards, 20 seals | concept limits |
| Shadow choices | 5, 6, 6, 7, 7, 8 | 4, 4, 5, 5, 5, 5 | concept levels |
| Seaside word list | FISH | ROCK | FISH inside STARFISH |
| Savanna word list | BABOON | WILDEBEEST | G1 brief fact table (sourced animals only) |
| Desert | beetle; PALM; date palms in the spot scene | ant; OASIS; no date palms | G1 brief fact table |
| S9 dot-to-dot / shadow | walrus 55 dots / polar bear shadow | polar bear 55 dots / walrus shadow | a walrus outline fits only 46 dots 6 mm apart |
| S10 calm page | child and adult with a telescope | telescope, moon, stars, planet, tree, house, Glim | the code draws no people |

## Part B. Every generated puzzle, proved by script

Each puzzle is made from a fixed seed and saved only if its checker passes. `build/test_all.py` re-checks all 90 saved answer-bearing puzzles and shows each checker catches a deliberately broken one (a maze with an extra gap, a word written twice, a blocked word in the filler, a sudoku with two solutions, a wrong difference count, an extra count target, dots 1 mm apart, two right shadows, a wrong pattern answer): all caught.

How each type is checked:
- **Maze:** the passages form a tree (passages = cells - 1, all cells joined), a breadth-first search finds the path, and a depth-first count finds exactly 1 path from start to finish.
- **Word search:** every listed word is searched in all 8 directions and found exactly once, in a direction the instruction allows, at the cells the answer key circles. The blocklist (88 words) is searched along every line in all 8 directions; a hit is allowed only inside a listed word.
- **Picture sudoku:** a solver counts solutions and stops at 2; each puzzle has exactly 1.
- **Pattern:** the shortest repeat is found from the pictures shown; at least two full repeats are shown, and every possible shorter repeat gives the same answer.
- **Find and count:** the targets are counted in the data and no two pictures overlap.
- **Shadow match:** each choice is drawn as a filled silhouette; exactly one matches the picture pixel for pixel, and every pair of choices differs by at least 3% of the shape.
- **Spot the difference:** both panels are drawn to pixels and compared; the number of changed areas equals the stated number, each is at least 10 pt across, and no two changes are within 8 pt (added after the after-layout check found a tree added where a building was removed in the City scene; see Part C).
- **Dot-to-dot:** dot count as stated, no two dots closer than 6 mm, no number label on a dot or another label.

## Part C. After layout, checked on the printed PDF

`build/postcheck.py` reads the finished PDF, not the data:
- **22 mazes:** each page is drawn at 150 dpi and every wall is read from the pixels; the rebuilt maze is the same as the data, a tree, with exactly 1 path, an open entrance and exit and a closed outer wall. 22 of 22 PASS.
- **10 spot-the-difference pages:** both panels drawn at 300 dpi and compared; every changed pixel lies at one of the answer-key places, and every answer-key place shows a change. 10 of 10 PASS.
- **16 dot-to-dots:** smallest gap on the printed page 6.0 mm or more. 16 of 16 PASS.
- **12 word searches:** the letters in the PDF text match the checked grid. 12 of 12 PASS.

**What went wrong first (kept honest):** the first after-layout run found the City spot-the-difference had a tree added on the spot where a building had been removed. The data check had counted 7 areas, but a child would see one change. The rule "no two changes within 8 pt" was added to the checker, all 100 pages were made again from the same seeds, and the City page now passes. The checker's method was also changed twice on 16 Dec (pixel alignment, then answer-key places) because rounding between the two panels produced false extra areas; both changes are in `build/postcheck.py`.

## Every puzzle

Page numbers are from the built PDF.

| Page | Item | Activity | Level | Answer | Proof |
|---|---|---|---|---|---|
| 5 | S1.01 | Maze | L1 | one path, 23 cells long | solver: tree + BFS + path count = 1 |
| 6 | S1.02 | Dot-to-dot | L1 | 10 dots, wateringcan | smallest dot gap 6.0 mm or more |
| 7 | S1.03 | Spot the difference | L1 | 3 differences | pixel diff = stated count; changes 8 pt apart |
| 8 | S1.04 | Patterns | L1 | flower | repeat of 2; every shorter repeat gives the same answer |
| 9 | S1.05 | Find and count | L1 | 4 snail | counted in data; no overlaps |
| 10 | S1.06 | Picture sudoku | L1 | 4x4, 10 pictures given | solution count = 1 |
| 11 | S1.07 | Maze | L1 | one path, 19 cells long | solver: tree + BFS + path count = 1 |
| 12 | S1.08 | Dot-to-dot | L1 | 15 dots, snail | smallest dot gap 6.0 mm or more |
| 15 | S1.09 | Maze | L1 | one path, 35 cells long | solver: tree + BFS + path count = 1 |
| 13 | S1.10 | Calm page | L1 | garden | colouring page, no answer |
| 16 | S2.01 | Maze | L1 | one path, 27 cells long | solver: tree + BFS + path count = 1 |
| 17 | S2.02 | Dot-to-dot | L1 | 15 dots, hen | smallest dot gap 6.0 mm or more |
| 18 | S2.03 | Spot the difference | L1 | 3 differences | pixel diff = stated count; changes 8 pt apart |
| 19 | S2.04 | Patterns | L1 | leaf | repeat of 3; every shorter repeat gives the same answer |
| 20 | S2.05 | Find and count | L1 | 5 egg | counted in data; no overlaps |
| 21 | S2.06 | Finish the picture | L1 | barn (trace) | drawing page, no single answer |
| 22 | S2.07 | Maze | L2 | one path, 37 cells long | solver: tree + BFS + path count = 1 |
| 23 | S2.08 | Word search | L2 | COW, PIG, HEN, DUCK, SHEEP, BARN | each word exactly once (8 directions); blocklist clean (inside a word only: PEE) |
| 24 | S2.09 | Dot-to-dot | L2 | 20 dots, tractor | smallest dot gap 6.0 mm or more |
| 25 | S2.10 | Maze | L2 | one path, 67 cells long | solver: tree + BFS + path count = 1 |
| 26 | S3.01 | Maze | L2 | one path, 29 cells long | solver: tree + BFS + path count = 1 |
| 27 | S3.02 | Dot-to-dot | L2 | 25 dots, dolphin | smallest dot gap 6.0 mm or more |
| 28 | S3.03 | Spot the difference | L2 | 5 differences | pixel diff = stated count; changes 8 pt apart |
| 29 | S3.04 | Find and count | L2 | 8 shell | counted in data; no overlaps |
| 30 | S3.05 | Shadow match | L2 | A of 4 | one exact match; others differ by 3% or more |
| 31 | S3.06 | Picture sudoku | L2 | 4x4, 8 pictures given | solution count = 1 |
| 32 | S3.07 | Maze | L2 | one path, 73 cells long | solver: tree + BFS + path count = 1 |
| 33 | S3.08 | Word search | L2 | CRAB, SHELL, ROCK, GULL, BOAT, STARFISH | each word exactly once (8 directions); blocklist clean (inside a word only: HELL) |
| 34 | S3.09 | Dot-to-dot | L2 | 30 dots, shell | smallest dot gap 6.0 mm or more |
| 35 | S3.10 | Finish the picture | L2 | shell (dots) | drawing page, no single answer |
| 36 | S4.01 | Maze | L2 | one path, 57 cells long | solver: tree + BFS + path count = 1 |
| 37 | S4.02 | Dot-to-dot | L2 | 30 dots, toucan | smallest dot gap 6.0 mm or more |
| 38 | S4.03 | Spot the difference | L2 | 5 differences | pixel diff = stated count; changes 8 pt apart |
| 39 | S4.04 | Patterns | L2 | flower | repeat of 3; every shorter repeat gives the same answer |
| 40 | S4.05 | Find and count | L2 | 10 frog | counted in data; no overlaps |
| 41 | S4.06 | Picture sudoku | L2 | 4x4, 8 pictures given | solution count = 1 |
| 42 | S4.07 | Maze | L2 | one path, 77 cells long | solver: tree + BFS + path count = 1 |
| 43 | S4.08 | Word search | L2 | FROG, LEAF, ANT, SLOTH, TOUCAN, JAGUAR | each word exactly once (8 directions); blocklist clean |
| 44 | S4.09 | Dot-to-dot | L2 | 35 dots, sloth | smallest dot gap 6.0 mm or more |
| 45 | S4.10 | Calm page | L2 | rainforest | colouring page, no answer |
| 47 | S5.01 | Maze | L2 | one path, 47 cells long | solver: tree + BFS + path count = 1 |
| 48 | S5.02 | Dot-to-dot | L2 | 35 dots, giraffe | smallest dot gap 6.0 mm or more |
| 49 | S5.03 | Spot the difference | L2 | 5 differences | pixel diff = stated count; changes 8 pt apart |
| 50 | S5.04 | Patterns | L2 | giraffe | repeat of 4; every shorter repeat gives the same answer |
| 51 | S5.05 | Find and count | L3 | 12 zebra | counted in data; no overlaps |
| 52 | S5.06 | Picture sudoku | L3 | 6x6, 14 pictures given | solution count = 1 |
| 53 | S5.07 | Maze | L3 | one path, 145 cells long | solver: tree + BFS + path count = 1 |
| 54 | S5.08 | Word search | L3 | LION, ZEBRA, GIRAFFE, ELEPHANT, OSTRICH, BUFFALO, HYENA, WILDEBEEST, CHEETAH, ACACIA | each word exactly once (8 directions); blocklist clean (inside a word only: CACA, HATE) |
| 55 | S5.09 | Shadow match | L2 | D of 4 | one exact match; others differ by 3% or more |
| 56 | S5.10 | Dot-to-dot | L3 | 40 dots, ostrich | smallest dot gap 6.0 mm or more |
| 57 | S6.01 | Maze | L2 | one path, 99 cells long | solver: tree + BFS + path count = 1 |
| 58 | S6.02 | Dot-to-dot | L2 | 40 dots, ibex | smallest dot gap 6.0 mm or more |
| 59 | S6.03 | Spot the difference | L3 | 7 differences | pixel diff = stated count; changes 8 pt apart |
| 60 | S6.04 | Patterns | L3 | cone | repeat of 5; every shorter repeat gives the same answer |
| 61 | S6.05 | Find and count | L3 | 15 cone | counted in data; no overlaps |
| 62 | S6.06 | Picture sudoku | L3 | 6x6, 14 pictures given | solution count = 1 |
| 63 | S6.07 | Maze | L3 | one path, 69 cells long | solver: tree + BFS + path count = 1 |
| 64 | S6.08 | Word search | L3 | IBEX, MARMOT, EAGLE, FOX, HARE, CONE, ROCK, CABIN, PINE, STREAM | each word exactly once (8 directions); blocklist clean |
| 65 | S6.09 | Dot-to-dot | L3 | 45 dots, eagle | smallest dot gap 6.0 mm or more |
| 66 | S6.10 | Finish the picture | L3 | cabin_sym (grid) | drawing page, no single answer |
| 67 | S7.01 | Maze | L3 | one path, 57 cells long | solver: tree + BFS + path count = 1 |
| 68 | S7.02 | Dot-to-dot | L3 | 45 dots, bus | smallest dot gap 6.0 mm or more |
| 69 | S7.03 | Spot the difference | L3 | 7 differences | pixel diff = stated count; changes 8 pt apart |
| 70 | S7.04 | Patterns | L3 | bicycle | repeat of 4; every shorter repeat gives the same answer |
| 71 | S7.05 | Word search | L3 | BUS, BIKE, TRAIN, TRUCK, TAXI, BRIDGE, ROAD, LAMP, BENCH, CLOCK | each word exactly once (8 directions); blocklist clean |
| 72 | S7.06 | Picture sudoku | L3 | 6x6, 14 pictures given | solution count = 1 |
| 73 | S7.07 | Maze | L3 | one path, 161 cells long | solver: tree + BFS + path count = 1 |
| 74 | S7.08 | Word search | L3 | TREE, FLOWER, FOUNTAIN, STATUE, GATE, DOOR, WINDOW, ROOF, SHOP, PIGEON | each word exactly once (8 directions); blocklist clean |
| 75 | S7.09 | Shadow match | L3 | D of 5 | one exact match; others differ by 3% or more |
| 76 | S7.10 | Finish the picture | L3 | clocktower (grid) | drawing page, no single answer |
| 77 | S8.01 | Maze | L3 | one path, 97 cells long | solver: tree + BFS + path count = 1 |
| 78 | S8.02 | Dot-to-dot | L3 | 50 dots, camel | smallest dot gap 6.0 mm or more |
| 79 | S8.03 | Spot the difference | L3 | 8 differences | pixel diff = stated count; changes 8 pt apart |
| 80 | S8.04 | Patterns | L3 | ant | repeat of 5; every shorter repeat gives the same answer |
| 81 | S8.05 | Find and count | L3 | 18 lizard | counted in data; no overlaps |
| 82 | S8.06 | Picture sudoku | L3 | 6x6, 14 pictures given | solution count = 1 |
| 83 | S8.07 | Maze | L3 | one path, 161 cells long | solver: tree + BFS + path count = 1 |
| 84 | S8.08 | Word search | L3 | CAMEL, FOX, LIZARD, ANT, JERBOA, SCORPION, OASIS, ROCK, DUNE, SNAKE | each word exactly once (8 directions); blocklist clean |
| 85 | S8.09 | Shadow match | L3 | A of 5 | one exact match; others differ by 3% or more |
| 86 | S8.10 | Word search | L3 | TENT, HAT, BOOT, MAP, FLASK, ROPE, TRACK, BAG, COMPASS, BINOCULARS | each word exactly once (8 directions); blocklist clean (inside a word only: ASS) |
| 87 | S9.01 | Maze | L3 | one path, 221 cells long | solver: tree + BFS + path count = 1 |
| 88 | S9.02 | Dot-to-dot | L3 | 55 dots, polarbear | smallest dot gap 6.0 mm or more |
| 89 | S9.03 | Spot the difference | L3 | 8 differences | pixel diff = stated count; changes 8 pt apart |
| 90 | S9.04 | Find and count | L3 | 20 seal | counted in data; no overlaps |
| 91 | S9.05 | Shadow match | L3 | D of 5 | one exact match; others differ by 3% or more |
| 92 | S9.06 | Picture sudoku | L3 | 6x6, 14 pictures given | solution count = 1 |
| 93 | S9.07 | Maze | L3 | one path, 219 cells long | solver: tree + BFS + path count = 1 |
| 94 | S9.08 | Word search | L3 | BEAR, WALRUS, SEAL, FOX, OWL, HARE, TUSK, FLIPPER, ICEBERG, FISH | each word exactly once (8 directions); blocklist clean |
| 97 | S9.09 | Finish the picture | L3 | owl (grid) | drawing page, no single answer |
| 95 | S9.10 | Calm page | L3 | polar | colouring page, no answer |
| 98 | S10.01 | Maze | L3 | one path, 287 cells long | solver: tree + BFS + path count = 1 |
| 99 | S10.02 | Dot-to-dot | L3 | 60 dots, telescope | smallest dot gap 6.0 mm or more |
| 100 | S10.03 | Spot the difference | L3 | 8 differences | pixel diff = stated count; changes 8 pt apart |
| 101 | S10.04 | Patterns | L3 | moon | repeat of 5; every shorter repeat gives the same answer |
| 102 | S10.05 | Word search | L3 | STAR, MOON, COMET, PLANET, ROCKET, ROVER, CRATER, EARTH, SATURN, ASTEROID | each word exactly once (8 directions); blocklist clean |
| 103 | S10.06 | Shadow match | L3 | C of 5 | one exact match; others differ by 3% or more |
| 104 | S10.07 | Maze | L3 | one path, 305 cells long | solver: tree + BFS + path count = 1 |
| 105 | S10.08 | Word search | L3 | TELESCOPE, TRIPOD, CHAIR, LAMP, BAG, HELMET, BOOT, DISH, CAMERA, SATELLITE | each word exactly once (8 directions); blocklist clean |
| 106 | S10.09 | Finish the picture | L3 | rocket (grid) | drawing page, no single answer |
| 107 | S10.10 | Calm page | L3 | night | colouring page, no answer |
Result: 100 of 100 activities checked. 90 have one right answer, proved by script before and after layout; 6 drawing pages and 4 calm pages have no single answer by design.
