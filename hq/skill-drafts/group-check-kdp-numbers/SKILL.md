---
name: group-check-kdp-numbers
description: Use whenever a budget, design spec or gate quotes a KDP number (print cost, royalty bands, file size, trim, bleed, VAT, cover sizes).
---
owner: hq-chief-finance-officer (with hq-chief-book-designer)
level: group (draft)
version: 0.1
last_tested: not yet
status: draft

(done by Claude Duet acting as lantern-group-head-of-operations, 2026-12-16) DRAFT ONLY: not installed, not in skills/REGISTRY.md. Needs the owner chief's craft review and the HQ People & Skills Lead's review before use.

Sources: hq/lessons/chief-finance-officer.md (15 Dec, 16 Dec from Worry, Tam, Rooftop, Kinyo, Solar System, Hippo), chief-researcher.md (16 Dec Rooftop), chief-book-designer.md (15 Dec Big Love).

# Steps
1. Start from the dated HQ KDP reference (to be created by the CFO); if a number is older than 30 days or missing, re-check the live KDP Help page.
2. Take print cost from the printing-cost page, not the royalty page; note whether the trim is large trim.
3. Quote the exact table row for the chosen trim and page count; if a summary dropped the row, mark [TO VERIFY].
4. Ebook: state the 70% band limits in force (currently $2.99-$12.99), the delivery fee, and the file-size break-even between 70% and 35%; put the file-size limit in the G2 conditions.
5. Paperback: show 60%/50% band royalty at the chosen price and at the next $1 step; UK/EU prices are VAT-exclusive.
6. Record page title and date checked beside every number; take the higher cost where pages conflict.

# Checklist before submitting
- [ ] Every number has its page and date
- [ ] Large-trim status stated
- [ ] File-size break-even and limit in G2 conditions
- [ ] Next-price-step royalty shown

# Good example / bad example (figures illustrative; check real ones)
- Good: "8.5 x 8.5, 32 pp premium colour: large trim, $1.00 + 32 x $0.08 = $3.56 (printing-cost page, checked 2026-12-16)."
- Bad: "Print cost about $3 (from an older budget)."

# Test cases
1. Input: budget copied from a book with a $9.99 ebook cap. Good output: corrected to the current band, with date.
2. Input: summary returns only the 5 x 8 row. Good output: [TO VERIFY] on the chosen trim's row.
