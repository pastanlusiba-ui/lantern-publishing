# Who Loves You, Little One? (was Big Love, Little One): KDP changes for Mr P's KDP session

(done by Claude Duet acting as lantern-little-ones-head-of-operations), 2026-12-16

## Why
D-009: Mr P wrote "Go with all your picks" on 16 Dec (09:52 UTC, acacia-lantern-website channel) to a list whose item 7 was the Big Love title, recommended as "Who Loves You, Little One?". The dashboard's recommended answer pairs it with the subtitle "Big Love from Animal Parents Around the World" (kdp-metadata.md, rename option, G6-approved). The story text is unchanged; the refrain "Big love, little one." stays.

## What Claude changed (files only)
- Rebuilt with the new title and subtitle: front cover (paperback wrap and Kindle cover), title page (page 1), copyright line (page 2), EPUB title and alt text. Build scripts in build/ (bl_texts.py TITLE and SUB). Checked by eye: cover, wrap and title page render, title fits; PDF sizes 8.625 x 8.75 in (interior, 24 pages) and 17.306 x 8.75 in (wrap); EPUB dc:title reads the new title.
- New files in Drive > Final package > "Who Loves You, Little One (renamed 16 Dec)": Who-Loves-You-Little-One_ Kindle-FXL.epub, Kindle-Cover_2560.jpg, Paperback-Cover_KDP.pdf, EPUB3-FXL.epub, Phone-PDF.pdf, Print-at-Home_A4.pdf. A first build with the old subtitle sits in its "superseded" subfolder.
- The 20.6 MB interior PDF is too big for the Drive connector: it is attached to the task thread (copy in the project files, big-love-little-one/final-who-loves-you/).
- The old "Big-Love-Little-One_*" files are kept unchanged.

## Nothing changed in KDP
Mr P asked on 15 Dec to keep both drafts as drafts; no KDP change since. The fields below are for his session.

## KDP fields to change
### Kindle eBook draft (A3EO24WDTORGEV)
1. Details: Book title "Who Loves You, Little One?"; Subtitle "Big Love from Animal Parents Around the World". Description, keywords, categories, reading age: no change (the description already asks "And who loves you?"; no keyword repeats a title word). Save and Continue.
2. Content: Manuscript: upload Who-Loves-You-Little-One_Kindle-FXL.epub (3.4 MB). Cover: upload Who-Loves-You-Little-One_Kindle-Cover_2560.jpg. Launch the previewer again. Save as Draft.
3. Pricing: no change.

### Paperback draft (AGS7MWK3ZRC)
1. Details: Book title and Subtitle as above. **Not checked:** whether KDP still lets the title change now that the free ISBN (9798152912289) is assigned to this draft. KDP Help says a draft can be edited and titles lock after publishing, but does not say whether assigning the ISBN locks them. If the title fields are greyed out, the way round is a new paperback draft with a new free ISBN (his choice; the old draft can be deleted after).
2. Content: Manuscript: upload Who-Loves-You-Little-One_Paperback-Interior_KDP.pdf (20.6 MB, from the task thread). Cover: upload Who-Loves-You-Little-One_Paperback-Cover_KDP.pdf (barcode box left unticked, as before). Launch Previewer, check the barcode, Approve. Save as Draft.
3. Rights & Pricing: no change (USD 10.99, GBP 8.99, EUR 10.99; Expanded Distribution off).

## Still his
- Amazon and Google Books search for "Who Loves You, Little One?" (not reachable from Claude; the G1 clash check was on the old title).
- Everything in kdp-upload-record.md "Mr P's steps", then Publish.
