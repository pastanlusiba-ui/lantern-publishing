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

## 2026-12-16 All-books run: lessons merged from the title folders (done by Claude Duet acting as lantern-group-head-of-operations)
Books: Tam = Tam and the Big Red Bus; Rooftop = The Rooftop Detectives; Kinyo = Kinyo and Haraka: The Big Hide; Solar System = Our Solar System, Planet by Planet; Big Lantern = Big Lantern Activity Book; Worry = Worry Came Too; Hippo = Hippo Goes to Bed at Breakfast.
- Print resolution: ChatGPT's largest image (1536 x 1024) is about a third of the width a 300 ppi 8.5 in spread needs; the group needs an approved, free upscale or vector-redraw route before G5 for every illustrated book (HQ-5 on Tam). Also in the A06 entry above (1254 px). (Tam, Solar System) Skill candidate: group-plan-print-resolution.
- ChatGPT gives 3:2 images: prompts keep 6% top and bottom margins and make wide panoramas as two halves joined on plain ground (Tam Lane 7: 1.64:1 art window, 3.29:1 panoramas). (Tam)
- Cross-book sameness by numbers: when two books share an animal (elephants in Big Love and Hippo), set numeric colour and composition differences in the character sheet; record each lane's reserved creature colour with CIELAB L and chroma so sameness is checked at G0 (Worry: Fizz vs Hippo settled by L, chroma and silhouette). With the two 13 Dec entries above, this passes three appearances. (Hippo, Worry) Skill candidate: group-check-cross-book-sameness.
- Reference images under share-alike terms (ESA's CC BY-SA 3.0 IGO) or unknown terms are never uploaded to an image tool; add the line to the visual lanes. (Solar System)
- Rulings asked: Discover's pictogram people have no faces, so "five expressions" becomes "five poses" (Solar System); does ChatGPT's own texture meet the one-texture-library rule (Worry, Big Love precedent); Stories lane 8 expects about 25 pictures, Rooftop has 13 chapter vignettes plus cover: amend the lane or add half-page moments, decide at G4 (Rooftop); close lane 8's monkey line as vervet per Rooftop's G1 brief section 3 (Rooftop). (Solar System, Worry, Rooftop)
- Tam's visual-lane-change.md records Rulings 1 and 2, HQ-3 and the pre-approved K1-K3 fallback (not yet used). (Tam)
- Code-drawn art counts as AI-generated in the ai-log. (Big Lantern)
- Holding a G4 written plan, approved for HQ, until images exist matches reviewing images, not prompts. (Solar System)
