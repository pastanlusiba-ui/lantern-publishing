# Budget v1 (G2): Hippo Goes to Bed at Breakfast

- Finance Expert: lantern-picture-books-finance-expert (done by Claude Duet acting as lantern-picture-books-finance-expert). Date: 2026-12-16. Replaces the estimates in `budget-draft.md` (13 Dec), which used a regular-trim per-page print cost from memory, a $9.99 / £9.99 royalty threshold and the old $9.99 ebook ceiling. All three were wrong.
- Sources read 2026-12-16 with WebFetch. The fetch tool served KDP's stored copies for most pages; marked as such. The KDP price calculator inside the Bookshelf needs Mr P's signed-in account, so the Head of Operations re-checks print cost and royalty on the KDP pricing screen at G7 and records any difference.
  - K-PC Printing Cost, https://kdp.amazon.com/en_US/help/topic/G201834340 (copy made November 2026 or later; no capture date)
  - K-PR Paperback Royalty, https://kdp.amazon.com/en_US/help/topic/G201834330 (stored copy 27 Oct 2026)
  - K-VAT Paperback VAT, https://kdp.amazon.com/en_US/help/topic/GPQL5W3J6WNRCZTV (stored copy 27 Oct 2026)
  - K-ELP eBook List Price Requirements, https://kdp.amazon.com/en_US/help/topic/G200634560 (stored copy 27 Oct 2026)
  - K-DP Digital Book Pricing and delivery cost, https://kdp.amazon.com/en_US/help/topic/G200634500 (stored copy 27 Oct 2026)
- Arithmetic re-run in Python (shell, 2026-12-16), not by hand.

## 1. Cash plan: $0
House agents; ChatGPT and Claude already paid for by Mr P; free KDP ISBN; KDP print on demand (print cost comes out of each sale, no stock); open-licence fonts (Alegreya, SIL OFL). No proofs, no paid readers, no ads, no human artist. **Cash out: $0.**

## 2. Paperback: 8.5 x 8.5 in, 32 pages, premium colour, white paper
- **Trim category: large.** KDP: large trim is "More than 6.12 inches (155.5 mm) in width or more than 9 inches (228.6 mm) in height" (K-PC). 8.5 in wide is large.
- **Print cost, premium colour, 24-40 pages, large trim: a fixed charge per book, no per-page charge** (K-PC):

| Marketplace | Trim category | Print cost per copy (32 pp) | Regular trim, for comparison |
|---|---|---|---|
| amazon.com | large | **US $4.20** | $3.60 |
| amazon.co.uk | large | **UK £3.24** | £2.59 |
| amazon.de / .fr / .es / .it / .nl / .ie / .com.be | large | **EU €3.61** | €2.85 |

- Royalty = (rate x list price) - printing cost (K-PR). **Rate 60% at or above US $9.99 / UK £7.99 / EU €9.99; 50% below** (K-PR).
- UK and EU list prices are entered **without VAT**; KDP adds VAT at checkout and pays royalty on the VAT-exclusive price (K-VAT). The VAT page puts children's books in the UK **standard rate (20%)**, so a £8.99 list shows to UK buyers at about £10.79. Royalty is unaffected. [Marketer to check the shopper price on the KDP pricing screen at G7.]

| Market | List price | Rate | Royalty per copy | Note |
|---|---|---|---|---|
| amazon.com | $9.98 | 50% | $0.79 | never price just under the line |
| amazon.com | $9.99 | 60% | $1.79 | at the threshold |
| amazon.com | **$10.99** | 60% | **$2.39** | **recommended** |
| amazon.com | $11.99 | 60% | $2.99 | |
| amazon.com | $12.99 | 60% | $3.59 | the draft's price: high against $8-11 comparables |
| amazon.co.uk | £7.99 | 60% | £1.55 | at the threshold |
| amazon.co.uk | **£8.99** | 60% | **£2.15** | **recommended** |
| amazon.co.uk | £9.99 | 60% | £2.75 | |
| amazon.de / EU | €9.99 | 60% | €2.38 | at the threshold |
| amazon.de / EU | **€10.99** | 60% | **€2.98** | **recommended** |
| amazon.de / EU | €11.99 | 60% | €3.58 | |

