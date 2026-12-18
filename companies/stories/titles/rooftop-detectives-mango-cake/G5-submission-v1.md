gate: G5 Final art and layout
title: The Rooftop Detectives: The Case of the Missing Mango Cake
company: Acacia Lantern Stories
submitted by: lantern-stories-book-designer (done by Claude Duet acting as lantern-stories-book-designer)
date: 2026-12-18
version: v1
approvers: lantern-stories-illustrator + lantern-stories-writer, then lantern-stories-head-of-operations (APPROVED FOR HQ), then HQ Chief Book Designer

## What is submitted

The full set of book files, built from `manuscript/manuscript-v1.md` (unchanged since G3) and the 13 chapter heads and COVER-v3 kept at G4, to `design/spec.md`.

The kept pictures were found in Mr P's Drive folder "New Images batch" (read only; nothing there was moved or changed). They were downloaded to the working folder, so the G4 open issue "files are on Mr P's Mac" is closed.

| File | Check |
|---|---|
| Paperback-Interior_5.5x8.5.pdf | 119 pages (KDP counts 120), 5.5 x 8.5 in, no bleed, black ink for cream paper. Vector text; fonts embedded (Alegreya, Alegreya Italic, Alegreya SC Medium only; an unused Helvetica entry is stripped by build/fixfonts.py). 1.8 MB |
| Paperback-Cover_11.550x8.75.pdf | one page, 11.55 x 8.75 in at 300 ppi: 0.125 bleed + 5.5 back + 0.30 spine (120 pages x 0.0025 in, cream) + 5.5 front + 0.125 bleed. Spine text allowed (over 79 pages) and kept 0.0625 in clear of both folds. Barcode area (2 x 1.2 in, bottom right of the back) left empty |
| Kindle-Cover_1600x2560.jpg | 1600 x 2560 RGB |
| Kindle-reflowable.epub, EPUB3-reflowable.epub | reflowable; 13 chapter heads as 1200 x 1200 greyscale JPEG with alt text; contents list, landmarks, NCX; epubcheck 5: 0 errors, 0 warnings for both; 3.0 MB |
| Chapter-Heads-Contact-Sheet.png | the 13 print-ready chapter heads |
| heads-print/CH01-CH13-print.png | 2048 x 2048, 1-bit pure black on white |

Where the files are: Drive 12 "Final package" holds the interior, cover, Kindle cover, both EPUBs and the contact sheet. All files, with the print-ready heads, are in the project folder lantern-final/rooftop-detectives-mango-cake. Build scripts are in `build/`: rb.py (interior), cover.py, epub.py, heads.py and thicken.py (chapter heads), fixfonts.py.

## G4 conditions

| Condition | Result |
|---|---|
| Upscale chapter heads to 2,048 px, pure black on white | PASS. Each head (1254 px from ChatGPT) upscaled to 2048 px and thresholded at the midpoint between ink and paper (124-130 of 255). White specks under about 0.1 mm removed. 1-bit files, nothing in grey. |
| Smallest white line 0.3 mm at 2.0 in | PASS WITH NOTE. White lines thinner than 0.3 mm were widened by 0.05 mm on each side. A share of fine white texture stays under 0.3 mm (most heads 3-9% of white detail; CH04 monkey fur 29%, CH10 13%). It is texture, not outlines, so if it fills in on cream paper the picture still reads. The proof copy (Mr P, budget row 3) is the real test. |
| Cover band to 12% | PASS. The teal band is redrawn at 12% of the trimmed height on the front, and carried across the back, on the paperback and the Kindle cover. |
| Mr P's review of all art | OPEN. Mr P's list, before G7. |

## Layout

