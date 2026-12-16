# Budget v1 (G2): Tam and the Big Red Bus

- Finance Expert: lantern-learning-finance-expert (done by Claude Duet acting as lantern-learning-finance-expert). Date: 2026-12-16. Replaces `budget-draft.md` (13 Dec, figures from memory). The draft's premium-colour estimate ($4.36-4.84) was right at the top end; its standard-colour minimum (72 pp) is confirmed.
- Sources read 2026-12-16 (WebFetch):
  - K-PC Printing Cost https://kdp.amazon.com/en_US/help/topic/G201834340 (no stored-copy note; looks live)
  - K-TS Trim Size, Bleed, Margins https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
  - K-PR Paperback Royalty https://kdp.amazon.com/en_US/help/topic/G201834330 (stored copy 27 Oct 2026)
  - K-ELP eBook List Price Requirements https://kdp.amazon.com/en_US/help/topic/G200634560 (stored copy 27 Oct)
  - K-DP Digital Pricing / delivery cost https://kdp.amazon.com/en_US/help/topic/G200634500 (stored copy 27 Oct)
- The in-account KDP price calculator needs Mr P's sign-in. The Head of Operations re-checks print cost and royalty on the KDP pricing screen at G7 and records any difference.
- All sums re-run in Python (Next time from the Big Love G2 lessons).

## 1. Cash plan: $0
House agents; ChatGPT and Claude already paid for by Mr P; free KDP ISBN; KDP print on demand (print cost comes out of each sale); fonts Andika and Alegreya (SIL OFL 1.1, G1 brief section 3). No proofs, no paid readers, no ads. **Cash out: $0.** HQ spend limit is not set (D-005), so every cost below is a request for Mr P.

## 2. Paperback: 8.5 x 8.5 in, 48 pages, colour, white paper
- **Trim category: large** (wider than 6.12 in, K-PC). Every cost below is a large-trim cost.
- **Standard vs premium colour.** Standard colour at this trim needs **72-600 pages** (K-TS), so at 48 pp the book **must be premium colour**.

| Option | Ink, trim | Print cost US / UK / EU | Note |
|---|---|---|---|
| **A. 48 pp (as planned)** | Premium, large | **$4.84 / £3.72 / €4.18** ($1.00 + 48 x $0.08; £0.85 + 48 x £0.0598; €0.75 + 48 x €0.0715) | Recommended |
| B. 40 pp | Premium, large, 24-40 pp band | $4.20 / £3.24 / €3.61 (fixed) | Saves $0.64 a copy but cuts 8 pages from a flatplan built on page turns. Not recommended |
| C. 72 pp | **Standard**, large | $3.89 / £2.79 / €3.27 | Needs 24 more pages (activity or workbook pages: new content, a G3 change). Royalty at $10.99 would be $2.70. Keep for a later series workbook |
| (72 pp premium, for comparison) | Premium, large | $6.76 | |

**Royalty** = rate x list price - printing cost (K-PR). 60% at or above $9.99 / £7.99 / €9.99; 50% at $9.98 / £7.98 / €9.98 or below. UK and EU prices are entered without VAT.

| Market | List price | Rate | Royalty per copy (option A) | Note |
|---|---|---|---|---|
| amazon.com | $9.98 | 50% | $0.15 | **never price just under the threshold** |
| amazon.com | $9.99 | 60% | $1.15 | at the threshold; thin |
| amazon.com | **$10.99** | 60% | **$1.75** | **recommended** (same as Big Love, Little One) |
| amazon.com | $11.99 | 60% | $2.35 | dear for one thin reader against boxed sets |
| amazon.co.uk | £7.99 | 60% | £1.07 | at the threshold |
| amazon.co.uk | **£8.99** | 60% | **£1.67** | **recommended** |
| amazon.co.uk | £9.99 | 60% | £2.27 | |
| amazon.de / EU | €9.99 | 60% | €1.81 | at the threshold |
| amazon.de / EU | **€10.99** | 60% | **€2.41** | **recommended** |
- **Expanded Distribution pays 40%** (K-PR): at $10.99 that is $4.40 - $4.84 = **-$0.44**, so KDP would force a higher price. **Recommend Expanded Distribution off.**
- Other marketplaces (CA, AU, JP): let KDP convert from the US price, then check each sits at or above its 60% threshold (CA $13.99, AU $13.99, JP ¥1,000, K-PR) on the pricing screen at G7.
- Every list price is at or above the 60% threshold.

