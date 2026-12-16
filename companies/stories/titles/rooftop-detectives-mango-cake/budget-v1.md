# Budget v1 (G2): The Rooftop Detectives: The Case of the Missing Mango Cake

- Finance Expert: lantern-stories-finance-expert (done by Claude Duet acting as lantern-stories-finance-expert). Date: 2026-12-16. Replaces `budget-draft.md` (13 Dec), whose rates were from memory.
- Sources read 2026-12-16 (WebFetch):
  - K-PC Printing Cost https://kdp.amazon.com/en_US/help/topic/G201834340 (no stored-copy note: looks live)
  - K-PR Paperback Royalty https://kdp.amazon.com/en_US/help/topic/G201834330 (stored copy 27 Oct 2026)
  - K-ELP eBook List Price Requirements https://kdp.amazon.com/en_US/help/topic/G200634560 (stored copy 27 Oct 2026)
  - K-DP Digital Pricing, 70% rules and delivery cost https://kdp.amazon.com/en_US/help/topic/G200634500 (stored copy 27 Oct 2026; page last updated 21 Apr 2026)
  - Trim and page estimate: `research/g1-brief-v1.md` section 6 and `design/spec.md`
- All sums re-run in Python in this session. The in-account KDP price calculator needs Mr P's sign-in; the Head of Operations re-checks print cost and royalty on the KDP pricing screen at G7.

## 1. Cash plan: $0
House agents; ChatGPT Plus and Claude already paid for by Mr P; free KDP ISBN; print on demand (print cost comes out of each sale); free fonts (Alegreya, SIL OFL). No proofs, paid readers or ads unless Mr P approves them below. **Cash out: $0.**

## 2. Paperback: 5.5 x 8.5 in (regular trim), black ink, cream paper
- **Page count estimate: 176** (range 160-200). Chapters 1-3 fill about 169 words a page because of one-line paragraphs; Task 0 should raise that to about 210. Budget uses 176 and shows 200 as the cautious case.
- Printing cost, black ink, regular trim, 110-828 pages (K-PC; cream and white share one table): **US $1.00 + $0.012/page; UK £0.85 + £0.010/page; EU €0.75 + €0.012/page.**

| Pages | US | UK | EU |
|---|---|---|---|
| 160 | $2.92 | £2.45 | €2.67 |
| **176** | **$3.11** | **£2.61** | **€2.86** |
| 200 | $3.40 | £2.85 | €3.15 |

- Royalty = rate x list price - printing cost (K-PR). **60% at or above US $9.99 / UK £7.99 / EU €9.99 / CA $13.99 / AU $13.99; 50% at or below $9.98 / £7.98 / €9.98.** UK and EU prices are entered without VAT.

| Market | List price | Royalty at 176 pp | At 200 pp | Note |
|---|---|---|---|---|
| amazon.com | **$9.99** | **$2.88** | $2.59 | **recommended**: at the 60% threshold, in line with MG paperbacks |
| amazon.com | $10.99 | $3.48 | $3.19 | fallback if the final count passes 220 pp |
| amazon.co.uk | **£7.99** | **£2.18** | £1.94 | **recommended** (at the threshold) |
| amazon.co.uk | £8.99 | £2.78 | £2.54 | |
| amazon.de / EU | **€9.99** | **€3.13** | €2.84 | **recommended** |
| CA / AU | let KDP convert, then raise to at least CA $13.99 / AU $13.99 so they earn 60% | | | check at G7 |
- **Trap:** $9.98 pays 50%: 4.99 - 3.11 = $1.88. Never price just under a threshold.
- **Expanded Distribution** pays 40%: at $9.99, 4.00 - 3.11 = $0.88. **Recommend off** for launch.
- Each extra 10 pages costs $0.12 a copy (US).

