# Cover wrap: The Big Lantern Activity Book (18 Dec 2026)

Built by Claude Duet acting as lantern-play-book-designer with `build/cover_wrap.py`. Art: activity-COVER-FRONT-v2.png and activity-COVER-BACK-v1.png (kept 16 Dec), found in Mr P's Drive folder "New Images batch" and used from there (that folder was not changed). No new ChatGPT output.

| Check | Result |
|---|---|
| Size | 17.52 x 11.25 in, one page, 5256 x 3375 px at 300 ppi (KDP figure 17.52024 in; the 0.00024 in difference is under a pixel) |
| Spine | 120 pages x 0.002252 in (white paper, black ink) = 0.27024 in. Spine text "The Big Lantern Activity Book · Acacia Lantern Play" in black, checked by script to stay 0.0625 in clear of both folds. Same paper colour across the spine, so a small fold shift shows no band |
| Front | title "The Big Lantern / Activity Book" (Alegreya Sans Bold, blue and brick), subtitle "100 Puzzles Around the World", art below, bottom strip (12%) with "Ages 4 to 8" and the Play lockup. Everything is at least 0.375 in inside the trim (script checks) |
| Back | the chosen back text from drafts/back-cover-chatgpt.md, word for word; Glim waving at the top; Play lockup bottom left; barcode area 2 x 1.2 in at the bottom right, 0.25 in in from the trim, left plain (script checks) |
| Art paper | the art's own paper tone was matched to the cover paper so no box edge shows around the pictures (checked at high contrast) |
| Mr P's art rules (17 Dec) | no people on the cover; Glim has antennae with ball tips, not horns; no piercings. PASS |
| Resolution | the ChatGPT art is 1024 x 1536 px. On the front it prints at about 140 ppi after a clean upscale. Flat colour with bold lines holds up at this size, but KDP's previewer may warn; the proof copy is the real test |

Verdict (done by Claude Duet acting as lantern-play-illustrator): APPROVED. Verdict (done by Claude Duet acting as lantern-play-head-of-operations): APPROVED FOR HQ. Verdict (done by Claude Duet acting as hq-chief-book-designer): APPROVED WITH CONDITIONS: (1) enter 120 pages, white paper, black ink, 8.5 x 11 in KDP's cover calculator at G7 and rebuild with `python3 build/cover_wrap.py <pages>` if the spine differs; (2) Mr P reviews the cover.

Files: Drive 11 Final package holds the cover PDF and the interior PDF.
