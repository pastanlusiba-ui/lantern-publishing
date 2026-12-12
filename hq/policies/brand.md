# Brand

Decided by Mr P, 12 Dec 2026.

## Names
- Group: **Acacia Lantern Publishing**.
- Companies: **Acacia Lantern <X>**, e.g. Acacia Lantern Picture Books, Acacia Lantern Stories.
- **Acacia Lantern Books** stays as the Christian imprint inside Acacia Lantern Faith.
- Agent ids, folder names and file names keep the short `lantern-` prefix (e.g. `lantern-picture-books-writer`). They are internal labels, not the brand.

## Logo and name font
- **Logo:** the Acacia Lantern mark, a line-drawn lantern with a flame (strokes #5B4636, glass #F6E9CC, flame #E2A13A and #F8D27A). It comes from the `LANTERN` drawing in the Acacia Lantern Books layout script (`render2_final.py`, Lantern Publishing > 05_Books > _Production) and appears on every cover, title page and about page. Do not redraw, recolour or restyle it.
- **Name font:** Alegreya SC (small caps), weight 500, letter-spacing 0.08em, colour #2F2A25. Body text in the books is Alegreya. Both are free under the SIL Open Font License (commercial use allowed).
- **Logo files:** `hq/brand/` in this repo, and the Drive folder Lantern Publishing > Brand (https://drive.google.com/drive/folders/1-ec2FvicMuL4KY-suL5i-iV1MQ07wZkp). Each as SVG and clear-background PNG:
  - `acacia-lantern-mark`: the lantern alone
  - `acacia-lantern-publishing-horizontal` / `-stacked`: group lockups
  - `acacia-lantern-books-horizontal` / `-stacked`: Faith imprint lockups
- Horizontal lockups follow the covers (lantern beside the name); stacked lockups follow the title pages (lantern above the name). Text is converted to outlines, so the files need no font installed. Regenerate with `tools/make_logo.py <AlegreyaSC-500.woff2> hq/brand`.
- Not the brand mark: `logo.svg` in Drive (Mr P Workspace "P") and `SPOT-LANTERN.png` (dedication-page illustration).
- **Company marks:** the mark plus "Acacia Lantern <X>" in the name font, same layout. The Group Chief Book Designer makes them with `tools/make_logo.py`; Mr P approves them.

## Who owns what
- **Group Chief Book Designer:** the visual brand (logo use, name font, colours, lockups, covers, series looks).
- **Communications & Brand Lead:** the brand voice and messaging, and the last check on anything going outside the group.
- Changing the brand needs Mr P's approval.

## Visual brand guide (APPROVED by Mr P, 12 Dec 2026)
Drafted by the Group Chief Book Designer. Company marks in `hq/brand/companies/` approved with it.

**Colours** (from the mark and the book pages; use these exact values)
- Lantern strokes #5B4636 · glass #F6E9CC · flame #E2A13A · flame core #F8D27A
- Paper #FBF6EC (page background) · Ink #2F2A25 (text and the name in lockups)

**Type**
- Alegreya: body text in books and documents.
- Alegreya SC, weight 500, letter-spacing 0.08em, Ink: company and imprint names, series names, labels.
- Both SIL Open Font License. Lockup files have the text as outlines, so no font install is needed.

**Company marks** (`hq/brand/companies/<slug>/`): the mark plus "Acacia Lantern <Company>", horizontal (covers, spines where wide enough, web headers) and stacked (title pages, about pages). Regenerate with `tools/make_logo.py <font> <dir> --label "Acacia Lantern <Company>" --slug <slug>`.

**Clear space:** keep free space on every side at least the height of the capital A in the name. For the mark alone, half the lantern's width.

**Minimum size**
- Mark alone: 8 mm tall in print, 32 px on screen.
- Horizontal lockup: 35 mm wide in print, 200 px on screen.
- Stacked lockup: 25 mm wide in print, 140 px on screen.
- Below these, use the mark alone.

**Do**
- Use the supplied SVG or PNG files, scaled in proportion.
- Place the mark on Paper, white or a light, calm area of an illustration.
- Use the company lockup on that company's books; the group lockup on group material.

**Don't**
- Redraw, recolour, outline, add shadows to or rotate the lantern.
- Stretch, squash or re-space the name, or set it in another font.
- Put the mark on busy art or dark colour without a Paper panel behind it.
- Rearrange the lantern and name into a new layout, or invent new company names.
- Use `logo.svg` (Mr P Workspace "P") or `SPOT-LANTERN.png` as the brand mark.
