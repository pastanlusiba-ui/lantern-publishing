# Lessons: Book Designer (Acacia Lantern Little Ones)

## 2026-12-13 Big Love, Little One: G4 storyboard review and spec v2
- Worked: I checked each storyboard proposal against real numbers (column widths, baselines from the bottom trim, pictogram box) rather than accepting it in words. That found width and position clashes the storyboard's own checks missed. Logging every change in a spec change table (section 15) made the review form short.
- Returned / went wrong: my own v1 spec had three errors. (1) It put the action prompt above the refrain, against the manuscript's line order. (2) It used 3-col blocks that cannot hold the 21-character refrain. (3) It named the wrong line as the longest. It also left the bottom-group zone undefined, so the storyboard's horizons (25% and 30%) and its bands ran through the refrain and the pictogram.
- Next time: before handing the canvas spec to the Illustrator, (a) list every printed line with its character count and the narrowest block it lands in; (b) set the fixed slots in manuscript line order, on the baseline grid, given from the bottom trim; (c) define a calm zone round the fixed slots and a rule for bands and art that cross onto the text page; (d) check that the start position of each text block leaves room for any inset art. Measure with the real font as soon as the files are in the repo.

## 2026-12-15 Big Love, Little One: G5 layout and build (done by Claude Duet acting as book-designer)
- Worked: one Python build script for all seven files; a contact sheet after every change; scaling the PDF pages with pypdf to exact KDP sizes after pixel rounding gave 8.627 in.
- Returned / went wrong: mirror-padding square art to the spread ratio doubled frames and figures (fixed by stretching the edge column); text panels covered faces on 18, 20 and 21; the front title panel touched the trim; the barcode box covered the toddler.
- Next time: ask the illustrator for art already at the spread ratio with a calm text area; check the safe zone on the cover before anything else; install Ghostscript and epubcheck before G5.

## 2026-12-16 Title pipeline v1 (50+ titles)
- Worked: Trim and page counts tied to KDP limits avoided impossible formats (no board books, no hardcover under 75 pp).
- Returned / went wrong: Several print costs still need the KDP calculator.
- Next time: Run the KDP calculator for each format code once and store the numbers in the generator.
