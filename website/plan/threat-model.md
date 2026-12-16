# Threat model (done by Claude Duet acting as Chief Security Officer)

Phase 2. Method: STRIDE over the planned design (site-map.md, research/05-platforms-and-payments.md). Updated in Phase 4 after tests.

## What we are protecting

1. Customers' order details (name, email, country, delivery address for paperbacks). Held by Payhip and Flutterwave, not by us.
2. Bulk-quote requests (name, organisation, email, message). Passed by email to one company inbox; not stored on the site.
3. E-book files (paid content).
4. The site's integrity and our name (no defacement, no fake pages, no redirect to a phishing checkout).
5. Mr P's accounts: domain registrar, Cloudflare, Payhip, Flutterwave, GitHub, email.

## Design choices that shrink the attack surface

- Static site: no server code, no database, no admin login on the site, no plugins.
- Hosted checkout only (Payhip, with Flutterwave as processor). We never see card or mobile-money details, which keeps us at the lightest PCI level (SAQ A style).
- Buy buttons are plain links. No third-party JavaScript on our pages, so a strict Content Security Policy is possible.
- One small Cloudflare Worker for the bulk-quote form (Phase 4: a Worker, not a Pages Function, because Pages Functions cannot send email) with Turnstile, a honeypot, input length limits and rate limiting.
- No cookies, no analytics at launch. If analytics is wanted later, Cloudflare Web Analytics (cookieless) after a CSO review.

## STRIDE

| Threat | Where | Risk | Control | Owner |
|---|---|---|---|---|
| **S**poofing: fake "Acacia Lantern" checkout or look-alike domain | Domain, links | Medium | Buy links only to our Payhip store domain; register the main domain plus one typo guard if cheap (D-014); DMARC p=reject once mail works; security.txt | CSO, Mr P |
| Spoofing: someone takes over Mr P's accounts | Registrar, Cloudflare, Payhip, Flutterwave, GitHub, email | High | Security keys or authenticator-app MFA on every account; registrar lock; recovery codes stored offline; no shared logins | Mr P (guidance in GO-LIVE.md) |
| **T**ampering: changed prices or buy links on the site | Repo, deploy | Medium | Changes only through GitHub with branch protection; Cloudflare Pages deploys from main only; price data in one file reviewed by CFO | CIO |
| Tampering: price changed in the address or page before checkout | Checkout | Low | The price that counts is set in Payhip, not on our page; tested in Phase 4 | CIO |
| Tampering: injected script through the form | Bulk form | Medium | Server-side validation, length limits, no HTML in emails (plain text), output escaped | CIO |
| **R**epudiation: "I never got my e-book" | Orders | Low | Payhip order records and download logs; support reply template | Operations |
| **I**nformation disclosure: e-book file shared openly | E-books | Medium | Download limit (Payhip default 5; we set 3). Payhip's help pages do not describe link expiry, so we do not promise it. PDF stamping does not apply to our EPUBs. We accept some sharing as a cost of selling e-books (updated Phase 4) | CIO |
| Information disclosure: customer data leaked by us | Inbox, repo | Medium | No personal data in the repo; quote emails deleted after 12 months (draft retention, legal check); minimal fields | CSO |
| Information disclosure: secrets in code | Repo | Medium | No keys in files; Turnstile secret and email settings in Cloudflare's secret store, set by Mr P; secret scan in Phase 4 | CIO |
| **D**enial of service: site flooded | Hosting | Low | Cloudflare free plan absorbs it; static files cache | CIO |
| Denial of service: form spam | Bulk form | Medium | Turnstile, honeypot, rate limit per IP | CIO |
| **E**levation of privilege: attacker gains deploy rights | GitHub, Cloudflare | Medium | Least privilege: only Mr P is admin; deploy tokens scoped to one project; no long-lived personal tokens in CI | Mr P, CIO |

## Children

The site is for adults buying for children. No child accounts, no forms aimed at children, no tracking or ads. The age bands describe the books, not the visitor.

## Tests planned for Phase 4

OWASP Top 10 and ASVS level 2 items that apply to a static site with one function; security headers (HSTS, CSP, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, frame-ancestors); ZAP baseline on our local preview only; npm audit (if any packages); secret scan; manual tamper tests on buy links, currency parameter and the form. No scans of any site that isn't ours.


## Phase 4 update (16 Dec 2026)

Tests and results are in website/security/SECURITY-TESTS.md. Two changes to the design: the quote form became a separate Worker (see above), and e-book protection is described as a download limit only. A new spoofing risk was added: someone could post a fake "group price" form elsewhere that sends to our Worker. The Worker now refuses posts whose Origin is not our own site and checks that the person-check token was issued for our host.
