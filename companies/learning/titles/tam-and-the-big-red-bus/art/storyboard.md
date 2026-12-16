# Storyboard (G4, in words): Tam and the Big Red Bus

Illustrator: lantern-learning-illustrator (AI agent). Date: 2026-12-13. **v2, 2026-12-16 (done by Claude Duet acting as lantern-learning-illustrator):** G4 v1 written conditions closed (see `G4-submission-v2.md`): noise never at anyone's ear, only the speaker's mouth open, Tam's cornrows, flour leaves features visible, Nandi flame tree replaces the acacia, p40 rebuilt for the spine side, fold guides, panorama canvas, Peg spot placement. Lane 7. Aligned with the Book Designer's flatplan (`design/design-spec.md` section 5): same 48 pages, same sides, same layout codes, same lead ink per story. Disagreements are in section 3.
Canvas (from the design spec): page 8.625 x 8.75 in with bleed; **art window = top 5.125 in of trim + 0.125 in bleed top and outside** (2588 x 1575 px at 300 ppi); text panel (Paper, bottom 3.375 in) is never painted under. Faces, hands and Peg stay 0.5 in from the spine and 0.5 in below the top trim. Text always sits in the panel, so "where text sits" below means which panel lines the picture must match. **Every canvas carries a GUIDES layer (not printed) with the trim, the 0.125 in bleed, the spine line and a dashed line 0.5 in in from the spine;** nothing that matters (face, hand, Peg, door, words-matching object) crosses the dashed line. Panorama canvas: **5175 x 1575 px** (17.25 x 5.25 in, both art windows plus outside bleeds), fold line on the GUIDES layer at the centre. Speaker rule on every page: **only the person who speaks has an open mouth;** listeners' mouths are closed (smile, giggle or frown).

Layout codes: **W** wide establishing, **M** mid shot at Tam's eye level (hero in a third), **C** close-up crop, **S3** strip of panels, **V** vignette on Paper, **P** panorama across the fold, **T** picture-only thought bubbles, **J** joke page (biggest, simplest). Hero position: L3 = left third, R3 = right third, sm = small in wide scene.

## 1. Thumbnail grid (whole book, spreads left|right)
```
 [  --  | 1 V  ]  [ 2 -- | 3 -- ]  [ 4 chart| 5 W  ]  [ 6 M  | 7 C  ]
                                    S1 yellow ----------------------->
 [ 8 S3 | 9 M  ]  [10 J  |11 RIA]  [12 P==========13 ]  [14 T  |15 M  ]
                                    S2 green ------------------------>
 [16 C  |17 J  ]  [18 RIA|19 W  ]  [20 M  |21 C  ]  [22 S3 |23 M  ]
                          S3 red/yellow ----------------------------->
 [24 J  |25 RIA]  [26 W  |27 C  ]  [28 M  |29 S3 ]  [30 V  |31 J  ]
                   S4 paper/flour -------------------------------->
 [32 RIA|33 W  ]  [34 P==========35 ]  [36 M  |37 H  ]  [38 J  |39 RIA]
          S5 green ---------------------------------------------->
 [40 W  |41 C  ]  [42 M  |43 C  ]  [44 S3 |45 J  ]  [46 RIA|47 key]  [48 V | -- ]
 S6 red ----------------------------------------------->
Each page:  +-----------+  art window 5.125 in
            |   ART     |
            +-----------+
            |  PANEL    |  Paper text panel 3.375 in, same every page
            +-----------+
```
Spread layout pairs never repeat back to back (e.g. M|C at 6-7, S3|M at 8-9, J|RIA at 10-11, P at 12-13, T|M at 14-15, ... W|C at 40-41, M|C at 42-43, S3|J at 44-45). No layout runs on more than two pages in a row. Scale changes at every page turn inside a story.
**B7 count:** Tam centred and front-facing on 0 of 36 story pages (limit 9).

