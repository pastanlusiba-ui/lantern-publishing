# AI log: Our Solar System, Planet by Planet

| Date | Item | Tool | What the tool did | What a person or checker changed |
|---|---|---|---|---|
| 2026-12-13 | Manuscript v1 text (spreads 1-20, fact boxes, glossary, quiz) | ChatGPT (Mr P's ChatGPT Plus) | Wrote all text. Chat: https://chatgpt.com/c/6b1e4353-63e4-83ea-954d-ab63523017a2. Original saved as manuscript/manuscript-v1-chatgpt.md | Nothing rewritten |
| 2026-12-13 | Facts in manuscript v1 | Acacia Lantern Discover Expert Researcher (Claude, AI agent) | Checked facts against NASA/JPL/IAU pages; wrote research/fact-check-v1.md; made 7 minimal fixes in manuscript/manuscript-v1.md (Sun miles, Venus temperature, Moon width, Ceres width, Mars and Pluto car times, quiz tag); added [TO VERIFY] marks to unchecked claims | Facts checked by Claude; no human has reviewed yet |
| 2026-12-16 | Provenance check of manuscript-v1.md (done by Claude Duet acting as lantern-discover-writer) | Script (exact sentence match) | Compared manuscript-v1.md with manuscript-v1-chatgpt.md | Finding: manuscript-v1.md is ChatGPT's "PART E" revised manuscript, "PART F" glossary and "PART G" sources, with only the Researcher's 7 fixes listed in the row above and moved [TO VERIFY] tags. Its header still says "not yet checked". No person or Claude role rewrote the prose before 16 Dec |
| 2026-12-16 | G1 fact table (done by Claude Duet acting as lantern-discover-researcher) | Claude (WebFetch of NASA/ESA/JPL pages) | Checked all 149 fact lines of v1 against NASA/ESA; research/g1-brief-v1.md | 2 wrong (Venus temperature 475°C/900°F, now about 470°C/870°F; "rules for naming planets", now rules for what counts as a planet); 29 reworded for rounding; 9 moon-count lines added; all 19 [TO VERIFY] tags cleared except the spread 18 consultation |
| 2026-12-16 | manuscript-v2.md (done by Claude Duet acting as lantern-discover-writer) | Claude, small edits only | Applied every G1 fix (fact boxes, moon counts with dated line on p2 and p47, Venus, Olympus Mons, Neptune winds and twilight line, IAU wording, Pluto, car times); small opening-variety edits on spreads 7, 12, 15, 18; cut "Constellation" and "Galaxy" from the glossary. Change log at the end of manuscript-v2.md | Word for word from ChatGPT v0 (exact sentence match, script /tmp check, 3+ word sentences): main text 95 of 106 sentences; with fact boxes 182 of 237. Per spread (main text): S1 7/8, S2 5/5, S3 6/6, S4 5/5, S5 5/5, S6 5/5, S7 4/6, S8 6/6, S9 5/5, S10 5/5, S11 6/6, S12 2/5, S13 2/5, S14 5/6, S15 3/3, S16 4/4, S17 6/6, S18 5/6, S19 6/6, S20 3/3. Fails voice-lanes section 1 (more than about one kept line per spread). Not rewritten by Claude: Mr P's drafting split sends substantial rewrites to ChatGPT |
| 2026-12-16 | Beat sheet and ChatGPT tasks (done by Claude Duet acting as lantern-discover-writer) | Claude | manuscript/beat-sheet-v1.md (spread plan, opening types, facts allowed by G1 row); chatgpt-tasks.md tasks 1-4 (task 4 = fresh rewrite from the beat sheet; 1 = p47; 2 = p48; 3 = spread 18 fallback) | Waiting for the coordinator to run them in ChatGPT. Every answer to be checked and logged here before use |

| 2026-12-16 | G4 written package (done by Claude Duet acting as lantern-discover-illustrator and lantern-discover-book-designer) | Claude | Wrote art/character-sheets.md, art/storyboard.md, art/references.md, art/prompts/chatgpt-image-prompts.md (26 prompts) and design/design-spec.md | No images made yet. Every image the coordinator makes from these prompts is AI-generated (ChatGPT) and gets its own row here: file, prompt code, date, what was changed, check result |
Note on file path: the v0 is kept at manuscript/manuscript-v1-chatgpt.md (with the full chat in drafts/chatgpt-transcript.md), not drafts/v0-chatgpt.md as voice-lanes section 1 names. All records cite the manuscript/ path, so it stays.

Disclosure note (updated 2026-12-16): Mr P's creation policy (15 Dec 2026) is that all parts are AI-created with Mr P reviewing. The text is ChatGPT-generated and Claude-checked, so the KDP disclosure is AI-generated text (and AI-generated images when the art is made). This replaces the concept's plan of a person-written, AI-assisted text. No person has written, edited or read this text aloud yet.
Earlier note: all text is AI-generated (ChatGPT) with no human authoring yet. Per hq/policies/ai-and-rights.md this counts as AI-generated for KDP disclosure unless Mr P decides a person writes or rewrites it. Mr P to decide.

## 2026-12-16: ChatGPT task 4 (rewrite), revision round, tasks 1 and 2 (done by Claude Duet acting as lantern-discover-writer)

- Where: ChatGPT Plus in Mr P's Chrome, a new chat for this book only, renamed "Our Solar System, Planet by Planet - Acacia Lantern". Prompts sent as attached text files.
- Task 4: ChatGPT first asked for manuscript-v2's spread 18 text (the brief names it but did not include it). I attached manuscript-v2 and asked it to keep spread 18's names, places and claims word for word and spreads 15, 16, 19 and 20 exactly where the brief says. It then returned all 20 spreads, the opening types and "NEW FACTS WANTED: none". Raw: drafts/v3-chatgpt-task4.md.
- My check of the first reply (script, re-run by me): word ranges all met; no number outside the G1 rows (only 1,000; 2,000 km/h [1,200 mph]; 2006); no banned word, em dash or exclamation mark; openings as planned, no two in a row the same; reused sentences only on spread 18 (asked for) and the spread 19 safety line. But sentence lengths were too even (spread 0.24 of the mean; G3 v1 change 3 asks for more than one third), and spreads 11 and 13 had one everyday comparison each (change 4 asks for two or three).
- Revision round (JOB A) in the same chat, with tasks 1 and 2 (JOB B and C). Raw replies in drafts/v3-chatgpt-task4.md, drafts/task1-p47.md and drafts/task2-p48.md.
- My check of the revision: 103 main-text sentences, mean 11.0 words, spread 4.2 (0.38 of the mean), 23 sentences of 4-6 words, 31 of 15-18, none over 20. Spread 11 now has the sideways ball and the pencil through it plus seawater colour; spread 13 has sorting toys plus the paper heart. Facts checked against the G1 table line by line; I fixed one error: spread 9 said Jupiter's clouds wrap around "the planet's surface", and Jupiter has no solid surface (G1 9.x "no solid surface"; NASA Jupiter facts). Spread 13 ran to 75 words (limit 70): trimmed to 70 and "In pictures," restored. Spread 12 uses ChatGPT's first opening line (its second, "is a speed Neptune's winds can exceed", reads badly aloud).
- Kept lines vs manuscript v0, v1 and v2: 5 of 103. Spread 2 "Plants use sunlight to make food." (allowed, about one per spread); spread 18 three lines (asked for, claims must stay exact); spread 19 safety line (asked for).
- Page 47: 76 words (50-80), says only the four required points; no web address. Page 48: 45 words (40-60), no claims of awards, experts or how the book was made. Both pass.
- Also fixed: page 47's sources line in v2 printed "science.nasa.gov", which breaks the no-web-addresses rule. Now "NASA (its science website and its Planetary Fact Sheet)".
- Used in: manuscript/manuscript-v3.md.

### 2026-12-16, art starts (done by Claude Duet acting as lantern-discover-illustrator)
- Hippo's art is finished, so an art slot opened (three books in art at once: Worry, Tam, Solar). P1 people model sheet sent in this book's own ChatGPT chat, word for word from art/prompts/chatgpt-image-prompts.md.

## 2026-12-16 P1 people sheet (done by Claude Duet acting as lantern-discover-illustrator)
- Checked: faceless round heads (Figure A shows only the round glasses, as asked), mitten hands, straight tapered limbs; Figure A child with deep brown skin, rounded afro, ochre top, ice-blue trousers, rust sneakers; Figure C child in a manual wheelchair with two large spoked wheels, small front wheels and footrest, wheels on the ground; Figure D adult with deepest brown skin, locs tied back, navy jacket with cream outline, ochre scarf. Row 1 four views each, row 2 five poses each. Halftone on the side away from the light, palette only, no text.
- Fault: ChatGPT repeated row 2 as a third row, cut off at the bottom. Harmless for a reference sheet; only rows 1 and 2 are used. PASS with that note.
- Saved as solar-P1.png (blob 1815687). Sent P2 (planet reference sheet) next.

## 2026-12-16 P2 planet sheet v1 (done by Claude Duet acting as lantern-discover-illustrator and Subject Expert)
- Checked against the fact list: Sun with no face or rays; Mercury cratered; Venus clouds only; Earth with Africa and Europe in the right shapes; Moon maria in place; Mars with a polar cap at the top; Jupiter with the Great Red Spot in the southern half and no rings; Saturn tilted with rings in front at the bottom and behind at the top; Neptune only slightly bluer than Uranus, not royal blue; Pluto with the pale heart; comet tails both pointing right, away from the Sun. All PASS.
- Faults: Uranus's ring is drawn beside the planet and never crosses in front of the disc, which can't happen for a ring round a planet; Saturn's shadow on the rings is unclear and the Cassini Division is faint. FAIL on these three. Fix sent (one sheet, only these three changes).

## 2026-12-16 P2 planet sheet v2 (done by Claude Duet acting as lantern-discover-illustrator and Subject Expert)
- Checked the three fixes: Saturn's shadow now falls on the rings on the right, away from the light; Uranus's ring crosses in front of the disc, as a ring round a planet must; the Cassini Division is still faint but visible. Re-checked every other fact from v1 (no-face Sun, Earth's continents, Great Red Spot in the south, Mars polar cap, Pluto's heart, comet tails pointing right, Neptune not royal blue): all held. PASS.
- Saved as solar-P2.png (blob 2242759). Sent P0 (style frame, spread 7 Mars) next, with the note to use the people and planet sheets as the model.

## 2026-12-16 P0 style frame, spread 7 Mars (done by Claude Duet acting as lantern-discover-illustrator and Subject Expert)
- Checked the image against the brief and the facts: Mars sits wholly in the right half, clear of the centre band; white polar cap at the top; lit from the left with halftone shading on the right; dark surface markings, no canals or faces. Olympus Mons inset in the left half, lower middle, shown as a very broad low shield on a flat plain (it is a shield volcano with gentle slopes, NASA), not a steep cone. Small rusty bicycle pictogram beside the inset. Upper left, both bottom corners and the top right are plain for text; top and bottom eighths plain. No letters, numbers or people. PASS.
- Saved as solar-P0-style-frame.png (blob 1464346).

## 2026-12-16 P3 front cover (done by Claude Duet acting as lantern-discover-illustrator and Subject Expert)
- Checked against the brief and the facts: the Sun's edge as an arc at the left; all eight planets in the right order on a rising curve; Earth shows Asia, Australia and the Pacific; Jupiter's bands with the Great Red Spot in the southern (lower) half; Saturn with wide rings; Uranus on its side with an upright ring; Neptune blue; a dotted band of small rocks between Mars and Jupiter; lit from the left with halftone on the right; top 40% calm deep space; bottom 12% a plain cream band; no text, faces or glow. ChatGPT left out the optional child, which is allowed.
- One fault: Neptune's right edge sits about 2% from the right edge, inside the 5% safe margin (it would survive the 0.125 in trim but sit on the cut line). This is a layout fix, not a redraw: the Book Designer scales the art to about 95% and extends the flat deep-space and cream fields to fill the page. PASS with that layout note.
- Saved as solar-P3-front-cover.png (blob 1041510).
- ChatGPT then said the account is out of image and message usage until 7.35 pm Kampala time; I am waiting rather than paying or switching to the Instant model.

## 2026-12-16 Spread 1, the planet map (done by Claude Duet acting as lantern-discover-illustrator and Subject Expert)
- Tool: ChatGPT image, Solar chat, prompt solar-S1. Image 1774 x 887 (2:1). Downloaded to Mr P's Downloads as solar-S1-v1.png.
- Facts checked against NASA Solar System Exploration planet pages: eight planets in the right order (Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune); Earth shows Africa and Europe; Mars has a polar cap; Jupiter has bands and the Great Red Spot; Saturn's rings pass in front of the planet at the bottom; Uranus's rings stand nearly upright (its tilt is about 98 degrees, NASA); a dotted Kuiper belt beyond Neptune. Uranus and Neptune are drawn in similar pale blues, which fits the 2024 University of Oxford finding that the two are closer in true colour than older images showed.
- Layout: Sun arc cut off at the far left with no face; calm dark upper left for text; top and bottom eighths plain; the centre fold band is clear (Jupiter's left edge just reaches its outer edge, which is acceptable); child A's inset is in the left half standing on Earth; light from the left; no text.
- Weak point: the asteroid belt is a small cluster of rocks after Mars rather than a band. Acceptable at this scale; the text names it.
- PASS. Mr P reviews before layout. Spread 2 sent.

## Spread 2 The Sun v1 — checked 2026-12-16 (done by Claude Duet acting as lantern-discover-illustrator)
- 1536x1024 (to be cropped to 2:1 by removing the top and bottom eighths). Sun disc cut by the left edge, flat ochre and cream with halftone limb darkening and a few sunspots; no face, rays or glow PASS. Sunspots as dark umbra with lighter penumbra matches NASA imagery PASS. Limb darkening (darker edge) matches real solar images PASS.
- Inset lower right: plant pictogram, sun lines and child's arm; measured arm skin #A46234 (asked #A86C42) PASS. Centre band clear PASS. Top-right calm area clear PASS.
- Note: the Sun's lower-left edge is cut flat at about 84% of the height. Layout rule: the bottom-left text panel must sit over that cut so it is never seen. PASS WITH NOTE.
- Verdict: KEEP. Downloaded as solar-S2-v1.png to Mr P's Downloads.

## Spread 3 Mercury v1 — checked 2026-12-16 (done by Claude Duet acting as lantern-discover-illustrator)
- 1536x1024. Mercury whole, grey-brown, heavily cratered, no atmosphere or clouds, lit from the left with halftone on the right PASS (NASA MESSENGER imagery: grey-brown cratered surface, no atmosphere to speak of). Hot thermometer on the day side, cold on the night side matches NASA (about 430 °C day, about -180 °C night) PASS. Calm areas PASS.
- FAIL: the warm thermometer stands inside the fold band (about 52-55% of the width). Fix sent: move only that thermometer right, at least 8% from the centre line.

## S3 Mercury v2 — checked 2026-12-16 (done by Claude Duet acting as lantern-discover-illustrator)
- Warm thermometer now at about 59% of the width, beside Mercury's lower-left (lit) edge; cold thermometer on the dark right side. Middle 10% fold band (45-55%) clear. PASS.
- Planet unchanged from v1 (craters, no atmosphere, lit from the left, halftone on the right). Facts as checked for v1 (NASA: about 430 °C by day, about -180 °C at night). PASS.
- Verdict: KEEP. Downloaded as solar-S3-v2.png. Spread 4 (Venus) sent, with "whole disc" in place of the brief's "cut off by the top edge".

## S4 Venus v1 — checked 2026-12-16 (done by Claude Duet acting as lantern-discover-illustrator)
- Whole disc on the right half, left edge at about 56% of the width (fold band clear); top and bottom at about 24% and 70% of the height (inside the safe three-quarters). Pale cream-yellow cloud bands, no surface, lit from the left, halftone on the right. Matches NASA's description of Venus's thick, pale yellowish cloud cover hiding the surface. Calm areas plain. No text or faces. PASS.
- Note: cloud bands are softly streaked rather than strictly flat; within the tolerance already accepted for S2 and S3.
- Verdict: KEEP. Downloaded as solar-S4-v1.png. Spread 5 (Earth and Moon) sent.

## S5 Earth and Moon v1 — checked 2026-12-16 (done by Claude Duet acting as lantern-discover-illustrator)
- Earth whole disc on the left, right edge at about 44% of the width (fold band clear); 20% to 77% of the height. Africa, Europe, Arabia, Red Sea, Mediterranean, Horn of Africa, Gulf of Guinea bend and Madagascar all in the right shapes and places (checked against a standard world map). Ice-blue oceans, cream cloud swirls, lit from the left.
- Moon about 29% of Earth's width (real ratio about 27%, NASA); lit from the left. Calm areas plain. No text. PASS.
- Verdict: KEEP. Downloaded as solar-S5-v1.png. Spread 6 (Moon and phases) sent with the phase order spelled out (northern-hemisphere convention).

## 2026-12-16 Spread 6 The Moon v1 check (done by Claude Duet acting as lantern-discover-illustrator)
- Phase strip, left to right: new; waxing crescent lit on the right; first quarter right half lit; waxing gibbous dark sliver on the left; full; waning gibbous dark sliver on the right; last quarter left half lit; waning crescent lit on the left. Correct order and lighting as seen from the northern hemisphere (NASA Moon phases page). Layout note for G5: the caption should say the phases look mirrored from the southern hemisphere and tilted near the equator, since many readers are in East Africa.
- Moon disc: dark maria upper left and upper right of centre, rayed crater at lower centre where Tycho sits, rayed crater at left centre where Copernicus sits. Plausible near side. Disc and strip sit right of the fold band (strip starts at about 54% of the width); strip right edge about 4% from the edge, inside the safe area.
- Bootprint pictogram bottom left; calm areas plain. No text, faces or glow.
- Verdict: KEEP. Downloaded to Mr P's Downloads as solar-S6-v1.png. Spread 7 Mars sent.

## 2026-12-16 Spread 7 Mars v1 check (done by Claude Duet acting as lantern-discover-illustrator)
- Mars disc whole, right of the fold band (about 55% to 89% of the width); polar cap at top; Valles Marineris canyon and dark patches drawn; lit from the left with halftone on the right. Bicycle pictogram bottom left. Calm areas plain.
- Fact fault: the Olympus Mons inset has a blue sky. The Martian daytime sky is dusty butterscotch (NASA Mars pages); blue shows only near sunset. A children's science book must not teach a blue Mars sky.
- Verdict: RETURN (1 change: make the inset sky pale ochre, keep everything else). Fix sent.

## 16 Dec 2026, Spread 7 (Mars) v2 (done by Claude Duet acting as lantern-discover-illustrator)
- Asked ChatGPT (Solar chat) to fix only the Olympus Mons inset sky.
- Check: inset sky is now pale butterscotch/ochre, matching NASA's description of the Martian daytime sky (dusty, butterscotch). Disc, polar cap, Valles Marineris, light from the left, bicycle scale icon and the clear centre band are unchanged.
- Verdict: KEEP. Downloaded to Mr P's Mac as solar-S7-v2.png.
- Sent Spread 8 (asteroid belt and Ceres) with the short prompt.

## 16 Dec 2026, Spread 8 (asteroid belt and Ceres) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: asteroids lumpy, of several sizes and widely spaced, which fits NASA's point that the belt is mostly empty space; Ceres round (dwarf planet), grey, larger than the asteroids, with two bright spots in one crater (Occator, as in Dawn images); light from the left, halftone on the right. Centre band, bottom eighth and lower-left calm area are empty; top-right asteroid sits just inside the top crop line (check at G5).
- Verdict: KEEP. Downloaded as solar-S8-v1.png.
- Sent Spread 9 (Jupiter), with a note that Jupiter runs off the right and bottom on purpose but stays clear of the centre band and keeps the Great Red Spot above the bottom crop.

## 16 Dec 2026, Spread 9 (Jupiter) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: cream, ochre and rust belts and zones; Great Red Spot an orange-red oval in the southern (lower) half, wholly above the bottom crop line (bottom edge at about 80% of the height); no rings drawn (Jupiter's faint rings are not visible in ordinary views, so leaving them out is right for this age); one small moon (Ganymede) to the upper left, whole; light from the left, halftone on the right.
- Measured: Jupiter's left limb reaches 54.3% of the width, so it touches the centre band (45-55%) by 0.7% at mid-height. Outline only, no detail. Fix at G5: shift the art about 15 px right (Jupiter already runs off the right edge, the left side is empty sky).
- Verdict: KEEP with that G5 note. Downloaded as solar-S9-v1.png.
- Sent Spread 10 (Saturn and the edge-on inset).

## 16 Dec 2026, Spread 10 (Saturn) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: tilt about 25 degrees, rings with one dark gap (Cassini Division), rings in front of the planet at the bottom and behind it at the top, edge-on inset with the rings as a thin straight line: all right.
- Faults: (1) the bands are bright cream, rust and blue with swirls, like Jupiter; NASA images show Saturn as smooth, pale butterscotch with faint bands, and children compare the two spreads; (2) the planet's shadow on the rings (asked for) is missing; (3) measured, the left ring tip reaches 52.1% of the width, 3% inside the centre band.
- Verdict: RETURN with those three fixes (pale low-contrast bands on both views, add the shadow, move Saturn so the rings start at 58% or more). Nothing downloaded.

## 16 Dec 2026, Spread 10 (Saturn) v2 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: bands now soft butterscotch and cream, low contrast, no blue or rust, on both the main view and the edge-on inset; rings whole with the Cassini Division; rings pass in front of the planet at the bottom; halftone on the right (away from the light).
- Measured: nothing in the centre band; the left ring tip starts at 55.9% of the width (asked 58%, still clear of the 55% band edge).
- The planet's shadow on the rings is only a faint darkening; the G5 designer can deepen that patch with one flat shade if wanted.
- Verdict: KEEP. Saved as solar-S10-v2.png in Mr P's Downloads.

## 16 Dec 2026, Spread 11 (Uranus) prompt note
- The prompt file said the rings stand "like a target", which only happens when a pole faces us; with the axis drawn across the page the rings look like a tall narrow upright ellipse. I changed that line before sending so the picture matches the axis (NASA: Uranus's axis is tilted about 98 degrees).

## 16 Dec 2026, Spread 11 (Uranus) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: pale blue-green, almost featureless disc on the right half; halftone on the right, light from the left; dotted spin axis almost horizontal with a curved spin arrow; thin rings as a narrow upright ellipse at right angles to the axis, matching NASA's description of a planet spinning on its side.
- Measured: nothing in the centre band (nearest detail at 56.8% of the width); calm areas on the lower left and both right corners are empty.
- Verdict: KEEP. Saved as solar-S11-v1.png in Mr P's Downloads. Spread 12 (Neptune) sent.

## 16 Dec 2026, Spread 12 (Neptune) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: greenish-blue disc on the left half, close to Uranus's colour as asked (recent NASA/Oxford work shows the two are similar, not deep royal blue); thin cream cloud streaks and one small dark storm oval; halftone on the right; four flat wind arrows on the right half.
- Measured: planet ends at about 40% of the width, arrows start at about 59%; the centre band is empty. Calm areas (upper right, bottom corners) are empty.
- Verdict: KEEP. Saved as solar-S12-v1.png in Mr P's Downloads.

## 16 Dec 2026, Spread 13 (dwarf planets) prompt note
- Added true relative widths so the line-up is to scale, from NASA diameters: Moon 3,474 km, Pluto 2,377, Eris 2,326, Haumea about 2,100 by 1,070, Makemake about 1,430, Ceres 940 (Moon = 100).

## 16 Dec 2026, Spread 13 (Pluto and the dwarf planets) v1 (done by Claude Duet acting as lantern-discover-illustrator)
- Check: Pluto on the right, reddish-tan with the pale heart-shaped plain (Tombaugh Regio, as in NASA New Horizons images) and darker rough areas; halftone on the right. Line-up in the right order: Moon (grey, cratered), Pluto, Eris, Haumea (egg shape), Makemake, Ceres. Centre band empty; calm areas empty.
- Measured line-up widths against the Moon (= 100): Pluto 77 (true 68), Eris 75 (67), Haumea 78 long (60), Makemake 48 (41), Ceres 32 (27). The small bodies are right relative to each other except Haumea, which is too long; the Moon is about 13% too small.
- Verdict: KEEP the art, with a G5 fix: the line-up sits on flat background, so the book designer enlarges the Moon disc by 13% and shortens Haumea's long axis to 0.88 of Pluto's width before the caption says "to scale". Saved as solar-S13-v1.png.
- Spread 14 (comets) prompt typed into the chat but NOT sent: Chrome disconnected before the send. Next session: check the composer, then send it.

## 17 Dec 2026, Spread 14 (comets and the far edge) (done by Claude Duet acting as lantern-discover-illustrator)
- Chrome back 08:41 Kampala. Prompt found still in the composer, unchanged (1,454 characters, same as js-S14), and sent.
- Art chat is chatgpt.com/c/6b2273fa-f864-83ea-869b-4951be05c260 (the drafting chat 6b1e4353 is separate).
- v1 check: comet nucleus dark and lumpy; curved pale dust tail and straight ice-blue gas tail, both pointing right, away from a Sun to the left (correct: the gas tail points straight away from the Sun, the dust tail curves; NASA comet facts). Diagram: Neptune's orbit circle, Kuiper Belt as a dotted ring beyond it, Oort Cloud as a faint dashed shell (diagrammatic, not to scale; text should say so). Centre band 45-55%: no pixels in band.
- RETURN: Arrokoth drawn as two separate spheres with a gap. Arrokoth is a contact binary: two flattened lobes joined at a narrow neck (NASA New Horizons). One-line fix sent.
- Spread 14 v2 KEEP: Arrokoth now one object, two unequal lobes joined at a neck, smaller. Centre band clear. Saved as solar-S14-v2.png.

## 17 Dec 2026, Spread 15 (How big?) (done by Claude Duet acting as lantern-discover-illustrator)
- Prompt change: the file said "keep every object whole", which clashes with the Sun arc meant to be too big for the door; made the Sun the one exception, and asked for a gap in the row at the fold.
- Size facts used (NASA planetary fact sheet diameters, Earth = 1): Mercury 0.383, Venus 0.949, Mars 0.532, Jupiter 10.97, Saturn 9.14, Uranus 3.98, Neptune 3.86; Sun 109. With Earth = a 2 cm grape: Jupiter 22 cm (soccer ball), Saturn 18 cm (small melon), Uranus and Neptune about 8 cm (small orange), Mars 1 cm (blueberry), Mercury 8 mm (pea), Sun about 2.2 m (taller than a door). The object pairs are right.
- v1 RETURN: Jupiter only about 5 times Earth's width (should be 11); objects not the same size as their planets; the child holds a grape, not Earth; Jupiter crosses the fold (50.6-54.9% of the width). Sent exact pixel widths (Earth 24 px ... Jupiter 263 px) and a layout that keeps x 690-846 empty.
- v2 (second return reached): Jupiter now about 14 times Earth's width, Saturn too small next to Jupiter, soccer ball larger than the child in the wheelchair, Saturn's ring tip at 54.2-54.9% (just inside the fold band). Two returns, so ESCALATED rather than a third try: the image generator cannot hit exact sizes.
- Decision (lantern-discover-illustrator, for lantern-book-designer at G5; flagged to the HQ Chief Illustrator at G4): v2 kept as provisional source art (solar-S15-v2-provisional.png). At G5 the designer cuts out each disc and object (plain cream ground, nothing overlaps) and rescales them to the width table: Jupiter = soccer ball = about the head width of the child in the wheelchair; Earth = grape = 1/11 of that; Mercury 0.383, Venus 0.949, Mars 0.532, Saturn ball 9.14, Uranus 3.98, Neptune 3.86 Earth widths; the standing child holds the grape-sized Earth; Saturn moved right so the rings clear the fold. The spread's "to scale" caption is only used once the designer's sizes are measured and recorded.

## 17 Dec 2026, S16 How far? (done by Claude Duet acting as lantern-discover-illustrator)
- v1 RETURN: Mars drawn larger than Earth and banded like Jupiter (Mars is 0.532 Earth's width, NASA fact sheet; rust with polar caps); the car with A and D sits across the fold (centre-band check 45.0-54.9%). Earth, Moon, tiny Pluto (heart-shaped plain, as New Horizons showed), spacecraft on dotted paths and the calm upper-left area are correct. Fix sent: Mars half Earth's width, plain rust with a white polar cap, car moved fully right of centre.
- v2 KEEP: Mars now plain rust with a white polar cap, a little over half Earth's width (fine at picture-book scale; not labelled "to scale"); Moon smaller than Mars; car fully right of the fold (only the thin dotted paths cross 45-55%). Saved as solar-S16-v2.png. Sent S17.

## 17 Dec 2026, S17 How do we know? (done by Claude Duet acting as lantern-discover-illustrator)
- v1 KEEP: space telescope with 18 gold hexagon mirror segments over a layered sunshield (matches NASA's JWST), dish radio telescope, a field of tree-shaped low-frequency antennas (like SKA-Low), six-wheeled rover with a mast in a round inset, capsule under a striped parachute; grey-haired adult (light skin) and an adult in a head covering (brown skin), no logos or flags; fold band clear (only the sky/ground edge crosses it); upper right calm. Saved as solar-S17-v1.png.

## 17 Dec 2026, S18 Sky-watchers around the world
- D-030 (Emu in the Sky consent) has no answer on the dashboard, so the fallback panel 4 was sent as G1 recommended: an older adult and a child on red earth pointing at a plain Milky Way, no emu, no name. The Elder's story is added only if permission comes.
- v1 KEEP: four panels (canoe navigator under stars; scholar with a book of star shapes and an armillary sphere; two scholars with manuscripts in a mud-brick room; an older adult and a boy pointing at a plain Milky Way). No emu, no name, no writing. All figures male, short hair or head coverings, no earrings. The centre-band check flagged pixels at 45-55% but the gap between panels 2 and 3 sits on the fold. Saved solar-S18-v1.png.

## 17 Dec 2026, house art rules check (done by Claude Duet acting as lantern-discover-illustrator)
Mr P's new rules (17 Dec): girls and women in dresses or skirts with blouses, never trousers; boys never with twisted hair; no piercings; no devil horns.
- Contact sheet of all 29 pictures in the book's ChatGPT chat checked.
- P1 people sheet BREAKS the rules: C (a girl with a bob) wore trousers; D (adult with locs) wore trousers. Redone as v2: A unchanged (boy, short afro, glasses, trousers); C a girl in a rust jumper with a blouse collar and navy knee-length skirt in her wheelchair; D a woman, locs tied back, navy jacket, cream blouse, long grey skirt. No earrings. KEEP. Saved solar-P1-v2.png. Prompt file updated.
- S15 How big? BREAKS the rules: C in the wheelchair wore trousers. Redo sent with C as on the new sheet.
- S16: only heads and shoulders in the car; fine. S17: adult in a head covering wears a skirt; fine. S18: fine. S1, S2, P3 cover: child A only (a boy) or an arm; fine. Planet spreads: no people.
- S19 prompt updated: D as a woman in a long skirt, C in her skirt.

## 2026-12-17 S15 redo v2 and S19 (done by Claude Duet acting as lantern-discover-illustrator)
- S15 v2: KEEP. C in a navy skirt in the wheelchair, fully left of the fold; 45-55% band clear. The ball is about 65% of Jupiter's width, so the designer scales the Jupiter disc down to the ball's size at G5 (Jupiter sits alone with clear space round it). The melon matches Saturn; the oranges are close to Uranus and Neptune. Saved as solar-S15-v2.png.
- S19 sent with the house-rules line (D in a long grey skirt, C in her navy skirt).
- S19 v1: KEEP. D (locs, navy jacket, cream blouse, long grey skirt), A (boy, glasses, trousers), C (girl, navy skirt, wheelchair) on a blanket, all on the left; crescent Moon lit on its left; right-hand sky calm; fold band holds only sky and grass; no road, car or telescope. Saved as solar-S19-v1.png.
- S20 sent (eight icons, no people).

## 2026-12-17 S20 v1 downloaded; SP1 sent (done by Claude Duet acting as lantern-discover-illustrator)
- S20 (eight icons) saved as solar-S20-v1.png after the earlier check. SP1 (Saturn spot) sent.
- SP1 v1 (Saturn spot): rings in front at the bottom and behind the planet at the top, Cassini Division shown, lit from the left with halftone dots on the right, planet shadow on the rings on the right, no face or text, lots of calm cream. KEEP. Saved as solar-SP1-v1.png. SP2 (row of eight planets) sent.
- SP2 refused by ChatGPT: image limit reached at 09:50; resets 13:43 Kampala. SP2 is the last Solar picture.

- 2026-12-17 ~14:35 Kampala, SP2 (eight planets in a row), ChatGPT chat "Our Solar System, Planet by Planet - Acacia Lantern". Check by Claude Duet acting as lantern-discover-illustrator: eight planets in the right order (Mercury, Venus, Earth, Mars, Jupiter with its Great Red Spot, Saturn with rings, Uranus with its ring on its side, Neptune); light from the left on every planet; sizes illustrative, and the book says not to scale; no people, so the house rules have nothing to check. KEEP, saved as solar-SP2-v1.png. This finishes the Solar picture list.

## 18 Dec 2026, G5 layout and build (done by Claude Duet acting as lantern-discover-book-designer)
- No ChatGPT use at G5. Every picture used is a kept G4 picture; nothing new was generated.
- Upscale: Lanczos plus unsharp mask (free). S13: Moon +13%, Haumea rescaled to 0.976 of Pluto's width (sources in G1 section 4, added today; G4's 0.88 had no source). S15: Jupiter disc down to the ball's size. S1 and S2: the Sun's flat-cut lower edge mirrored from its upper half.
- Checks run by script: live area, gutter, overlaps, text over picture, contrast (lowest 10.5:1), sentence match with manuscript v3 (259 sentences; only the two held spread 18 lines missing), epubcheck (0 errors, 0 warnings, both EPUBs).
- Recorded designer choices: S20 quiz reordered to reading order with answers to match; blurb "neighbours" set as US "neighbors"; the p47 editor's note about web addresses not printed.
- Spread 18: hold page, marked "REVIEW BUILD: SPREAD 18 ON HOLD / Not for KDP". The named-Elder line and the Emu line are in no file (D-030).
- Alt text for all 49 EPUB pages written from the final art; S15, S16, S17 and S19 descriptions corrected after checking the contact sheet (who holds what, which page shows what).

- 2026-12-18 G6 listing (done by Claude Duet acting as the marketer). No ChatGPT output used: Mr P's Chrome was out of reach. kdp-metadata.md written from the outline and checked line by line against the manuscript and the G5 files. ChatGPT critique is G6 condition 1.
