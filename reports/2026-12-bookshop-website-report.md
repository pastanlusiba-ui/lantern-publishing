# Acacia Lantern Publishing bookshop website: final report

16 December 2026. Done by Claude Duet acting as HQ Head of Operations, with the Chief IT Officer, Chief Security Officer and the review chain.

## Where it stands

The bookshop website is built and security-tested as a free, private preview in test mode. It is ready for Mr P to look at. Nothing has been bought, signed up for, accepted, published or sent. Going live is Mr P's step, using website/GO-LIVE.md.

## What the preview has

- A home page, a shop, six book pages (4 books, 6 editions), a group-price page for schools and churches, About, FAQs, delivery and returns, privacy and terms drafts, and a security.txt file for people who find a security problem.
- Buy buttons that will open Payhip's checkout for e-books and Amazon for paperbacks. In the preview they are placeholders; no real checkout is connected.
- US dollar prices, with an "about" guide in Uganda and Kenya shillings.
- A phone-first layout in our brand colours and fonts. Lighthouse mobile scores 100 for speed, accessibility and best practice; 0 accessibility problems on every page.
- The approved AI line on every page, word for word. No fake reviews, counters or timers. No accounts, no tracking, nothing aimed at children.

## Security

Approved by the Chief Security Officer for the test-mode preview, with 8 conditions before launch (website/security/SECURITY-SIGNOFF.md). Strict security headers, a checkout-link allowlist, a group-price form on a separate Worker with spam protection and 15 passing tests, a clean secret scan and 0 findings on our own passive scan. Only our own local preview was tested.

## Cost

US$0 so far. To go live: the domain is about US$10 to US$11 a year at Cloudflare (about US$21 with a look-alike guard domain), hosting is free, Payhip takes 5% of each sale plus the payment processor's fee, and testing the checkout costs about US$1 to US$2 in fees. Sources and dates are in GO-LIVE.md.

## Decisions waiting for Mr P (dashboard, Decisions tab)

| ID | Question | Recommended |
|---|---|---|
| D-015 | Domain name | acacialantern.com at Cloudflare Registrar |
| D-016 | KDP Select for each e-book | Off, so e-books can sell on our site too |
| D-018 | Shilling prices and the live KDP prices of the 3 live e-books | Approve the draft table; send the live prices |
| D-020 | Two inside pages per book for a "look inside" | Yes, export from the final files |
| D-021 | Email address for orders and security reports | One company address on the new domain |
| D-008 | "Lantern" alone in the Faith series name and one coming-soon title | Your call |
| D-009 | Big Love's final title | Rename to "Who Loves You, Little One?" |

## What Mr P does to go live

After Mr P answers the decisions above, ten steps in website/GO-LIVE.md: open the Cloudflare account and buy the domain; set up the order and security email addresses; open Payhip and add each e-book; connect Flutterwave; deploy to a pages.dev test address; set up the group-price form; test the checkout with a coupon and one small refunded payment; turn on email protection and run the last checks on the test address; then attach the domain, which is the moment the shop becomes public. Each step says what it costs and what to click.

## Files

- Site: website/site/ (build.py, data/books.json, workers/quote/)
- Research and plan: website/research/, website/plan/
- Security: website/security/, hq/security/
- Reviews: website/reviews/2026-12-16-review-chain.md
- Go-live list: website/GO-LIVE.md
- Care plan: website/CARE-PLAN.md
- Skill draft: hq/skill-drafts/group-add-a-book-to-the-website/SKILL.md
- Screenshot tour: website/screenshots/
- ChatGPT checks: website/ai-log.md; licences: website/licences.md

## Next step

Mr P reads this report and the screenshot tour, answers the decisions, then follows GO-LIVE.md step 1.

All files are on GitHub, branch claude/bookshop-website: https://github.com/pastanlusiba-ui/lantern-publishing/tree/claude/bookshop-website
