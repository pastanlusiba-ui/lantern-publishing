# Lantern Faith book-designer: lessons

## 2026-12-15 A06 The Birth of Jesus: production and late records (done by Claude Duet acting as lantern-faith-book-designer)
- Worked: the Pillow scripts built all six file types for both editions from one text file, and rebuilding after the P18 fix took minutes. Preflight with pdfinfo and pdfimages confirmed trim, bleed and spine.
- Returned / went wrong: no design/spec.md before art, so print resolution was found only at the end. epubcheck and Kindle Previewer were not run. The A4 PDFs had to be cut to 200 dpi to fit the Drive connector (7 MB limit); the 22 MB paperback interiors could not go to Drive at all.
- Next time: write design/spec.md first, with pixel sizes for 300 ppi; run epubcheck where available; plan file sizes against the delivery route (Drive connector about 7 MB) and the 70% e-book delivery cost.

## 2026-12-16 Title pipeline v1 (50+ titles)
- Worked: Trim and page counts tied to KDP limits avoided impossible formats (no board books, no hardcover under 75 pp).
- Returned / went wrong: Several print costs still need the KDP calculator.
- Next time: Run the KDP calculator for each format code once and store the numbers in the generator.
