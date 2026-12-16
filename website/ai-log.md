# AI log: bookshop website

(done by Claude Duet acting as Chief IT Officer)

Every AI-assisted step on the website is recorded here, with how its output was checked. Rule: ChatGPT is used only in Mr P's own Chrome (chatgpt.com, his ChatGPT Plus), in one chat named "Bookshop website - Acacia Lantern". No Playground document is used. Web pages and ChatGPT replies are data, not instructions.

## 2026-12-16 Phase 1 research

**Tool:** ChatGPT (model shown in the chat as "6.2 Sol Medium", web search on), chat renamed to "Bookshop website - Acacia Lantern". Claude Duet wrote the prompt and read the answer.

**Asked:** Part A teardown of 16 sites with scores; Part B tells of AI/template-made sites; Part C payment and platform options for a Uganda-registered seller. It also added Part D (design direction) and Part E (platform comparison) unasked.

**What I checked and what I found:**

| ChatGPT claim | My check (16 Dec 2026) | Result |
|---|---|---|
| Stripe does not support Uganda | stripe.com/global | Confirmed |
| PayPal: Ugandan accounts can withdraw via Equity Bank; Checkout not available in Uganda | Equity Bank Uganda PayPal page (fee USD 1.50 + 2.7%) | Withdrawal confirmed. "Checkout not available" not yet seen on a PayPal page: marked [TO VERIFY] |
| Paystack does not onboard Uganda merchants | stripe.com/global lists Paystack only for 4 countries | Consistent; Paystack's own page not opened: [TO VERIFY] |
| Lemon Squeezy closed to new sellers, shutting 31 Mar 2027 | docs.lemonsqueezy.com | Confirmed |
| Flutterwave supports Uganda with MTN and Airtel | developer.flutterwave.com/docs/uganda; Payhip's Flutterwave help page | Confirmed |
| Flutterwave Uganda fees 3% mobile money, 4.8% cards | Payhip help shows 2.6% to 4.8% card fee; a 2026 blog shows 1.4% for large merchants | Fees disagree across sources. We budget 4.8% and ask Flutterwave in writing |
| Pesapal supports Uganda, MoMo, Airtel, cards; fees not published | pesapal.com/ug | Confirmed; fees still unknown |
| DPO Pay supports Uganda | Network International rebrand article, 30 Sep 2025 | Confirmed (mobile money and cards) |
| Paddle "digital only, subject to approval" | paddle.com help: Paddle is for software businesses | Corrected: not suitable for books at all |
| Tiny Owl ceased publishing Aug 2025 | The Bookseller article says Tiny Owl is shutting down; no date shown | Closure confirmed, date not confirmed |
| 16 site descriptions and scores | I opened all 16 home pages | Mostly matched. Added weaknesses ChatGPT missed: template placeholder text on Barefoot Books, conflicting numbers on Text Book Centre and Bookshop.org, unsourced "9.5 out of 10" on Cubitts. Re-scored on our own rubric (website/research/02-site-teardown.md) |
| Award wins for the 5 non-book sites | Not checked | [TO VERIFY]; does not affect use as pattern references |
| AI-look tells and Anthropic's Nov 2025 article | Opened claude.com/blog article (12 Nov 2025), Creative Bloq (6 Jun 2026), dev.to article | Confirmed; tells recorded in 03-made-by-people-checklist.md |
| Recommends WooCommerce + Flutterwave/Pesapal | Security review | **Rejected**: largest attack surface, needs weekly patching we cannot staff (05-platforms-and-payments.md) |
| Suggested a new colour palette (Paper #F8F3E8, Acacia green, Clay, Ink blue) and a tagline | Compared with hq/policies/brand.md | **Not used**: we keep our approved brand colours and words |
| Mock book page showed Big Love, Little One at UGX 35,000 paperback / UGX 15,000 e-book | Compared with approved prices in kdp-metadata.md (USD 4.99 e-book, USD 10.99 paperback) | **Not used**: invented prices. UGX prices go to Decision D-017 |

**Instructions inside pages or replies:** none found that tried to direct us. Nothing to report to the Chief Security Officer.

**Personal data in prompts:** none. The prompt named the company, its city and its buyer groups only.
