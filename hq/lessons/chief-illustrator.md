# Lessons: Group Chief Illustrator

## 2026-12-12 Group skill: illustrate with PhotoCraft and VectorCraft
- Worked: built the skill from the evidence file and policies only, mapped a standard picture-book pipeline (brief, thumbnails, characters, style frame, storyboard G4, roughs, finals G5) onto the two apps, and turned each known alpha bug into a concrete workaround. Made the CSO conditions file a hard stop that overrides the skill.
- Returned / went wrong: the CSO conditions file (`hq/security/reviews/2026-12-12-artcraft-apps.md`) and a `tool-reviews.md` entry for ArtCraft did not exist yet when I wrote the skill, so I could not check for contradictions. Not yet reviewed by the People & Skills Lead; status trial, untested.
- Next time: once the CSO file lands, re-read the skill against it and fix any conflict before anyone uses it. Run the 3 test cases on a real title with one company illustrator, then bump version and last_tested. Agent-driven art counts as AI-generated for disclosure; confirm that reading with Mr P when he decides the human-made share.

## 2026-12-13 Finalise responsibilities (first-book sprint)
- Worked: tied responsibilities to the gate table and the existing group skill; gave Mr P three costed human-vs-AI art options with a default rule (disclose all agent art) that holds until he decides.
- Returned / went wrong: no human illustrator exists in the group, so "a person must finish" can only mean Mr P or a paid hire; copyright position per market still [TO VERIFY].
- Next time: once Mr P picks an option, update the group skill, `roles/illustrator.md` and the ai-log template in one pass; ask Group Head of Operations to run tools/make_company.py.

## 2026-12-13 Visual lanes for the eight first books (Mr P: no monotonous AI designs)
- Worked: wrote `hq/standards/2026-12-13-visual-lanes.md`: a 15-item AI-default blacklist with a concrete check for each (zoom levels, eyedropper points, head-swap test, thumbnail count), one lane per book named by technique and tradition only, a hex overlap table, and a G4/G5 checklist. Matched each medium to the format first (black-ink books get line or relief-print with no greys; board-age book gets cut-paper contrast; decodable reader gets flat art with no letters), then chose palettes so no two books share a medium or a lead colour.
- Returned / went wrong: A06's actual look is not written down anywhere in the repo, so its row in the overlap table is incomplete and the "avoid A06" guidance is based on its documents, not its art. Palette checks are manual until IT builds a script. Not yet reviewed by anyone.
- Next time: ask each company to record its lane in the title folder at the start of art, not after; get A06's lane from the Faith Illustrator through the Faith Head of Operations; ask the Chief IT Officer for a palette and grey-pixel checker. Pattern to watch: "Mr P still to decide the human-made share" has now appeared in all three of my entries; it is a pending decision, not a procedure, so no skill draft yet.

## 2026-12-13 G4 draft reviews, first four books (Little Ones, Hippo, Heart v2, Learning)
- Worked: read each book's files against its own lane first, then laid all four side by side. The side-by-side pass found the one real problem that no single-book review could see: all three human child heroes were planned with two afro puffs, coloured ties and a warm top. Re-computing the hexes instead of trusting the labels found a mislabelled swatch (Little Ones Elephant is T45, not T55) and confirmed the Learning overprint maths. Ruling the lane questions as written amendments in the standard, with the reason in each review, kept one source of truth.
- Returned / went wrong: three of my own lane texts were wrong or too loose: Lane 2 "quiet green water" against a silty river, Lane 7 "orange / lighter green" overprints (a multiply always goes darker), and Lane 7 "Sun yellow comb" on a hen in a book that teaches the word "hen". Writing lanes from tradition without doing the colour maths or the species check caused all three. Still no image exists, so B1-B15 could only be checked on plans.
- Next time: before issuing a lane, compute every derived colour (tints, shades, overprints) and check every named animal colour against a reference. Run the cross-book head-swap (Amendment 7) at every G4 batch, not only per book. Pattern now seen 4 times: "Mr P still to decide the art policy" blocks every G4. It is a decision, not a procedure, so there is still no skill draft. But a "cross-book sameness check" procedure has appeared twice (lanes overlap table and this review). If it appears a third time, draft `group-check-cross-book-sameness`.

## 2026-12-15 A06 The Birth of Jesus: production and late records (done by Claude Duet acting as hq-chief-illustrator)
- Worked: the depiction rules held on all 20 AI pictures.
- Returned / went wrong: art made at 1254 px fails print. Pattern: "Mr P still to decide the human-made share" is now in five of my entries; still a decision, not a procedure.
- Next time: make the 300 ppi pixel size a G4 condition for every book that may go to print.

## 2026-12-15 Big Love, Little One: G4 v2 and G5 (done by Claude Duet acting as chief-illustrator)
- Worked: ruling on HQ-4 and the shadow difference in writing, so the title could move on under Mr P's AI decision.
- Returned / went wrong: none returned; two lane rules (texture library, hard shadow) were accepted as differences for this title.
- Next time: write a lane note for AI-made art, so texture and shadow rules say what an image generator must show.