- **Expanded Distribution** pays 40% of list minus printing cost (K-PR): at $10.99 that is $0.20; at £8.99, £0.36. **Recommend off.**
- Other marketplaces (CA, AU, JP, and so on): let KDP convert from the US price, then check each is at or above its 60% threshold on the pricing screen at G7.
- The recommended set matches the group's other 8.5 x 8.5 in book (*Big Love, Little One*: $10.99 / £8.99 / €10.99), so the imprint prices consistently.

## 3. Kindle fixed-layout ebook
- **70% band:** US $2.99-$12.99 (changed from $9.99 on 7 July 2026), UK £1.77-£12.99, EUR €2.69-€12.99 (K-ELP).
- 70% also needs the ebook list price **at least 20% below the Amazon list price of any physical edition** (K-DP): $10.99 x 0.8 = $8.79; £8.99 x 0.8 = £7.19; €10.99 x 0.8 = €8.79.
- **Delivery cost on the 70% option:** US $0.15/MB, UK £0.10/MB, EUR €0.12/MB (K-DP). Royalty = 70% x (list price - VAT - delivery cost) (K-DP). The 35% option has no delivery cost.
- K-DP states no separate rule for fixed-layout or children's ebooks; fixed layout matters only through file size.
- VAT inside the ebook price: UK 0%, Germany 7% (as used for *Big Love*; K-DP formula).

| Price | 6 MB file | 8 MB file | 12 MB file | 35% option |
|---|---|---|---|---|
| $3.99 | $2.16 | $1.95 | $1.53 | $1.40 |
| **$4.99 (recommended)** | **$2.86** | **$2.65** | **$2.23** | $1.75 |
| **£3.99 (recommended)** | £2.37 | £2.23 | £1.95 | £1.40 |
| **€4.99 (DE, 7% VAT inside; recommended)** | about €2.76 | about €2.59 | about €2.26 | about €1.63 |

- **File-size target for the Book Designer: EPUB under 8 MB.** Every extra 6 MB costs about $0.63 a sale on the 70% option. Above roughly 30 MB at $4.99 the 35% option would pay more; we should never get near that.

## 4. Break-even and optional costs (requests for Mr P, none spent)
Break-even uses $2.39 per US paperback (Python: cost / 2.394, rounded up).

| Item | Rough cost | Break-even copies | Recommendation |
|---|---|---|---|
| 1. Proof copies (2 KDP author copies at print cost + shipping to Mr P) | about $8.40 + shipping, roughly $25-45 total [estimate; KDP shows the real figure at order] | about 11-19 | **Advised before Publish** (colour of the gouache mauve and the night spreads, trim). Decisions row. |
| 2. Read-aloud with 3-5 real families (thank-you books or vouchers) | about $100 | about 42 | Optional. Mr P's own timed read-aloud covers the G3 condition at no cost. |
| 3. A person finishes the cover and checks key spreads | $500-$1,500 | about 209-627 | Not now: Mr P's 15 Dec creation policy is all AI-created with his review. Hold until sales show demand. |
| 4. Small Amazon Ads test after launch | $100-$200 | about 42-84 | Not now. |
| 5. Hardback at another printer (own ISBN, unit cost about $8-10) | about $125 ISBN plus proofs [estimate] | not worked out | Not now: KDP hardcover needs 75+ pages (design spec K1). |
| 6. Own ISBN | not needed | | Free KDP ISBN. |

## 5. Recommendation
Paperback **$10.99 / £8.99 / €10.99** (all at or above the 60% threshold), Expanded Distribution **off**; ebook **$4.99 / £3.99 / €4.99** on the 70% option with an EPUB under 8 MB; **$0 cash**; one cost request worth making now (proof copies), the rest held.

## 6. Risks
1. KDP figures come from stored copies of the Help pages (27 Oct 2026 and later). Re-check on the KDP pricing screen at G7.
2. Ebook file size: a heavy fixed-layout EPUB eats the 70% royalty. The 8 MB target goes to the Book Designer.
3. Price: comparables sell at about $8-11 in paperback; $10.99 sits at the top of that range. The hook (a true fact as the joke) and the back page carry it.
4. HQ spend limit not set: every cost, even the $25-45 proof, goes to Mr P.