## 2. Page by page
| pp | Side | Text (panel) | Layout | Composition and viewpoint | Turn / note |
|---|---|---|---|---|---|
| 1 | R | Title | V | Peg alone, side view, small, on Paper | |
| 5 | R | S1 p1 Tam naps | W, Tam sm L3 | Sunny room from doorway height: mat on floor left, Tam asleep mouth open; window right with Peg asleep on sill in the same pose. Three bg elements: window, mat, low shelf. Sun yellow wall | |
| 6 | L | Dad taps a pan | M, Dad R3 | Eye level at mat. Dad crouched right, grinning, spoon on pan held a step away at the foot of the mat (never by Tam's ear); 3 curved sound lines (no letters). Spine side (right): Dad's face and hands 0.5 in clear of the dashed guide; Peg in window, eyes popped | |
| 7 | R | Tam is mad. "Dad!" | C, Tam L3 | Tam cropped at waist, sitting bolt upright, arms folded, mouth open (she is shouting; no bubble). Dad's hand and pan just in frame right | turn |
| 8 | L | Dad sits / sips / naps | S3 | Three equal panels, Paper gutters 4 mm, camera fixed: chair; sip; asleep, cup tilting. Panel 3: Tam in doorway left, pan behind back. Peg on chair back in all three | panels match lines 1-3 |
| 9 | R | Tam taps a pan / tin / Dad is mad! | M, Tam L3, Dad R3 | Pan and plain biscuit tin on a low side table beside the sofa; Tam taps each with a wooden spoon (mouth closed, concentrating); nothing near Dad's ear; Dad upright, arms folded, mirror of p7. Peg flapping on chair back | turn: joke next |
| 10 | L | Tam naps / Dad naps / Nan taps a pan! | J | Sofa low left with Tam and Dad asleep leaning together; Nan big, R3, in doorway with the biggest pan, spoon raised; Peg on her shoulder, eyes on the pan. Flat Sun yellow ground, nothing else | joke |
| 12-13 | L-R | S2 p1 dig / p2 pit, pot | P | Nan's plot across the spread, horizon high. Left page: Nan with hoe among sukuma wiki rows (R15), Peg scratching behind. Right page: Tam's spade on the pot rim, Tam pointing back to Nan (calling, mouth open). Fold falls on soil, no figure within 0.5 in. Each half reads alone (ebook) | |
| 14 | L | Is it a map / tin can / dog? | T, Tam L3 low | Three picture-only bubbles left to right in line order: map (dotted path to a star, no X), tin can (plain), dog. Nan and Tam lifting the pot; a ginger ear over the rim for the reader only | |
| 15 | R | Tam tips / Nan tips / Tip, tip, tip... | M, low angle | Worm's-eye view from soil level: pot tilted between them, both off-centre, pot mouth facing away (we cannot see in) | pause on the turn |
| 16 | L | It is a cat! The cat is mad. | C | Cat close, fur on end, glaring, R3; Tam and Nan leaning back, cropped at frame edge left, laughing. Peg at the far edge, feathers raised. Spine side (right): cat's face 0.5 in clear of the dashed guide | |
| 17 | R | The cat digs... Tam sits in the pot | J | Cat curled asleep in the pit left; Tam in the big pot right, knees up, shrugging; Peg on the rim; Nan laughing small behind. Flat Hill green ground | joke |
| 19 | R | S3 p1 red cap, sun | W, Dad sm R3 | Yard, bench, big yellow sun disc (flat, no rays glow); Dad putting on red cap; newspaper as plain grey line blocks; Peg pecking at the yard edge | |
| 20 | L | Peg runs up / Up, up, up! / sits on cap | M | Dad on bench R3; Peg once, settling on the cap; a dashed motion path from the ground up his leg, arm and shoulder (see 3.2). Spine side (right): Dad's face and Peg 0.5 in clear of the dashed guide | |
| 21 | R | "Get up, Peg!" / Peg sits... | C | Dad's face cross-eyed looking up, mouth open (he is speaking), Peg asleep on cap; Tam entering at left edge, giggling with mouth closed (hand over mouth) | turn |
| 22 | L | Tam tugs / Dad tugs / Peg pecks | S3 | Panel 1 Tam tugs the peak; 2 Dad tugs the back; 3 cap comes off with Peg still on it, Peg pecking the air near fingers (no contact) | panels match lines |
| 23 | R | nuts in a cup / Peg runs to the nuts | M, Tam L3 | Cap on ground centre-left, Tam pouring groundnuts at left, Peg running right, Dad bare-headed relieved in background | turn |
| 24 | L | Dad gets the cap... Peg is on top! | J | Dad big, smug, cap pulled on; Peg settled on top; Tam laughing small at bottom left by the empty cup. Flat Sun yellow ground, Bus red cap the focus | joke |
| 26 | L | S4 p1 big bag / tub / "I can fill the tub!" | W | Nan's kitchen side-on: table, fridge with Peg on top, window. Nan lifting plain flour bag; Tam holding tub, mouth open. No oven, no stove | |
| 27 | R | Tam tips the bag. Puff! | C | Flour cloud as a Paper shape with lumpy line, Tam's eyes and cornrows (yellow beads) peeking through; Peg's tail just visible on table edge | |
| 28 | L | Peg hops up / pecks / Puff! x3 | M, Peg R3 | Peg on the table pecking the bag, three cloud shapes in a rising row; Nan's hand reaching in from left edge | |
| 29 | R | Peg / Tam / Nan is a mess | S3 | Three portraits, same framing, each floury: Paper flour patches on cheeks, nose and hair, eyes, eyebrows, nose and mouth always clearly visible (never a blank white face); Peg (red comb and wattles, yellow beak still show), Tam, Nan (wrap motifs still show), Nan laughing | portraits match lines |
| 30 | L | pat the buns / sets buns in a tin | V | Hands, dough balls and bun tin floating on Paper, top-down. No hot surface | |
| 31 | R | A bun. x3 / A bun? / No! A hen! | J | Bun tin close, four cups left to right, three buns then floury Peg with one eye open; the four cups match panel lines 1-4, line 5 (No! A hen!) is the reveal; Tam's finger from the right | lines read in cup order |
| 33 | R | S5 p1 A big hill! / "Go, Dad, go!" | W, figures sm | Hill from its foot: path rising right to a Nandi flame tree on the top (rounded crown, Hill green leaves, flowers Bus red with Sun yellow edges: R26). Dad's mouth closed (Tam is the one shouting). Tam running ahead, Dad behind with Peg clinging to his shirt back, small but clear | |
| 34-35 | L-R | p2 Up, up, up / p3 Dad sits on a rock | P | Path climbs left to right across the fold. Left: Tam ahead (L3), Dad red-faced behind, Peg on his back looking at view. Right: Dad flopped on rock, fanning, Peg on his shoulder behind his head; 1.2 in clear of fold | |
| 36 | L | Tam tugs Dad up | M | Tam leaning back pulling both his hands, side view; Dad's mouth closed (puffing cheeks), Peg on Dad's back again | |
| 37 | R | gets to the top / And Peg the hen? | H (high, wide) | Summit seen from above and behind: town small below (roofs as simple blocks, no signs), Tam arms up, Dad bent, Peg half hidden by his shoulders | question on the turn |
| 38 | L | Peg sits on Dad! | J | Dad standing, turned away from us; Peg big on his back, fresh; Tam pointing and laughing. Flat Hill green ground; big Paper panel below (one line) | joke |
| 40 | L | S6 p1 sit and sit / Bip! Bip! / big red bus | W, figures sm R3 | Street from the kerb. **Outside half (left):** shelter (roof + bench, no sign: 3.3) at L3 with Nan (basket) and Tam sitting, Peg under the bench. **Spine half (right):** the bus enters from the spine side, side-on, **facing left**, near (left, kerb) side with its door toward us (Kenya drives on the left: 3.8). Bus nose, door, windscreen and Ken all at least 0.5 in clear of the dashed spine guide; only the rear of the bus may run to the inside trim. Decoration patterns only (stripes, stars, wave band, rosettes; no animals, no words) | |
| 41 | R | Nan gets on / Tam gets on / Peg gets on! | C | Close on the open front door from the kerb: Nan's foot on the step, Tam holding her hand, Peg hopping up behind; Ken waving from his seat, seen through the door; two seated passengers turning to look, room to spare. Spine side (left): Ken's face and the door edge 0.5 in clear of the dashed guide | |
| 42 | L | "No, Peg! Get off the bus!" / hops on to Ken | M, Tam L3 | Inside, looking forward down the aisle: Tam (mouth open, pointing), Peg mid-hop from seat back to Ken; doors open, view of the stop outside | |
| 43 | R | Ken runs the bus / not mad / hen hat | C | Ken turned round in his seat, laughing, hands off wheel, Peg sitting on his cap; passengers laughing at edge | |
| 44 | L | pops Peg into his cap / sit / huffs up the hill | S3 (2 panels) | Panel 1: cap upside down on empty front seat, Peg in it; Tam and Nan seated. Panel 2: bus small on the story 5 hill, same Nandi flame tree; a Paper road strip and Line ink between red bus and green hill (colour-blind rule) | |
| 45 | R | Ken taps... "Peg runs the bus!" | J | Bus parked at market (fruit pyramids, folded cloth, no signs), seen from inside: Peg pecking the horn on the dashboard, Ken laughing with mouth closed, his hand just lifted off the horn; Tam and Nan standing at the open door, Nan holding Tam's hand, Tam pointing and shouting (only Tam's mouth open) | joke |
| 48 | L | About | V | Peg asleep in Ken's cap on Paper | |
Read-it-again pages (11, 18, 25, 32, 39, 46): one small wordless Peg spot, each a different pose (asleep, scratching, on a cap, floury, on a back, pecking a button). Each spot about 1.5 in across, in the bottom outside corner, 0.5 in inside the trim on both edges, clear of the text block (design spec section 5). Page 47: six tiny wordless thumbnails for the "Where is Peg?" key.