- Type: Alegreya 11.5/15 pt, justified, UK hyphenation (at least 3 letters each side of a break); no widows or orphans. Margins: gutter 0.5, outside 0.5, top 0.6, bottom 0.7 in (the 0.5 gutter is above KDP's 0.375 minimum for 24-150 pages).
- Running heads in Alegreya SC: the series name on left pages, the chapter title on right pages; none on chapter openers. Folios centred at the foot.
- Chapter openers start on a new page, on either side, as the spec allows. Chapter head 2.0 x 2.0 in, then "Chapter N" and the title. Text starts about 3.7 in from the top edge, a little lower than "one third down", because the 2 in picture comes first.
- Notebook pages (rules, cases, timelines, the roof key sheet) are set indented, with "Rule N", "CASE" and "ROOF KEY" in small caps. Signs and Zee's capital-letter headings are centred small caps. The residents' chat is set as type: names in small caps, a hanging indent, no app look and no logos.
- Clue page: "Can You Solve It Before Zee?" sits alone on page 93, a right-hand page, and Chapter 11 starts on page 94 after the turn, so the answer is never on the facing page. rb.py checks this on every build.
- Front matter: title page, copyright page (fiction line, AI-tools line, copyright, imprint, ages 8 to 12), contents with page numbers (two-pass build), one blank page so Chapter 1 opens on page 5, a right-hand page. Back matter: "Zee's Rules of Detecting" (the 13 rules as they appear in the text; Rule 8 is set in sentence case there) and "About Acacia Lantern Stories" with the AI note.
- Page count: 119 against the spec's estimate of about 176. The estimate assumed short lines; the set text holds about 280 words a page. This is still a normal length for ages 8-12 and lowers the print cost. KDP's own figure at G7 decides the spine; cover.py reads the count from the interior build.

## Text checks

- Every word of the manuscript is in the interior PDF and the EPUB (word-by-word count after joining hyphenated breaks: 0 missing).
- G3 condition 1 (line edit of ch1 and ch11 "if the page count needs it"): not needed. The book is 119 pages, well under the 160-200 range, so no trim was made. The text is exactly the G3 text.
- Cover text checked against the manuscript: Zee is eleven (and three-quarters), Tom is her cousin from Birmingham, Jacaranda Court is a block of flats in Nairobi, the residents blame monkeys, the party is the next day. The back blurb is drawn from the marketing outline, with "murder-free" removed; G6 sets the final description.

## Open items

1. Mr P's review of all art and the files (Mr P's list).
2. Proof copy before Publish (budget row 3; a cost, so a Decisions item, not done).
3. Kenyan reader, D-035 (from G3), before G7.
4. ISBN: KDP's free ISBN is assigned at G7; it is not printed inside the book, which KDP allows.
5. LOC-ROOF-v2 (location sheet) is not placed: it is a sepia reference sheet with grey tones, which the spec rules out for black ink on cream.
6. Re-check trim, margins and spine on KDP's live previewer at G7.

## Reviews

```
reviewer: lantern-stories-illustrator (done by Claude Duet acting as lantern-stories-illustrator)
verdict: APPROVED WITH CONDITIONS
changes required: none for G5.
Notes: All 13 heads print as pure black on white at 2.0 in; checked by eye at full size for CH04 and CH10 (the two with the most fine white detail) and on the contact sheet for all 13. The shapes and faces hold. Mr P's 17 Dec art rules still pass after conversion: Zee in a skirt (CH06), Cucu in a long skirt (CH10), the girl's shadow in a dress (CH10), no piercings, no horns (Dennis the stegosaurus has back plates only). Condition: the proof copy decides whether the fine fur texture in CH04 fills in.
```

```
reviewer: lantern-stories-writer (done by Claude Duet acting as lantern-stories-writer)
verdict: APPROVED
changes required: none.
Notes: The text is the G3 manuscript word for word (count check, 0 missing). The chat pages read as a chat without any app look. The clue page cannot be spoiled by the facing page. The back-matter rules list matches the rules in the text. The cover lines are true to the story.
```

```
reviewer: lantern-stories-head-of-operations (done by Claude Duet acting as lantern-stories-head-of-operations)
verdict: APPROVED FOR HQ
reason: Both co-approvers approve. Every file KDP asks for exists and passes its checks (fonts embedded, sizes, epubcheck 0 errors). The G4 conditions are met or carried as named open items (Mr P's art review, proof copy). Spend $0.
```

```
reviewer: HQ Chief Book Designer (done by Claude Duet acting as hq-chief-book-designer)
verdict: APPROVED WITH CONDITIONS
changes required:
  1. Mr P's review of the art and files before G7.
  2. At G7, enter KDP's page count and re-check the cover width in KDP's cover calculator; rebuild cover.py if KDP's spine differs.
Notes: Clean text setting at the spec's size and leading; running heads and folios in the right places; clue page placement is sound. The cover keeps the title on the sky, above the skyline (cover.py checks this), and the 12% band. Native cover art is 1024 x 1536, so the front prints at about 186 ppi after upscaling; acceptable for a flat-colour linocut style, to be judged on the proof.
```

G5: APPROVED at HQ with conditions, 2026-12-18.
