# Security tests: bookshop website preview

(done by Claude Duet acting as Chief Security Officer, 16 Dec 2026)

Everything below ran on our own files and our own local preview (127.0.0.1). No outside website or system was scanned or probed.

## Results

| Test | How | Result |
|---|---|---|
| Passive scan of every page (stands in for an OWASP ZAP baseline) | website/security/tests/passive_scan.py: crawls the preview, checks security headers on every page, outside scripts, inline code, cookies, forms, secret-like words, directory listing, hidden files, security.txt | 20 pages, 0 findings. The first run found two preview-server problems (it listed folder contents and served the _headers file); both fixed in preview.py. Cloudflare Pages does not list folders |
| Group-price form tamper tests | website/site/workers/quote/test/handler.test.mjs, 15 tests on the real form code in Node | 15 of 15 pass: wrong method, posts from other sites, wrong body type, oversized body without a length header, failed, foreign or unavailable person check, honeypot, email-header injection through name and email, missing fields, script in fields, odd book values, missing settings, email service failure |
| Secret scan | detect-secrets 1.5.0 over the whole repo, plus a pattern search of the full git history for cloud, payment, GitHub and private keys | No real secrets. One expected hit: the made-up word "test-secret-not-real" in the test file |
| Dependency audit | The live site has no packages and no third-party code. The Worker imports only Cloudflare's own email module | Nothing to audit. Test tools (Lighthouse, axe, Playwright, Chromium, detect-secrets) are used only on the build computer and never shipped |
| Subresource Integrity | build.py adds a sha384 hash to our stylesheet and script tags | Done. Cloudflare's person-check script is not hashed because Cloudflare changes it without notice; the policy allows that one host on the group-price page only |
| Security headers | website/site/src/_headers, read and served by the preview | HSTS 1 year, strict CSP with no unsafe code, nosniff, Referrer-Policy, Permissions-Policy, COOP, CORP, no framing. Expected grade A or better on Mozilla Observatory and securityheaders.com |
| Price tampering before checkout | Design review | The price that counts is set inside Payhip. Changing the page or the address cannot change what Payhip charges. To confirm during the checkout tests once Mr P opens the account (GO-LIVE.md step 7) |

## Not run yet, and why

| Test | Why not now | When |
|---|---|---|
| OWASP ZAP baseline scan | The build computer's network does not allow downloading ZAP. The passive scan above covers the same baseline rules that apply to a static site | Chief IT Officer runs ZAP baseline against the Cloudflare preview address (ours) before launch: GO-LIVE.md step 9 |
| Mozilla Observatory and securityheaders.com | Both scan a public address; the site is not online | Right after the first deploy, on our own address only |
| Test purchases and refunds, failed and cancelled payments | Need Payhip and Flutterwave accounts, which only Mr P can open. Payhip has no test mode: it suggests a 100% coupon or a small real payment that is then refunded | GO-LIVE.md step 7 |
| Rate-limit rule | Needs a Cloudflare account | GO-LIVE.md step 6 |

## OWASP Top 10 (2025) check

| Risk | Applies here? | What we do |
|---|---|---|
| A01 Broken access control | Little: no logins or private pages on our site | Payhip and Cloudflare dashboards protected with two-step sign-in; only Mr P is admin |
| A02 Security misconfiguration | Yes | Headers file, no folder listing, no debug output, form fails closed when settings are missing |
| A03 Software supply chain failures | Low | No packages in the live site; SRI on our own files; one Cloudflare script on one page |
| A04 Cryptographic failures | Low | HTTPS only with HSTS; no data stored by us |
| A05 Injection | Form only | Plain-text email, visitor text never placed in email headers, length limits, fixed error messages |
| A06 Insecure design | Yes | Hosted checkout, no stored customer data, threat model in plan/threat-model.md |
| A07 Authentication failures | Accounts only | Two-step sign-in on every account (SECURITY-PLAN.md section 2) |
| A08 Software or data integrity failures | Yes | Changes only through GitHub review; Pages deploys from main; SRI; Buy links reviewed before launch |
| A09 Logging and alerting failures | Partly | Cloudflare and Payhip keep logs; alert emails on sign-ins and DNS changes (SECURITY-PLAN.md section 8) |
| A10 Mishandling of exceptional conditions | Form | Person-check outage and email failure both fail safely with a plain page; tested |

## ASVS level 2: the parts that apply

Most ASVS chapters cover logins, sessions and databases, which this site does not have. The parts that apply and pass on the preview: input validation and output encoding for the form (V1, V2), secure HTTP headers and browser security (V3), file and resource handling (no uploads; V5 not applicable), secrets kept out of code (V13), and configuration (V13 build and deploy). Account security (V6, V7) is handled by the providers and the two-step sign-in rules for Mr P.

## Instructions found in pages or tools

None. No web page, tool result or ChatGPT reply in Phase 4 tried to tell us what to do.
