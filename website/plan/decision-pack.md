# Decision pack (done by Claude Duet acting as Head of Operations, with the CFO, CIO and CSO)

Phase 2. Each decision is also a row on the dashboard Decisions tab (D-013 to D-019). Work goes ahead on the recommended option until Mr P says otherwise. **Nothing here has been bought, signed up for or accepted.**

## D-013 Platform and payments

**Recommended:** our own static site on Cloudflare Pages (free), with Buy buttons linking to Payhip's hosted checkout, and Flutterwave as Payhip's payment processor for cards and MTN/Airtel mobile money.

| Option | Monthly cost | Fees per sale | Good | Weak |
|---|---|---|---|---|
| Static site + Payhip Free + Flutterwave (recommended) | $0 | Payhip 5% + Flutterwave (budget 4.8%) | No servers, strict security headers, Payhip handles EU/UK VAT on e-books and download limits | Two dashboards; Payhip look on checkout |
| Payhip storefront only (cheaper fallback) | $0 | Same | Fastest to start | Less control over design and SEO |
| Shopify Basic + Flutterwave or Pesapal | about $39 | Gateway fees + Shopify fee | Mature, many apps | Cost, apps widen attack surface, lock-in |

Switch Payhip Free to Plus ($29/month, 2%) once sales pass about $580 a month. Sources and dates: research/05-platforms-and-payments.md.

## D-014 Domain

Indicative check on 2026-12-16 using Verisign's public registration lookup (no purchase, no account): **acacialantern.com**, **acacialanternbooks.com** and **acacialanternpublishing.com** returned "not found", which usually means not registered. A lookup is not a guarantee; availability is confirmed only at the registrar on the day of purchase. A control lookup (google.com) returned registered as expected.

| Domain | Indicative status | Indicative yearly cost | Note |
|---|---|---|---|
| acacialantern.com | looks free | Cloudflare Registrar wholesale, about $10 to $11 (to confirm at checkout) | **Recommended main domain**: short, matches the group name |
| acacialanternbooks.com | looks free | same | Risky: Acacia Lantern Books is only the Faith imprint, so this name could confuse |
| acacialanternpublishing.com | looks free | same | Optional guard against look-alikes |
| acacialantern.co.ug | not checked | about $142.54 via EuroDNS (seen 2026-12-16) | Local trust; eligibility rules not yet read |
| acacialantern.africa, .org | not checked | unknown | Check at the registrar on the day |

**Recommended:** buy acacialantern.com at Cloudflare Registrar (no renewal markup), optionally acacialanternpublishing.com as a guard. Mr P buys; Claude Duet buys nothing.

## D-015 Paperback delivery

**Recommended:** overseas buyers order paperbacks on Amazon (KDP print on demand) through a link on the book page. Uganda buyers order paperbacks as pre-orders from a local print run once Finance has a Kampala printer quote. E-books sold direct through Payhip everywhere.

## D-016 KDP Select

**Recommended:** KDP Select off for every title we sell direct, because Select requires e-book exclusivity to Amazon. The three live titles' current Select state is unknown and needs Mr P to check in KDP. Per title:

| Title | Edition | Select now | Recommendation |
|---|---|---|---|
| A00 Jesus Welcomes the Children | ages 2-3 e-book | unknown | Off before we list it on our site |
| A00 Jesus Welcomes the Children | ages 4-6 e-book | unknown | Off before we list it on our site |
| B01 I Stay Beside You | ages 2-3 e-book | unknown | Off before we list it on our site |
| Big Love, Little One | e-book (draft) | unticked | Keep off |
| A06 From Nazareth to the Manger | e-book (draft) | not set | Keep off |

If a live title is enrolled, it must stay off our site until its 90-day term ends.

## D-017 Prices by currency

Indicative only. Rates from exchange-rates.org, 2026-12-16 05:15 UTC: 1 USD = 4,329 UGX; 1 USD = 130.25 KES (via 33.238 UGX per KES). UGX rounded to the nearest 500 and KES to the nearest 50. GBP and EUR use the prices already approved in each title's file. **The CFO sets the final table**; local prices may need to be lower than a straight conversion.

| Title | Format | USD | GBP | EUR | UGX (indicative) | KES (indicative) |
|---|---|---|---|---|---|---|
| Big Love, Little One | e-book | 4.99 | 3.99 | 4.99 | 21,500 | 650 |
| Big Love, Little One | paperback (Amazon overseas) | 10.99 | 8.99 | 10.99 | 47,500 (local pre-order price to be set) | 1,450 |
| A06 From Nazareth to the Manger | e-book | 2.99 | 2.49 | 2.99 | 13,000 | 400 |
| A00 Jesus Welcomes the Children, ages 2-3 | e-book | to confirm | to confirm | to confirm | to confirm | to confirm |
| A00 Jesus Welcomes the Children, ages 4-6 | e-book | to confirm | to confirm | to confirm | to confirm | to confirm |
| B01 I Stay Beside You | e-book | to confirm | to confirm | to confirm | to confirm | to confirm |

The live KDP prices of A00 and B01 are not recorded in the repo. Mr P can read them in KDP, or the CFO can set new direct prices.

Note on charging: Payhip charges in the product's currency. Showing UGX or KES on our site while charging USD would mislead, so the preview shows the shopper's currency as "about UGX 21,500" with the charged currency stated next to the Buy button, until Payhip and Flutterwave are confirmed to charge in UGX and KES directly (checked in Phase 4 in test mode, or by Mr P at sign-up).

## D-018 Legal check

**Recommended:** a Ugandan lawyer checks the privacy notice, terms, returns text and PDPO registration before go-live (due 2027-01-15). Draft texts: research/07-legal-notes.md.

## D-019 Launch scope

**Recommended:** launch with four books and six editions (A00 in two ages, B01, Big Love, A06 e-book, Big Love paperback via Amazon once live), plus a Coming soon shelf with no prices. Titles join only after G7 and, for live titles, the catch-up fixes.

Open dependency: Big Love's final title (D-009) and A06's paperback timing (D-010).

## Shipping countries

**Recommended:** e-books to every country Payhip and Flutterwave serve. Paperbacks: Amazon marketplaces for overseas; Uganda only for local pre-orders at launch; Kenya later once a courier quote exists.

## Mr P's answers (16 December 2026)

Mr P chose "Go with all your picks" in the project chat on 16 Dec 2026, after the final report. Recorded on the dashboard Decisions tab. A pick is not a yes to buy, sign up, change KDP or go live; those stay his steps on GO-LIVE.md.

| ID | Answer | What is still open |
|---|---|---|
| D-009 | Rename Big Love to "Who Loves You, Little One?" | The site keeps the current title and cover until Little Ones makes the renamed cover; then books.json changes. |
| D-015 | acacialantern.com at Cloudflare Registrar | Mr P buys it at go-live step 1. |
| D-016 | KDP Select off for every e-book | Mr P switches it off in KDP Bookshelf for the 3 live e-books. |
| D-018 | Draft shilling table approved | Live KDP prices of the 3 live e-books, so they can show a price. |
| D-020 | Two inside spreads per book | The final interior files are not in the repo; Mr P exports 2 spreads per book, or puts the final files where the team can export them. |
| D-021 | One company address on the new domain | The address itself, once created at go-live step 2. |
| D-008 | Not settled: the recommendation was "Your call", so there was no pick | Allow "Lantern Bible Stories" and "The Big Lantern Activity Book" as they are, or rename. |
