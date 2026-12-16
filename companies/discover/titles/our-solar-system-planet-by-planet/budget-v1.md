# Budget v1 (G2): Our Solar System, Planet by Planet

- Finance Expert: lantern-discover-finance-expert (done by Claude Duet acting as lantern-discover-finance-expert). Date: 2026-12-16. Replaces `budget-draft.md` (13 Dec), whose KDP figures were from memory and marked [TO VERIFY]. All sums re-run in Python on 16 Dec.
- KDP Help pages read 2026-12-16 (WebFetch; some served as KDP's stored copies of late October 2026, marked):
  - K-PC Printing Cost https://kdp.amazon.com/en_US/help/topic/G201834340 (page footer November 2026)
  - K-PR Paperback Royalty https://kdp.amazon.com/en_US/help/topic/G201834330 (stored copy 27 Oct 2026)
  - K-VAT Paperback VAT https://kdp.amazon.com/en_US/help/topic/GPQL5W3J6WNRCZTV (stored copy 27 Oct 2026)
  - K-TS Set Trim Size, Bleed, and Margins https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6 (page footer November 2026)
  - K-ELP eBook List Price Requirements https://kdp.amazon.com/en_US/help/topic/G200634560 (stored copy 27 Oct 2026; 70% band change effective 7 July 2026)
  - K-DP Digital Pricing Page / delivery costs https://kdp.amazon.com/en_US/help/topic/G200634500 (last updated 21 April 2026)
- The in-account KDP calculator needs Mr P's sign-in. The Head of Operations re-checks print cost and royalty on the KDP pricing screen at G7.

## 1. Cash plan: $0
House agents; ChatGPT Plus and Claude already paid for by Mr P; free KDP ISBN for the paperback (Kindle needs none); KDP print on demand (print cost comes out of each sale); free fonts under the SIL Open Font License (see design/design-spec.md). No proofs, no paid experts, no ads. **Cash out: $0.**

## 2. Paperback: 8.5 x 8.5 in, 48 pages, premium colour, white paper
- 8.5 x 8.5 in is on KDP's trim list as a **large trim**; premium colour on white paper is allowed at **24-590 pages** for this trim (K-TS). 48 pages is inside the range.
- Large trim = "more than 6.12 inches in width or more than 9 inches in height" (K-PC).
- Premium colour, large trim, **42-828 pages**: fixed cost plus a per-page cost (K-PC). At 48 pages:

| Market | Formula (K-PC, large trim) | Print cost, 48 pp |
|---|---|---|
| amazon.com | $1.00 + $0.08 x 48 | **$4.84** |
| amazon.co.uk | £0.85 + £0.0598 x 48 | **£3.72** |
| EU (de, fr, es, it, nl, ie, be) | €0.75 + €0.0715 x 48 | **€4.18** |
| amazon.ca | C$1.26 + C$0.10 x 48 | **C$6.06** |
| amazon.com.au | A$2.42 + A$0.10 x 48 | **A$7.22** |

- The draft's ~$4.85 / ~£4.00 guess is now $4.84 / £3.72 (large trim, checked).
- Royalty = 60% x list price - printing cost (K-PR). 60% applies at or above $9.99, £7.99, €9.99, C$13.99, A$13.99; 50% at or below $9.98, £7.98, €9.98, C$13.98, A$13.98.
- UK and EU list prices are entered **without VAT**; KDP adds VAT and pays royalty on the VAT-exclusive price (K-VAT).

| Market | List price | Royalty per copy | Note |
|---|---|---|---|
| amazon.com | $9.99 | $1.15 | at the 60% threshold, thin |
| amazon.com | $11.99 | $2.35 | |
| amazon.com | **$12.99** | **$2.95** | **recommended**: below the NG/DK/Usborne hardbacks the concept compares against ($13-20, [TO VERIFY] by the Marketer at G6) |
| amazon.co.uk | £9.99 | £2.27 | |
| amazon.co.uk | **£10.99** | **£2.87** | **recommended** |
| EU | **€12.99** | **€3.61** | **recommended** |
| amazon.ca | **C$16.99** | **C$4.13** | **recommended** (C$13.99 gives only C$2.33) |
| amazon.com.au | **A$19.99** | **A$4.77** | **recommended** (A$13.99 gives only A$1.17) |

- Never price just under a threshold: $9.98 pays 50% (4.99 - 4.84 = $0.15).
- **Expanded Distribution: off.** At 40% it pays $0.36 a copy at $12.99 (0.40 x 12.99 - 4.84) and loses money at $11.99.
- JP and other marketplaces: let KDP convert, then check each is above KDP's minimum on the pricing screen at G7.

## 3. Kindle fixed-layout e-book
- 70% band: $2.99-$12.99 on amazon.com (raised from $9.99 on 7 July 2026), £1.77-£12.99, €2.69-€12.99 (K-ELP).
- 70% also needs the e-book at least 20% below the paperback list price (K-DP): 0.8 x $12.99 = $10.39, so any price up to $10.39 qualifies.
- Delivery cost on 70%: $0.15/MB (US), £0.10/MB (UK), €0.12/MB (DE) (K-DP). Royalty = 70% x (price - VAT - delivery). UK e-book VAT is 0% (K-DP).
- A 48-page illustrated fixed-layout file is the risk. Royalty per sale:

| Price | 10 MB | 20 MB | 30 MB | 35% option |
|---|---|---|---|---|
| $4.99 | $2.44 | $1.39 | loss-level | $1.75 |
| **$5.99 (recommended)** | **$3.14** | **$2.09** | $1.04 | $2.10 |
| £4.99 | £2.79 | £2.09 | | £1.75 |

- **Recommendation: $5.99 / £4.99 / €5.99 on the 70% option, with the Book Designer's target of an EPUB under 12 MB.** If the final file is over about 20 MB, the 35% option pays more at $5.99 (break-even 20 MB): switch then. The Book Designer reports the file size at G5.

## 4. Break-even and optional costs (requests for Mr P; nothing spent)
Break-even uses $2.95 per US paperback.

| # | Item | Rough cost | Break-even copies | Advice |
|---|---|---|---|---|
| 1 | **Outside astronomer check** of the G3 text and the G5 art (about 4-6 hours) | $300-600 [estimate; no rate card read] | 102-203 | **Recommended**: accuracy is this book's selling point (concept). Ask first whether a volunteer reviewer (for example a university astronomy outreach team) would do it free; otherwise approve up to $600. Mr P decides; becomes Decisions D-DSC-02. |
| 2 | Two proof copies (KDP author copies at print cost + shipping to Uganda) | 2 x $4.84 + shipping, roughly $30-45 total [estimate; KDP shows the real figure at order] | 10-15 | Advised before Publish (premium colour on a 48-page large trim; check the dark space pages print without muddy blacks). D-DSC-03. |
| 3 | Community consultation / cultural read for spread 18 (Euahlayi Emu in the Sky; also the Hawaiian item) | $0 if volunteered; $150-300 if paid [estimate] | 0-102 | Needed by the concept's cultural rule. Ask the knowledge holder's community or a recognised body first; if no yes, cut the item rather than pay. D-DSC-04. |
| 4 | Own ISBNs (Bowker / Nielsen) | about $295 for 10 (US) [from draft; not re-checked] | about 100 | **Not now**: the free KDP ISBN is enough. |
| 5 | Ads test | $100 | 34 | Not now. |

## 5. Recommendation
Paperback $12.99 / £10.99 / €12.99 / C$16.99 / A$19.99, Expanded Distribution off. E-book $5.99 / £4.99 / €5.99 on 70% with an EPUB under 12 MB (35% if the file passes about 20 MB). $0 cash. Three cost requests to Mr P (astronomer check, proofs, spread 18 consultation); the astronomer check replaces the draft's plan to buy one as a house cost.