## 3. Kindle ebook (reflowable)
- 70% band (K-ELP): **US $2.99-$12.99** (maximum raised from $9.99 on 7 July 2026), **UK £1.77-£12.99, EU €2.69-€12.99.** Outside the band: 35%.
- 70% also needs the ebook at least 20% below the paperback on Amazon (K-DP): at $9.99 any price up to **$7.99** qualifies; at £7.99, up to **£6.39**.
- Delivery cost on the 70% option (K-DP): **$0.15/MB, £0.10/MB, €0.12/MB.** Royalty = 70% x (price - VAT - delivery). Germany ebook VAT 7% (K-DP example). UK ebook VAT treated as 0% as in the Big Love G2 budget [TO VERIFY on the live page at G7].
- File size: text plus 13 greyscale chapter heads and the cover: target **under 2 MB** (Book Designer); 1.5 MB and 3 MB shown.

| Price | 1.5 MB | 3 MB |
|---|---|---|
| $2.99 | $1.94 | $1.78 |
| **$3.99 (recommended)** | **$2.64** | **$2.48** |
| $4.99 | $3.34 | $3.18 |
| **£2.99 (recommended)** | **£1.99** | £1.88 |
| **€3.99 (DE, 7% VAT inside; recommended)** | **€2.48** | €2.36 |
- Why $3.99, not $4.99: a new author with no reviews, aimed at parents and reluctant readers; $3.99 keeps a clear gap below the paperback. Revisit with the first sales.
- **KDP Select / Kindle Unlimited** needs 90 days of ebook exclusivity to Amazon. Mr P's decision (Decisions row); recommend yes for launch (MG readers borrow), review at day 90.

## 4. Requests for Mr P (none spent; break-even uses $2.88 per US paperback)
| # | Item | Rough cost | Break-even copies | Advice |
|---|---|---|---|---|
| 1 | **Nairobi-based Kenyan reader** for the full text (G3) and the art (G5): everyday usage, names, Swahili/Sheng, the block's customs (brief 5.4) | $150-300 fee, or $0 if Mr P has a trusted volunteer | 52-104 | **Recommended.** The G0 plan says G3 cannot pass on culture without it or the setting fallback. Agents cannot do it (settled rule): it goes on Mr P's list and may be carried to G7. |
| 2 | **Cold-read testers** (2-3 children aged 8-12) who read to the clue page and guess the culprit, to prove the puzzle fair | $0 through Mr P's own family and friends with a parent present; or about $20 each in book tokens ($60) | 0-21 | **Recommended at $0.** Child privacy (security.md 7): first names and ages are not recorded; only "solved / not solved, which clue" goes in the file. |
| 3 | Proof copy (1 KDP author copy + shipping to Uganda) | about $3.11 + shipping, roughly $20-35 [estimate; KDP shows the real figure at order] | 7-12 | Advised before Publish (cream paper, margins, chapter-head blacks). |
| 4 | Amazon ads test at launch | $100 | 35 | Not now; after reviews. |
| 5 | Own ISBN | not needed (free KDP ISBN) | | Not now. |
| 6 | Audio edition | $700-1,400 (estimate from budget-draft) | 243-486 | Later, if book 1 sells. |

## 5. Risks
1. **Page drift:** one-line paragraphs could push the count past 200; above about 220 pp, $9.99 earns under $2.40. Book Designer re-estimates at G3.
2. **Threshold pricing:** UK £7.99 and US $9.99 sit exactly on the 60% line; any KDP change to thresholds must be checked at G7.
3. **Stored copies:** three of four KDP pages were stored copies of 27 Oct 2026.
4. **Weak MG demand** (Research v2): plan on about 100 copies in year one; keep optional spend at or under about $300 until the G3 go/no-go review.

## 6. Recommendation
Paperback **$9.99 / £7.99 / €9.99**, Expanded Distribution off; Kindle **$3.99 / £2.99 / €3.99** on the 70% option, KDP Select yes (Mr P); **$0 cash**; Mr P to decide on the Kenyan reader (recommended), the $0 cold-read testers (recommended) and a proof copy.