## 3. Kindle fixed-layout e-book
- 70% band: US $2.99-$12.99 (from 7 July 2026), UK £1.77-£12.99, EUR €2.69-€12.99 (K-ELP).
- 70% also needs the e-book at least 20% below the paperback (K-DP): $10.99 x 0.8 = **$8.79** ceiling.
- Delivery on 70%: $0.15/MB, £0.10/MB, €0.12/MB (K-DP). Royalty = 70% x (price - VAT - delivery). UK e-book VAT 0%; DE 7% included in the price (as checked for Big Love G2, 15 Dec).
- File size is the risk: 36 illustrated story pages plus front and back matter. Book Designer target **under 10 MB**.

| Price | 6 MB | 10 MB | 15 MB |
|---|---|---|---|
| **$4.99 (recommended)** | $2.86 | **$2.44** | $1.92 |
| **£3.99** | £2.37 | £2.09 | £1.74 |
| **€4.99** (DE, 7% VAT inside) | €2.76 | €2.42 | €2.00 |
- 35% option: $1.75 at $4.99 with no delivery fee. 70% wins below about 18 MB.

## 4. Break-even and optional costs (requests for Mr P, none spent)
Break-even uses $1.75 per US paperback (option A at $10.99).

| # | Item | Rough cost | Break-even copies | Advice |
|---|---|---|---|---|
| 1 | **Human phonics/dyslexia specialist read** (stories, word lists, chart; listen for "mad", "tin", "I can not", "bip", and words the script cannot hear: bull, puss, pass) | $150-300 if no volunteer [estimate, no quote sought] | 86-171 | **Recommended before G7.** A qualified volunteer (a Reception/KS1 teacher or a dyslexia tutor Mr P knows) first. G3 carries it as Mr P's item |
| 2 | **Kenyan cultural reader** (art at G4/G5: bus, Nan's dress and wrap, skin and hair, market, hen in kitchen and on bus, flour faces, "Nan") | $100-200 if no volunteer [estimate] | 57-114 | **Recommended before G5 art is final.** Volunteer first. Brief: `research/kenyan-reader-brief-v1.md` |
| 3 | 2 author proof copies (print cost $4.84 each plus shipping to Uganda) | about $10 + shipping, roughly $30-40 [estimate; KDP shows the real figure at order] | 17-23 | **Advised before Publish:** checks the Paper panel tint and colour on white paper (design-spec open issue 4) |
| 4 | Amazon ads test after launch | $100 | 57 | Not now |
| | Items 1-3 at the top of each range | $540 | about 309 | |
| | Items 1-3 with volunteers (proofs only) | $30-40 | 17-23 | |

## 5. Recommendation
Option A: 48 pp premium colour, large trim. Paperback **$10.99 / £8.99 / €10.99**, Expanded Distribution **off**. E-book **$4.99 / £3.99 / €4.99** on 70%, EPUB under 10 MB. **$0 cash.** Three requests to Mr P (phonics read, Kenyan reader, proofs), volunteers first. Margin is thin ($1.75 a copy), so each paid item needs roughly 60-170 sales: the series (Stages 2-4) is where the checker, cast and layout pay back.

## 6. Risks
1. KDP Help pages conflict: the Royalty page says trim does not affect print cost, the Printing Cost page has large-trim rows. I used the higher large-trim cost, so the royalty can only be the same or better.
2. Price competition: Bob Books sets sell many small books per box; a single $10.99 reader must sell on colour, jokes and six stories in one book (G6).
3. Kindle file size above 15 MB would cut the 70% royalty toward the 35% figure.
4. Rates can change; re-check at G7.
