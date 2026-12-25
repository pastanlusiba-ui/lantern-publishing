# Security sign-off: bookshop website

(done by Claude Duet acting as Chief Security Officer, 16 Dec 2026)

## Verdict: APPROVED for the test-mode preview, with launch conditions

The preview on branch claude/bookshop-website meets our security rules. It is safe to show Mr P and to move on to the reviews in Phase 5. It is **not** approved to go live until every launch condition below is done and checked.

## What was checked

- Threat model (plan/threat-model.md), updated after testing.
- Security plan (SECURITY-PLAN.md): small attack surface, hosted checkout, two-step sign-in, data kept to what an order needs, e-book download limits, headers, form protection, email authentication, backups, monitoring, security.txt.
- Tests (SECURITY-TESTS.md): page scan 0 findings, 15 of 15 form tamper tests pass, no secrets in the repo or its history, no packages to audit, SRI on our own files, OWASP Top 10 (2025) and ASVS level 2 items that apply.
- Tool reviews (hq/security/tool-reviews.md): Payhip and Cloudflare cleared with conditions; Flutterwave cleared with caution because of reported incidents in 2023 and 2024.
- Code review (hq/security/reviews/2026-12-16-bookshop-website-code.md).
- Incident plan (hq/security/website-incident-plan.md).
- Children: no child accounts, no data about children, no tracking or ads.

## Launch conditions (each needs Mr P, and is a step in GO-LIVE.md)

1. Two-step sign-in on the registrar, Cloudflare, Payhip, Flutterwave, the company email and GitHub, with backup codes kept offline.
2. A real contact and security address in the site and in security.txt (D-021).
3. Every Buy link points at our own Payhip store; Payhip download limit set to 3; KDP Select off for each e-book sold here (D-016).
4. Turnstile secret set in Cloudflare's secret store by Mr P; the Worker's settings filled in; one rate-limiting rule on /api/quote.
5. Checkout tests pass: Payhip has no test mode (help.payhip.com article 107, read 16 Dec 2026), so test with a 100% coupon first, then one small real payment by mobile money and one by card, then refund them. Also try a failed and a cancelled payment.
6. After the first deploy to our own Cloudflare address: ZAP baseline, Mozilla Observatory and securityheaders.com on our address only, grade A or better; re-run the page scan.
7. SPF, DKIM and DMARC set for the domain once mail is set up; DNSSEC and CAA on.
8. Built with `python3 build.py --live`, which stops if any Buy link is missing and removes the preview banner. Never deploy an `--indexable` test build.

## Risks Mr P accepts by launching

- E-book files can still be shared after purchase; the download limit slows this down but cannot stop it.
- We depend on Payhip and Flutterwave for payments and buyer data. Flutterwave has had reported security incidents; we keep balances low and check payout details monthly.
- Speed and header grades are measured locally; the real numbers come after launch.

## Change check, 26 Dec 2026: "Where to buy" links (done by Claude acting as Chief Security Officer)

- New: links to 17 Amazon sites and up to five other shops. The build accepts only https links on the host listed for that shop in site/data/stores.json, and Amazon codes of exactly 10 letters and numbers. Tested: a wrong host, a bad code and a KDP Select clash each stop the build.
- The country is guessed from the browser's time zone on the buyer's device. Nothing is sent or stored; an unknown country in the page address is ignored.
- Page scan re-run on the local preview: 21 pages, 0 findings. Security headers unchanged.
- Verdict: fine for the preview. Launch condition 3 now also covers Amazon codes and other shop links: open each one before going live. Apple Books and Selar have not had a tool review; do one before any account is opened.