## 3. Notes and disagreements with the flatplan
1. **Speech bubbles:** I agree with the Book Designer (spec 11): no bubbles; speaker shown by open mouth, pose and pointing. Manuscript art notes that ask for bubbles are overridden by the lane; Subject Expert to confirm.
2. **p20 "three ghost positions":** three Pegs in one picture can read as three hens (B10/B12 confusion, and the words say one Peg). I propose one Peg on the cap with a dashed motion path. Layout stays M.
3. **p40 bus-stop pictogram:** the manuscript and spec allow a bus pictogram sign; the lane says no signs at all. I drop the sign: bench, roof and the arriving bus make the stop clear. **Settled at G4 v1** (Subject Expert and Book Designer agreed; manuscript v3 now says no sign).
4. **p37 layout:** the spec's section 4 says W only at story start, but the flatplan uses W at p37. I relabel it **H** (high wide view) so the rule holds; same content. Book Designer to agree.
5. **Peg on every story page** (manuscript rule), including C pages where the flatplan does not mention her (p27, p16): small, at the edge, never adding plot.
6. **Cover angle:** the spec's "slightly three-quarter" front would show a number plate. I propose pure side-on (see `art-briefs.md`).
8. **S6 p1-2 panorama (40-41) does not work as drawn in the flatplan.** Kenya drives on the left, so the bus door is on its left side. For the reader to see the door and the boarding, the bus must face **left** on the page. A bus pulling in left to right across the fold would show its off side, and the boarding on p41 would be on the hidden side or at the fold. I propose p40 **W** (shelter right, bus arriving from the right edge) and p41 **C** (close on the door). The book then has 2 panoramas, not 3. Book Designer to agree or propose another fix; Kenyan reader to confirm door side. **v2:** Book Designer agreed at G4 v1 on condition that p40 keeps the bus's front clear of the spine; done above (bus enters from the spine side, front at least 0.5 in from the fold). Kenyan reader still to confirm the door side (Mr P's list).
9. All else matches: page sides, panoramas 12-13 and 34-35, lead inks, fold clearance, J on every last page.

10. **Tree (v2):** the flat-topped acacia (old R14) is replaced by the Nandi flame tree (*Spathodea campanulata*), indigenous to Kenya and planted as an avenue tree (ICRAF, R26). Its rounded crown does not read as savanna postcard, and its flowers sit inside the palette (Bus red with Sun yellow edges, no new ink).
