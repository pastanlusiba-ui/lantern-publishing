# Platforms and payments for a Uganda-registered bookshop

(done by Claude Duet acting as Chief IT Officer, with the Chief Finance Officer and Chief Security Officer)

Status: research, 16 December 2026. Every claim below has a source and the date it was read. Fees change often: treat every fee as "check again in writing before signing up". Nothing has been signed up for, connected or bought.

## What we need

1. A business registered in Uganda must be able to open the account and be paid into a Ugandan bank or mobile money.
2. Buyers in Uganda pay by MTN MoMo, Airtel Money or card. Buyers in the UK, US, EU and Kenya pay by card (PayPal is a nice extra).
3. Hosted checkout only: card and mobile money details are typed on the payment provider's page, never on ours (smallest PCI scope).
4. E-books delivered by expiring or limited download links, without us running a file server.
5. Prices in UGX, USD, GBP, EUR and KES where possible.
6. EU and UK VAT on e-books handled for us.
7. A free test mode we can use to build the preview.

## The short answer

- **Stripe, Paystack, Lemon Squeezy, Paddle, Shopify Payments: no** for a Uganda-registered business today.
- **Flutterwave and Pesapal: yes.** Both take MTN MoMo, Airtel Money and cards, both settle in Uganda, both need an account even for test keys.
- **Payhip: yes, through Flutterwave.** Payhip handles EU/UK e-book VAT and download limits, and can sell paperbacks with seller-set shipping rates.
- **PayPal: receive-only.** Ugandan accounts can withdraw to Equity Bank, but PayPal's merchant checkout is not offered in Uganda.

## Provider by provider

