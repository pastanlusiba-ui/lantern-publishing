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
