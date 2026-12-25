# Go-live checklist for the bookshop website

(done by Claude Duet acting as Chief IT Officer, with the Chief Security Officer and Chief Finance Officer, 16 Dec 2026)

Every step here is for Mr P, because each one opens an account, accepts terms, spends money or makes the site public. Nothing below has been done. Do the steps in order; each one says what it costs. Prices were read on 16 Dec 2026 and can change, so check the figure shown before you pay.

**Total to launch: about US$10 to $11 a year for the domain** (about US$21 a year if you also take the look-alike guard domain). Everything else is free until something sells. Per sale: Payhip 5% on its free plan, plus Flutterwave's fee (we budget up to 4.8% for cards and about 3% for mobile money; ask Flutterwave to confirm in writing).

## Before you start

- Answer the open questions on the dashboard: D-013 platform, D-015 domain, D-016 KDP Select, D-018 prices, D-019 launch books, D-020 inside pages, D-021 contact address.
- Use a password manager. Turn on two-step sign-in on every account as you open it, and save the backup codes offline. Use a security key or an authenticator app, not text messages, where offered.

## Step 1. Cloudflare account and domain (cost: about US$10-11 a year)

1. Go to cloudflare.com and sign up with the company email you chose for D-021. Accept the terms only after reading them.
2. Profile, Authentication: turn on two-step sign-in with a security key or authenticator app; save the backup codes.
3. Domain Registration, Register Domains: search acacialantern.com. Check the yearly price shown, then buy it if it matches what you approved. Optional: acacialanternpublishing.com as a look-alike guard.
4. On the domain: Registrar lock on, auto-renew on, WHOIS privacy on (default).
5. DNS settings: turn on DNSSEC.

## Step 2. Company email addresses (cost: free to receive)

1. Cloudflare, the domain, Email, Email Routing: turn it on.
2. Create orders@ and security@ (or one address for both) and forward them to your own inbox. Verify that inbox when Cloudflare emails you.
3. Tell me the address(es); I add them to build.py (CONTACT_EMAIL, SECURITY_EMAIL) and to security.txt.
4. Replies at first come from your usual address. A paid mailbox on the domain can come later if you want replies from the shop's own address.

## Step 3. Payhip (cost: free plan; 5% per sale)

1. Sign up at payhip.com with the company email. Read and accept the seller terms.
2. Account Settings, Login Settings: turn on two-factor sign-in (Google Authenticator).
3. Settings, Payments: connect Flutterwave (step 4). Leave PayPal and Stripe off unless you decide otherwise (Stripe does not serve Uganda).
4. Settings, Taxes: confirm Payhip handles EU and UK e-book VAT.
5. Add one product per e-book: upload the EPUB from the title folder, the price from D-018 in US dollars, the description from the website, and set the download limit to 3.
6. Paperbacks stay on Amazon at launch, so no Payhip paperback products yet.
7. In KDP, make sure KDP Select is off for every e-book you add here (D-016).
8. Copy each product's link and send them to me. I put them in website/site/data/books.json. The build refuses any link that is not on payhip.com, Amazon or a shop listed in website/site/data/stores.json.

## Step 3b. Links to Amazon and other shops (cost: free; added 26 Dec 2026)

1. For each book, send me its Amazon address for the Kindle e-book and for the paperback. The 10-character code after /dp/ goes in amazon_id in website/site/data/books.json; the site builds each country's link from it.
2. Open every book's button once with the country set to United States, United Kingdom and Germany, and check it lands on the right book.
3. Apple Books or Selar, if you open them: send me each book's link there. A shop without a link does not appear on the live site.

## Step 4. Flutterwave (cost: free account; fee per payment)

1. Sign up at flutterwave.com as a Uganda business. Flutterwave will ask for business documents; send them only through its own dashboard.
2. Turn on two-step sign-in. Do not create API keys; Payhip's connection does what we need.
3. Add the payout account. Check it again every month; a change you did not make is treated as fraud (hq/security/website-incident-plan.md).
4. Ask Flutterwave support, in writing, for the Uganda fees for MTN, Airtel and cards. The CFO updates the price table if they differ from our budget.

## Step 5. Cloudflare Pages (cost: free)

1. Cloudflare, Workers & Pages, Create, Pages, connect to GitHub: choose pastanlusiba-ui/lantern-publishing.
2. Production branch: main (merge claude/bookshop-website into main first, after the reviews).
3. Build command: `python3 website/site/build.py --live`. Output folder: `website/site/dist`. Python 3.13 is already in Cloudflare's build image.
4. The first deploy gets a pages.dev address. Anyone with that address could open it, but nobody knows it yet. Do not add the shop's domain until step 10.
5. Optional but sensible: Cloudflare Access (part of Cloudflare Zero Trust, which has a free plan; check its limits first) can put a sign-in in front of the pages.dev address while you test.

## Step 6. The group-price form (cost: free)

1. Turnstile: add a widget for acacialantern.com. Send me the site key (it is public). Keep the secret key private.
2. Workers: create a Worker named acacia-lantern-quote from website/site/workers/quote (copy wrangler.toml.example to wrangler.toml and fill in the two addresses). Add TURNSTILE_SECRET as a secret in the dashboard, typed by you. Route: acacialantern.com/api/quote.
3. Security, WAF, Rate limiting rules: one rule for /api/quote, about 5 requests per 10 seconds per visitor, then block.
4. Send one test request from the live form and check it arrives in your inbox.

## Step 7. Checkout tests (cost: about US$1-2 in fees that may not come back)

Payhip has no test mode. It suggests these tests instead (help.payhip.com article 107):
1. Make a 100% off coupon limited to 3 uses. Buy each e-book with it using a second email address. Check the download link, the limit and the email.
2. Set one e-book to US$1 for ten minutes. Buy it once with MTN or Airtel mobile money and once with a card, from a private browser window and a second email. Put the price back.
3. Try a payment and cancel it, and one that fails (for example a wrong mobile-money PIN). Check the buyer lands back on a sensible page.
4. Refund the two real payments in Payhip. Delete the coupon.
5. Check the Buy buttons on the site open the right Payhip product and that the price Payhip shows is the one on the site.

## Step 8. Email protection for the domain (cost: free)

1. SPF and DKIM records for the services that send for us (Cloudflare adds these for Email Routing and Email Sending).
2. DMARC record: start with p=none and reports to the company address; after two quiet weeks change to p=quarantine, then p=reject.

## Step 9. Final checks on our own pages.dev address only

1. Chief IT Officer runs the OWASP ZAP baseline scan against our pages.dev address. Target: no medium or high findings.
2. Re-run website/security/tests/passive_scan.py logic against the live site, Lighthouse on a phone, and the accessibility check.
3. Chief Security Officer confirms all eight launch conditions in website/security/SECURITY-SIGNOFF.md.

## Step 10. Go live (your decision)

1. Pages project, Custom domains: add acacialantern.com and www.acacialantern.com (www redirects to the main address). This is the moment the shop becomes public.
2. SSL/TLS: Always use HTTPS on, minimum TLS 1.2. DNS: add a CAA record allowing only the certificate authorities Cloudflare lists.
3. Within the hour: Mozilla Observatory and securityheaders.com on acacialantern.com (grade A or better), and a phone check of the home page and one book page.
4. Optional, later: submit the sitemap in Google Search Console (needs a Google sign-in and terms), and announce the shop. Both need your yes.

## If something goes wrong

Roll back in Cloudflare Pages (Deployments, Rollback) and follow hq/security/website-incident-plan.md.
