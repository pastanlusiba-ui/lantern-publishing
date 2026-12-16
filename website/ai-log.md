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

## 2026-12-16 Phase 3 blind design check

**Tool:** ChatGPT in Mr P's Chrome, a fresh chat so it had no history about us (the handover asks for a blind check). ChatGPT titled it "Evaluate Website Design"; it is a separate chat from "Bookshop website - Acacia Lantern" on purpose, so the earlier research could not colour the verdict.

**Asked:** "You are a senior web designer. Score this bookshop from 1 (clearly made by people) to 10 (clearly made by AI or a template), then list what gives it away." Two screenshots of the local preview (desktop home, phone home). The prompt did not say who made the site.

**Answer:** 6.5 out of 10, "likely AI-built or template-assisted", with about 60 points. It praised the paper colours, the lantern identity, the lack of gradients and cards, the honest copy, the shilling prices and the schools form.

**What I did with each group of points:**

| ChatGPT point | My check | Decision |
|---|---|---|
| Empty space beside the intro; generic headline; talk about devices in the intro | Looked at the screenshot | **Accepted.** Two-column intro with one new book beside it; shorter headline "Books to read together"; device talk removed |
| Primary plus secondary button pair is a template habit | Compared with research/03 checklist | **Accepted.** One button, one plain text link |
| Row of six near-identical covers looks like a database | Two stories have two age editions each | **Accepted.** Editions grouped into one entry per story; book pages link to the other age |
| Every cover has the same border and shadow | Checked CSS | **Accepted.** Border removed |
| No look-inside or interior spreads | We have no exported spreads in the repo | **Accepted, blocked.** Needs page exports from Mr P's book files; listed as a question |
| "Price to be confirmed" looks unfinished; dashed placeholder button | Two titles have no approved price | **Accepted.** Now "Coming to this shop soon" with no fake button |
| Use a sans-serif for buttons and labels | hq/policies/brand.md fixes Alegreya for all text | **Declined.** Brand rule |
| Small capitals overused; too many rules | Counted on the page | **Accepted.** Small caps kept for the footer headings only; most rules removed |
| Logo small on desktop, different on phone | Measured: 220px desktop, mark only on phone | **Accepted.** 260px desktop; mark plus written name on phone |
| Gifts page without gift products | No bundles exist | **Accepted.** Page removed |
| No basket | Our plan uses hosted checkout per book (D-013) | **Declined.** A basket needs a cart script and a larger attack surface |
| Phone: tall header, books appear late, side-scrolling shelf cuts off the third book | Phone screenshot | **Accepted.** Menu button, 64px header, two-column grid |
| Book page: imprint in small caps; series name "B Loved Just Right" looks like a typo; currency links busy; details table repeats itself | Read the page | **Accepted.** Plain imprint; series name hidden until Faith confirms spelling; currency now one drop-down; table trimmed |
| Footer starts with the AI line and sounds defensive | Approved line in hq/policies/voice-and-messaging.md must stay word for word | **Half accepted.** Who we are now comes first; the AI line is unchanged |
| "Questions" should be "FAQs"; contact email in footer | Site has no email yet | **Accepted.** "FAQs"; footer shows a placeholder until Mr P gives the address |

**After the changes (local, 16 Dec 2026):** 22 pages, 0 accessibility errors (axe, WCAG 2.2 AA rules, phone width), Lighthouse mobile 100 for speed, accessibility and best practice on the 6 main pages, SEO 100 in the indexable test build (69 in the preview only because the preview tells search engines to stay away).

**Instructions inside the reply:** none. **Personal data in the prompt:** none.

## 2026-12-16 Phase 3 separate Claude review

Done by Claude Duet acting as Chief Book Designer, against research/03-made-by-people-checklist.md, after the redesign.

- Passes: no gradients, glass, blobs, glowing buttons, emoji or icon cards; one font family from the brand; real covers; copy written from the books.
- Gaps left: no interior spreads yet; the covers of four titles print "Lantern Bible Stories" or "Lantern Just Right", which uses "Lantern" alone (a brand-rule question for the Chief Book Designer, not a website fix); payment failed or cancelled screens belong to Payhip and must be checked in test mode once Mr P opens the account; the quote form's errors come back as plain text from the function and should become a proper page before going live.
- The research checklist's example "made in Kampala" is not used: we have not confirmed it.
