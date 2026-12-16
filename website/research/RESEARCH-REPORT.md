# Bookshop website: research report (Phase 1)

(done by Claude Duet acting as Chief Researcher, with the Chief Market Researcher, Chief IT Officer, Chief Finance Officer, Chief Book Designer, Communications & Brand Lead, Head of Operations and Chief Security Officer)

Date: 16 December 2026. Status: research complete, ready for Phase 2 (plan). Nothing bought, signed up for or published.

## What we found

1. **Payments are the hard constraint.** A business registered in Uganda cannot use Stripe, Paystack, Lemon Squeezy, Paddle or Shopify Payments. It can use Flutterwave, Pesapal and DPO Pay (Network International), all with MTN MoMo, Airtel Money and cards. PayPal is receive-only via Equity Bank. Detail: 05-platforms-and-payments.md.
2. **Payhip plus Flutterwave covers the awkward parts for free at the start:** EU/UK e-book VAT, download limits, paperback shipping rates, and Uganda mobile money through Flutterwave. Free plan: 5% per sale plus Flutterwave's fee.
3. **Security favours a static site.** Our own pages hold no customer data and run no third-party scripts; buy buttons are plain links to the hosted checkout. WooCommerce (ChatGPT's first pick) was rejected for its attack surface.
4. **Uganda buyers are on phones and mobile money:** 11.4 million internet users (22%), 40.9 million mobile connections, 36.7 million active mobile money users. Pages must be light. Detail: 01-buyers-and-markets.md.
5. **The best sites lead with their own books and tell the truth.** Three patterns to borrow: a second "front door" for schools, churches and bookshops; delivery, stock and price facts beside the Buy button; our own art as the only decoration with honest stock labels. Detail: 02-site-teardown.md (16 sites scored on one rubric).
6. **"Template look" has known tells** (generic fonts, purple gradients, rounded cards everywhere, three-icon hero, invented numbers). Our checklist: 03-made-by-people-checklist.md.
7. **KDP Select blocks selling an e-book on our own site.** Big Love is unticked; the three live titles' state is unknown. Detail: 06-fulfilment-and-kdp-select.md.
8. **Paperbacks:** overseas buyers go to Amazon (KDP print on demand); Uganda paperbacks start as honest pre-orders. IngramSpark is not open to Uganda-based publishers.
9. **Legal:** register with Uganda's PDPO (UGX 100,000 a year), GDPR-standard privacy notice, UK/EU distance-selling wording for e-books, no cookies at launch so no banner. All policy text is a draft for a qualified person. Detail: 07-legal-notes.md.

## Recommendation

Build a static site (our own HTML and CSS, very little JavaScript) to host free on Cloudflare Pages, with Payhip hosted checkout (Flutterwave as processor) for e-books worldwide and Uganda paperbacks, Amazon links for overseas paperbacks, and a quote form for schools, churches and bookshops. Cheaper fallback: Payhip storefront alone. Pricier alternative: Shopify Basic with a Flutterwave or Pesapal gateway.

## Decisions for Mr P (dashboard rows D-013 to D-019)

| Row | Question | Recommended |
|---|---|---|
| D-013 | Website platform and payments | Static site on Cloudflare Pages + Payhip checkout with Flutterwave; Amazon for overseas paperbacks |
| D-014 | Domain | Chosen in Phase 2 after availability checks; nothing bought |
| D-015 | Paperback delivery | Amazon overseas; Uganda paperbacks as pre-orders first, Kampala delivery |
| D-016 | KDP Select per title | Off for every title so e-books can sell on our site; Mr P to check the three live titles in KDP |
| D-017 | Website prices in UGX, KES, GBP, EUR | Set from the approved USD prices; Finance proposes a table in Phase 2 |
| D-018 | Legal check of policy pages | Have a qualified person in Uganda check privacy, terms and returns before go-live |
| D-019 | Launch scope | Launch with the published and near-published titles only; "Coming soon" shelf for the rest |

## Reviews

- **Chief Security Officer:** APPROVED the research direction. Conditions: no customer data on our side, hosted checkout only, CSP with no third-party scripts, every outside tool reviewed in hq/security/tool-reviews.md before use (Payhip, Flutterwave and Cloudflare reviews go in at Phase 4, before any account exists).
- **Chief Finance Officer:** APPROVED. Fees budgeted at the high end (Payhip 5% + Flutterwave 4.8%); recheck fees in writing before go-live; move to Payhip Plus above about $580 a month in sales.
- **Chief Book Designer:** APPROVED. Our brand colours and fonts only; ChatGPT's palette not used.
- **Head of Operations:** APPROVED for Phase 2. Open items are Decision rows, not blockers.

Full source list: every file in this folder cites a URL and read date per claim. AI use and checks: website/ai-log.md.
