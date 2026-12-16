# Security plan for the bookshop website

(done by Claude Duet acting as Chief Security Officer, 16 Dec 2026)

This is what keeps the shop, our customers and Mr P's accounts safe. Each item says who does it and when. Items marked **Mr P** need his own sign-in and are also listed step by step in website/GO-LIVE.md.

## 1. Keep the attack surface small

- The site is plain files: no database, no admin login, no plugins, no third-party scripts (except Cloudflare's person check on the group-price page).
- Card and mobile-money details are typed only on Payhip's or Flutterwave's own pages. We never see them, so our card-industry (PCI) duty is the lightest level: keep the Buy links pointing at the right place.
- One small Cloudflare Worker handles the group-price form. It stores nothing and emails one company inbox.
- No cookies and no analytics at launch.

## 2. Accounts (Mr P)

| Account | Sign-in protection to switch on | Notes |
|---|---|---|
| Domain registrar (Cloudflare Registrar if D-015 is approved) | Security key or authenticator app; save the backup codes offline | Registrar lock stays on; auto-renew on |
| Cloudflare | Security key (Touch ID, Windows Hello or a hardware key) or authenticator app; backup codes offline | Cloudflare supports security keys, app codes and email codes, and can require two-step sign-in for every member (checked 16 Dec 2026). Use a key or app, not email codes |
| Payhip | Two-factor sign-in with Google Authenticator (Account Settings, Login Settings) | Payhip's help page does not mention backup codes, so keep the authenticator backed up |
| Flutterwave | Two-step sign-in on the dashboard [TO VERIFY in the dashboard: the public page found covers developers' own apps only] | Turn on the webhook "secret hash" only if we ever use webhooks (we do not plan to) |
| Company email | Two-step sign-in with a key or app | This inbox receives orders, group-price requests and security reports |
| GitHub | Already used; keep two-step sign-in on | Protect the main branch; Cloudflare deploys from main only |
| Amazon KDP | Two-step sign-in | Paperbacks overseas |

Rules: one person per login (no shared passwords), a password manager, a different long password for each, and no keys or passwords in any file, message or screenshot. API keys (the Turnstile secret) are typed by Mr P into Cloudflare's secret store only.

## 3. Collect only what an order needs

- Payhip collects the buyer's name, email, billing address and (for paperbacks) delivery address. Payhip's privacy notice says it keeps transaction records for 10 years for EU VAT. We do not copy order data anywhere else.
- The group-price form asks for name, organisation, country, email, number of copies and an optional message. Nothing about children. The email is deleted 12 months after the last contact unless it becomes an order.
- No child accounts, no newsletter at launch, no tracking.

## 4. E-books

- Payhip download limit set to 3 per order (default 5). Payhip's help pages do not describe link expiry, so the site does not promise it.
- Our e-books are EPUB, so Payhip's PDF stamping does not apply. We accept that some sharing will happen.
- Each title's KDP Select setting must be off before its e-book is sold here (D-016).

## 5. Web security headers

Set in website/site/src/_headers and served by Cloudflare Pages: HTTPS-only (HSTS, one year), a strict Content Security Policy with no inline code, no framing, no MIME sniffing, a careful Referrer-Policy, camera, microphone, location and payment features switched off, and same-origin isolation. The group-price page also allows Cloudflare's person check and nothing else.

After launch (Mr P, with the Chief IT Officer): turn on "Always use HTTPS", minimum TLS 1.2, DNSSEC, and a CAA record that allows only the certificate authorities Cloudflare uses. Add HSTS preload only after three months without problems.

## 6. Form and abuse protection

- Cloudflare Turnstile person check, a hidden honeypot field, field length limits, a 10 KB size cap, plain-text email only, and a check that the form was sent from our own site.
- One Cloudflare rate-limiting rule on /api/quote (free plan allows one rule): about 5 requests per 10 seconds per visitor, then block for 10 seconds. Free-plan limits are [TO VERIFY at setup].
- Cloudflare's free managed rules and bot fight mode stay on.

## 7. Email (after the domain is bought)

- SPF: only the services that really send for us (Cloudflare Email Sending, and the mailbox provider).
- DKIM: switched on for each of those services.
- DMARC: start at p=none with reports to the company inbox for two weeks, then p=quarantine, then p=reject.
- If the domain sends no mail from some service, publish nothing for it.

## 8. Changes, backups and monitoring

- All changes go through GitHub and a review. Cloudflare Pages keeps every past deploy, so a bad change is undone with one click (rollback).
- The GitHub repo is the backup of the site. Payhip and Flutterwave hold the order records; Mr P exports Payhip's sales list once a month to the private Drive folder.
- Cloudflare email notifications on for: new sign-in, DNS changes, certificate problems.
- Monthly: check Buy links still point at our Payhip store, re-run the header and secret scans, read Payhip and Flutterwave security notices.

## 9. Reporting and incidents

- /.well-known/security.txt tells researchers how to reach us. It needs a real address before launch (D-021).
- What to do if something goes wrong: hq/security/website-incident-plan.md.
