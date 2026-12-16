# Site map (done by Claude Duet acting as Chief IT Officer, with the Chief Book Designer)

Phase 2 of the bookshop website. Status: draft for the review chain in Phase 5. Date: 2026-12-16.

The site is built around the two front doors found in the teardown (research/02-site-teardown.md): **families buying a book** and **organisations asking for a quote**. Every page below is static HTML. Nothing on the site asks a visitor to log in.

## Pages

| # | Page | Path | What it is for | Notes |
|---|---|---|---|---|
| 1 | Home | `/` | Show the books, the two front doors and who we are in one screen on a phone | No centred hero with three icon cards. Covers lead. |
| 2 | Shop | `/shop/` | Every edition we sell, with filters | Filters: age band, company, format (e-book, paperback), language. Filters work without JavaScript (one static page per filter set, plus a small script for instant filtering). |
| 3 | Book page | `/books/<slug>/` | One title, all its editions | Order from research/04-ecommerce-best-practice.md: cover and spreads, title/imprint/series, age, format, pages, trim, language, price per currency and delivery, buy buttons, description, quote link, details table. |
| 4 | Company pages | `/companies/<slug>/` | One page per company that has books on sale | Launch: Faith and Little Ones only. Other companies appear on the About page as "coming", not as empty shop pages. |
| 5 | ~~Gifts and bundles~~ | removed 16 Dec 2026 | Dropped after the blind design check: we have no gift products yet, so the page looked empty. Add it back only when a real bundle is on sale. | No invented discounts. |
| 6 | For schools, churches and bookshops | `/bulk/` | Bulk and trade quote form | Second front door. Form: name, organisation, country, email, which books, rough quantity, message. Nothing else. Turnstile plus a honeypot. |
| 7 | About | `/about/` | Who we are, the companies, how we make books | Carries the approved AI line word for word. |
| 8 | FAQ | `/faq/` | Short answers: formats, devices, delivery, returns, AI, ages | |
| 9 | Delivery and returns | `/delivery-returns/` | Where we ship, how e-books arrive, returns and refunds | Draft text from research/07-legal-notes.md, marked for the lawyer check (D-018). |
| 10 | Contact | `/contact/` | One email address (to be set up by Mr P) and the bulk form link | No phone number until one exists. |
| 11 | Privacy | `/privacy/` | Privacy notice | Draft, to be checked by a qualified person. |
| 12 | Cookies | `/cookies/` | Says we set no cookies; the checkout provider sets its own on its own pages | |
| 13 | Terms | `/terms/` | Terms of sale | Draft, to be checked by a qualified person. |
| 14 | Cart and checkout | hosted by Payhip | Buy buttons go to Payhip's hosted product or cart page | We keep no cart and no card data. In the preview the buttons go to a local test page that shows where the visitor would land. |
| 15 | Order confirmation and download | hosted by Payhip | Payhip's receipt email and download page | Download limit and link expiry set in Payhip (Phase 4). Preview shows a mock page. |
| 16 | Coming soon | `/coming-soon/` | Titles in development, with no prices and no pre-order buttons until a date is real | Honest: "in development", never a fake date. |
| 17 | 404 | `/404.html` | Friendly not-found page with links to Shop and Home | |
| 18 | security.txt | `/.well-known/security.txt` | How to report a security problem | Contact address set by Mr P. |
| 19 | sitemap.xml, robots.txt | `/sitemap.xml`, `/robots.txt` | Search engines | |

## Header and footer

- Header (changed 16 Dec 2026 after the blind design check): group logo 260px wide on desktop; on phones the mark at 44px tall with the name "Acacia Lantern Publishing" in text, and a "Menu" button that opens Shop, Schools and churches, About, FAQs. No basket: each Buy button goes straight to the hosted checkout for that one book.
- Home and shelves show one entry per story; the age editions of the same story are grouped (for example "Ages 2 to 3 and 4 to 6") and each book page links to its other age edition.
- Footer: companies, Delivery and returns, FAQ, Contact, Privacy, Cookies, Terms, the AI line in short form linking to About, and the currency note.

## Currency

Prices are shown in the visitor's chosen currency from a small selector (UGX, KES, USD, GBP, EUR). The choice is stored only in the page address (`?cur=GBP`), so no cookie is needed. Payhip charges in the currency set on the product; the decision pack (D-017) covers what the shopper actually pays.

## Launch scope (D-019)

Four books, six editions on sale, plus the Coming soon shelf. Details in decision-pack.md.