| Provider | Uganda-registered seller? | MTN MoMo / Airtel | Cards | Hosted checkout | Fees (as published) | Payout in Uganda | Test mode without account? |
|---|---|---|---|---|---|---|---|
| Stripe | **No**. Uganda not on the supported-countries page; Kenya, Nigeria, Ghana and South Africa only through Paystack ([stripe.com/global](https://stripe.com/global), read 16 Dec 2026) | No | n/a | n/a | n/a | No | Test mode needs an account |
| PayPal | **Receive only.** Equity Bank Uganda lets a PayPal balance be sent to an Equity account ([equitygroupholdings.com/ug PayPal page](https://equitygroupholdings.com/ug/pay-send-money/paysendmoneyproduct/155), read 16 Dec 2026). ChatGPT reported that PayPal's Uganda page says Checkout and Invoicing are not available in Uganda; I could not open that PayPal page myself, so this is **[TO VERIFY]** | No | Not as a merchant checkout | No (for UG merchants) | Withdrawal to Equity: USD 1.50 + 2.7% per withdrawal (Equity page above) | Equity Bank only | Sandbox needs a PayPal developer login |
| Flutterwave | **Yes.** Licensed in Uganda in 2024 ([techpoint.africa](https://techpoint.africa/news/flutterwave-expands-reach-uganda/), read 16 Dec 2026) | Yes, both, in UGX ([developer.flutterwave.com/docs/uganda](https://developer.flutterwave.com/docs/uganda), read 16 Dec 2026) | Yes, local and international | Yes (payment links, hosted checkout) | Card fee shown as 2.6% to 4.8% in Payhip's help page ([help.payhip.com/article/367](https://help.payhip.com/article/367-connect-your-flutterwave-account)); ChatGPT quoted 3% for mobile money and 4.8% for cards from Flutterwave's Uganda pricing page **[TO VERIFY, page not opened by me]**; a 2026 blog lists 1.4% for large merchants ([kolonell.com, 20 Aug 2026](https://kolonell.com/en/blog/mtn-momo-vs-airtel-money-merchant-fees-uganda-2026)). **Budget 4.8% until Flutterwave quotes in writing.** No monthly fee | Yes, UGX bank settlement | No. Test mode comes with a free account; test mobile money payments auto-approve (developer docs above) |
| Pesapal | **Yes.** Pesapal Uganda serves local businesses ([pesapal.com/ug](https://www.pesapal.com/ug), read 16 Dec 2026) | Yes, both | Visa, Mastercard, AMEX | Yes (payment links and pages) | Not published. A 2026 blog estimates 3% to 3.5% (kolonell.com, above). **Ask for a written quote** | Yes | Demo/sandbox needs a free developer sign-up |
| DPO Pay (now Network International) | **Yes.** DPO Pay Uganda rebranded to Network International, approved by Bank of Uganda; accepts mobile money, card and online payments ([publicisteastafrica.com, 30 Sep 2025](https://publicisteastafrica.com/dpo-pay-uganda-rebrands-to-network-international-driving-digital-economy-growth/)) | Yes (as "mobile money"; networks not named) | Yes | Yes (per ChatGPT, not verified by me) | Not published | Yes | Not known |
| Paystack | **No.** Does not onboard Uganda merchants (per ChatGPT citing support.paystack.com) **[TO VERIFY]**; Stripe's page lists Paystack only for Kenya, Nigeria, Ghana, South Africa (stripe.com/global) | No | n/a | n/a | n/a | No | n/a |
| Lemon Squeezy | **No.** No new sign-ups; shutting down 31 March 2027; Uganda not in payout list ([docs.lemonsqueezy.com supported countries](https://docs.lemonsqueezy.com/help/getting-started/supported-countries), read 16 Dec 2026) | No | n/a | n/a | n/a | No | n/a |
| Paddle | **No for books.** Paddle "works with software businesses anywhere in the world" except listed countries ([paddle.com help](https://www.paddle.com/help/start/intro-to-paddle/which-countries-are-supported-by-paddle), read 16 Dec 2026). It is for software, not books | No | Yes | Yes | n/a | n/a | n/a |
| Payhip | **Yes, via Flutterwave.** Payhip lets sellers connect Flutterwave, Uganda included, with "Mobile Money Uganda"; currency of the store must match the Flutterwave account ([help.payhip.com/article/367](https://help.payhip.com/article/367-connect-your-flutterwave-account), read 16 Dec 2026) | Yes, via Flutterwave | Yes, via Flutterwave | Yes (Payhip checkout pages) | Free plan $0/month + 5%; Plus $29 + 2%; Pro $99 + 0%, plus processor fees ([help.payhip.com/article/102](https://help.payhip.com/article/102-what-are-the-fees), read 16 Dec 2026) | Via Flutterwave | No. Needs a free Payhip account |
| Gumroad | **Unclear.** Pays by local bank deposit in "most countries", PayPal where not; Uganda not named ([gumroad.com/help/article/13](https://gumroad.com/help/article/13-getting-paid), read 16 Dec 2026). PayPal payouts would land in Equity Bank at extra cost | No | Yes | Yes | 2% on PayPal payouts; main fee page not checked | Not confirmed | No |
| Shopify Payments | **No** for Uganda (ChatGPT; Uganda-based guides point sellers to Flutterwave or Pesapal instead) **[TO VERIFY on Shopify's list]** | n/a | n/a | n/a | n/a | n/a | n/a |
| Shopify + Flutterwave/Pesapal | **Yes,** with a third-party gateway | Via gateway | Via gateway | Yes | Shopify plan fee plus gateway fee plus Shopify's extra fee for outside gateways (amount not checked) | Via gateway | Development store needs a Shopify Partner account |
| WooCommerce (self-hosted) | **Yes,** with a gateway plugin (Flutterwave and Pesapal both publish WooCommerce plugins, [pesapal.com/ug blog](https://www.pesapal.com/ug)) | Via gateway | Via gateway | Gateway's redirect page | Hosting + plugins + gateway fees | Via gateway | Local install free, gateway test keys need accounts |

## Other needs, checked

- **EU and UK VAT on e-books:** Payhip charges and remits EU VAT on digital products by default ([help.payhip.com/article/127](https://help.payhip.com/article/127-digital-eu-vat), read 16 Dec 2026). UK VAT handling should be confirmed with Payhip in the same article family before launch **[TO VERIFY]**.
- **E-book protection:** Payhip has a download limit (default 5) and can stamp the buyer's email into PDFs (portrait PDFs only). It does not mention link expiry ([help.payhip.com/article/79](https://help.payhip.com/article/79-protecting-your-products), read 16 Dec 2026). Our fixed-layout EPUBs cannot be stamped; the download limit still applies.
- **Paperbacks:** Payhip supports physical products with shipping regions and flat or weight-based rates; the seller ships ([help.payhip.com/article/241](https://help.payhip.com/article/241-managing-physical-products), read 16 Dec 2026).
- **Forms without a server:** Cloudflare Pages can run small functions; Cloudflare's email sending to a verified destination address is free on both plans ([developers.cloudflare.com/email-routing/send-email](https://developers.cloudflare.com/email-routing/send-email/), read 16 Dec 2026). Pages supports a `_headers` file for security headers.

## Security view (Chief Security Officer)

- WooCommerce means a PHP server, a database, plugins and their updates, and admin logins to defend. That is the largest attack surface of all the options, and our team has no one to patch it every week. **Not recommended**, even though ChatGPT favoured it.
- Shopify is safe but brings an app ecosystem, a theme with third-party scripts and a monthly fee. Acceptable as a later upgrade.
- A static site with plain links to a hosted checkout has almost nothing to attack: no database, no logins, no card data, no customer list on our side. The Content Security Policy can block every third-party script.

## Recommended stack (working recommendation, for Decision D-013)

**Main: static website on Cloudflare Pages + Payhip checkout + Flutterwave as Payhip's processor; overseas paperbacks link to Amazon.**

- Our own pages (book pages, shop, company pages, forms) are plain HTML built from our files. Hosting is free.
- "Buy the e-book" and "Buy the paperback (Uganda delivery)" buttons are plain links to Payhip's hosted product pages. No Payhip script runs on our site.
- Payhip charges the buyer, handles EU/UK e-book VAT, delivers the e-book with a download limit, and pays out through Flutterwave in Uganda.
- Paperbacks for buyers outside East Africa link to the book's Amazon page (printed on demand by KDP), so we never ship overseas.
- Schools, churches and bookshops use a quote form; we invoice them and they pay by bank transfer or mobile money.
- Costs at launch: Cloudflare $0, Payhip Free plan $0/month + 5% per sale, Flutterwave fees per sale (budget 4.8%), domain about $10 to $25 a year (see the domain decision). Move to Payhip Plus ($29/month, 2%) once monthly sales pass about $580 (where 3% saved equals $29).
- Lock-in: low. Our pages, covers and texts stay in our own repo. Only the Payhip product listings would need re-creating elsewhere.

**Cheaper fallback: Payhip storefront alone** (Payhip's own store pages, no separate website). $0 hosting, no domain needed at first, but it looks like a Payhip shop, not ours, and our page design, SEO and school pages are limited.

**Pricier alternative: Shopify Basic + Flutterwave or Pesapal gateway.** One system for everything, real stock and shipping tools, but a monthly fee, an extra Shopify fee on outside gateways and more third-party code to vet.

**What Mr P would need to do later (not now):** create Cloudflare, Payhip and Flutterwave accounts in the company's name, finish Flutterwave's business checks (KYC), connect Flutterwave inside Payhip, and buy the domain. Each step is written out in website/GO-LIVE.md.
