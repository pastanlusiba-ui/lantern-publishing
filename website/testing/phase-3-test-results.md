# Phase 3 test results: local preview

(done by Claude Duet acting as Chief IT Officer, 16 Dec 2026)

All tests ran on our own preview at http://127.0.0.1:8080 on the build computer. No outside site was scanned.

| Test | Tool | Result |
|---|---|---|
| Accessibility, all 22 pages at phone width | axe-core 4 with WCAG 2.0, 2.1 and 2.2 A and AA rules | 0 problems |
| Lighthouse mobile: home, shop, two book pages, schools form, about | Lighthouse 12 | Speed 100, accessibility 100, best practice 100 on all six |
| Lighthouse SEO | Same, on the test build that allows search engines (never deployed) | 100. The preview scores 69 only because it tells search engines not to index it |
| Page weight | file sizes in dist/ | about 2.9 MB for the whole site, most of it covers in three sizes |
| Console errors | Playwright with Chromium | none on the pages checked |
| Group-price form | mock server in preview.py | good form goes to the thank-you page; bad email shows a "Please check the form" page |
| Currency guide | phone screenshot with ?cur=UGX | shows "About UGX 21,500. You pay in US dollars." under the US$4.99 price |

Speed on the real web will be lower than 100 on slow phone networks. We test again on the real address before going live.

## Test purchases: not run yet

A test purchase needs Payhip and Flutterwave accounts. Opening either means accepting their terms, which only Mr P can do. Payhip has no test mode, so the tests are a 100% coupon order and one small real payment that is refunded. The step-by-step test plan is in GO-LIVE.md (Phase 5). Until then every Buy button opens a preview page that says nothing can be bought.
