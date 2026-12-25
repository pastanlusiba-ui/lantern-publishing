#!/usr/bin/env python3
"""Build the Acacia Lantern bookshop as plain static files.

Done by Claude Duet acting as Chief IT Officer. Standard library only, so the
build has no third-party code to trust.

    python3 build.py            # preview build into dist/ (test mode, banner on)
    python3 build.py --live     # live build; stops if any Buy link is missing

The preview never links to a real checkout. Buy buttons go to /preview-checkout/.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
DATA = json.loads((ROOT / "data" / "books.json").read_text(encoding="utf-8"))

STORES = json.loads((ROOT / "data" / "stores.json").read_text(encoding="utf-8"))
AMAZON = STORES["amazon"]

LIVE = "--live" in sys.argv
# --indexable: preview build without the noindex tag, for SEO testing only. Never deploy it.
INDEXABLE = LIVE or "--indexable" in sys.argv
# D-014 is not decided. acacialantern.com is the recommended domain; change here once Mr P buys one.
import base64 as _b64, hashlib as _hl
def _sri(rel):
    """Subresource Integrity hash for our own CSS and JS, so a changed file is refused by the browser."""
    data = (Path(__file__).parent / "src" / "assets" / rel).read_bytes()
    return "sha384-" + _b64.b64encode(_hl.sha384(data).digest()).decode()

BASE_URL = "https://acacialantern.com"
# Set by Mr P once company email exists. Never a personal address.
CONTACT_EMAIL = ""
SECURITY_EMAIL = ""
TURNSTILE_SITE_KEY = ""  # public site key from Cloudflare Turnstile (not a secret); set at go-live
# Buy links may only go to these checkout hosts (a wrong host would send buyers somewhere else).
CHECKOUT_HOSTS = ("payhip.com",)  # our own checkout; other shops are allowlisted in data/stores.json
# Indicative rates, exchange-rates.org 2026-12-16 05:15 UTC (D-017). The CFO sets final prices.
UGX_PER_USD = 4329.26
KES_PER_USD = 130.25

AI_LINE = ("Our books are created and checked by our team, and we use AI tools in parts of the "
           "process. We disclose AI use wherever it is required and keep a record for every title.")

e = html.escape
BOOKS = sorted(DATA["books"], key=lambda b: b["sort"])
COMPANIES = DATA["companies"]


# ---------- helpers ----------

def money_usd(v):
    return f"US${v:.2f}"


def round_to(v, step):
    return int(round(v / step) * step)


def about_map(ed):
    """Approximate prices in other currencies, shown with the word 'about'."""
    if ed.get("price_usd") is None:
        return {}
    usd = ed["price_usd"]
    m = {
        "UGX": f"UGX {round_to(usd * UGX_PER_USD, 500):,}",
        "KES": f"KES {round_to(usd * KES_PER_USD, 50):,}",
    }
    if ed.get("price_gbp"):
        m["GBP"] = f"£{ed['price_gbp']:.2f}"
    if ed.get("price_eur"):
        m["EUR"] = f"€{ed['price_eur']:.2f}"
    return m


def cover_img(b, sizes="(min-width: 860px) 440px, 90vw", eager=False):
    c = b["cover"]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="cover" src="/assets/covers/{c}-720.webp" '
            f'srcset="/assets/covers/{c}-360.webp 360w, /assets/covers/{c}-720.webp 720w, '
            f'/assets/covers/{c}-1080.webp 1080w" sizes="{sizes}" width="720" height="720" '
            f'alt="Cover of {e(b["title"])}: {e(b["cover_alt"])}" {loading} decoding="async">')


def formats(b):
    return " ".join(ed["format"] for ed in b["editions"])


def price_from(b):
    prices = [ed["price_usd"] for ed in b["editions"] if ed.get("price_usd") is not None]
    if not prices:
        return "See the price at the store" if any(places(b, ed) for ed in b["editions"]) else "Coming to this shop soon"
    return money_usd(prices[0]) if len(set(prices)) == 1 else f"From {money_usd(min(prices))}"


def on_sale(b):
    return any(ed.get("price_usd") is not None for ed in b["editions"])


def title_groups():
    """One entry per title; age editions of the same title sit together."""
    groups = {}
    for b in BOOKS:
        groups.setdefault(b["title"], []).append(b)
    return list(groups.values())


def ages_text(group):
    ages = [b["age"].replace("-", " to ") for b in group]
    return "Ages " + " and ".join(ages)


def company_of(b):
    return COMPANIES[b["company"]]


def checked(url, hosts, what):
    """Refuse any link that is not https on an approved site."""
    from urllib.parse import urlparse
    u = urlparse(url)
    if u.scheme != "https" or u.hostname not in hosts:
        sys.exit(f"Build stopped: the link for {what} is not on an approved site.")
    return url


def places(b, ed):
    """Every place this edition can be bought: a list of (kind, link, name, note).

    Live build: only places with a real link. Preview: also our checkout, Amazon and
    the planned stores, all pointing at the test page.
    """
    what = f"{b['slug']} {ed['format']}"
    test = f"/preview-checkout/?item={b['slug']}-{ed['format']}"
    out = []
    on_amazon = b["status"] == "live_on_kdp"
    if not LIVE and not on_amazon and ed.get("price_usd") is None:
        return out  # not published and no price yet: nothing to show, not even a test button
    if ed.get("checkout_url"):
        out.append(("own", checked(ed["checkout_url"], CHECKOUT_HOSTS, what), "", ""))
    elif not LIVE and ed.get("sold_by") != "amazon" and ed.get("price_usd") is not None:
        out.append(("own", test, "", ""))
    aid = ed.get("amazon_id")
    if aid and on_amazon:
        if not re.fullmatch(r"[A-Z0-9]{10}", aid):
            sys.exit(f"Build stopped: the Amazon code for {what} should be 10 letters and numbers.")
        out.append(("amazon", f"https://www.amazon.com/dp/{aid}", "", ""))
    elif not LIVE:
        out.append(("amazon", test, "", "" if on_amazon else " (Planned: this book is not on Amazon yet.)"))
    for key, st in STORES["stores"].items():
        if ed["format"] not in st["formats"]:
            continue
        url = ed.get("stores", {}).get(key)
        if url:
            out.append(("store", checked(url, (st["host"],), f"{what} at {st['name']}"), st["name"], st["note"]))
        elif not LIVE and st["planned"]:
            out.append(("store", test, st["name"], st["note"] + " (Planned: we have no account there yet.)"))
    if ed.get("kdp_select") and any(ed.get("stores", {}).values()) or ed.get("kdp_select") and ed.get("checkout_url"):
        sys.exit(f"Build stopped: {what} is in KDP Select, so it may only be sold on Amazon.")
    if LIVE and ed.get("price_usd") is not None and not out:
        sys.exit(f"Live build stopped: {what} has a price but nowhere to buy it.")
    return out


# ---------- page shell ----------

NAV = [("/shop/", "Shop"), ("/bulk/", "Schools and churches"), ("/about/", "About"), ("/faq/", "FAQs")]


def page(path, title, body, desc, og_image=None, extra_head="", jsonld=None):
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if path.startswith(href) else ""}>{label}</a></li>'
        for href, label in NAV)
    canonical = BASE_URL + path
    og_img = BASE_URL + (og_image or "/assets/covers/big-love-og.jpg")
    full_title = title if title.startswith("Acacia Lantern") else f"{title} | Acacia Lantern Publishing"
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    banner = "" if LIVE else (
        '<div class="preview-bar"><div class="wrap">Preview in test mode. Nothing on this site can be bought yet, '
        'and no details you type are sent anywhere.</div></div>')
    robots = "" if INDEXABLE else '<meta name="robots" content="noindex, nofollow">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<link rel="canonical" href="{canonical}">
<link rel="preload" href="/assets/fonts/alegreya-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css" integrity="{_sri("css/site.css")}">
<link rel="icon" href="/assets/brand/acacia-lantern-mark.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Acacia Lantern Publishing">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
{extra_head}{ld}
</head>
<body>
<a class="skip" href="#main">Skip to the main content</a>
{banner}
<header class="site-head"><div class="wrap">
<a class="brand" href="/"><img class="full" src="/assets/brand/acacia-lantern-publishing-horizontal.svg" width="260" height="68" alt="Acacia Lantern Publishing, home"><img class="mark" src="/assets/brand/acacia-lantern-mark.svg" width="23" height="44" alt=""><span class="name">Acacia Lantern Publishing</span></a>
<nav class="nav wide" aria-label="Main"><ul>{nav}</ul></nav>
<details class="menu"><summary>Menu</summary><nav aria-label="Main"><ul>{nav}</ul></nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-foot"><div class="wrap cols">
<div>
<p><strong>Acacia Lantern Publishing</strong><br>Books for children from birth to fourteen. Contact: {contact_line()}</p>
<p>When you buy from us, you pay in US dollars. Amounts in other currencies are a guide only. Other shops set their own currency.</p>
<p class="ai"><a href="/about/#how-we-make-books">How we make books</a>: {e(AI_LINE)}</p>
</div>
<div><p class="sc">Shop</p><ul>
<li><a href="/shop/">All books</a></li>
<li><a href="/companies/faith/">Acacia Lantern Faith</a></li>
<li><a href="/companies/little-ones/">Acacia Lantern Little Ones</a></li>
<li><a href="/coming-soon/">Coming soon</a></li>
<li><a href="/bulk/">Schools, churches and bookshops</a></li>
</ul></div>
<div><p class="sc">Help</p><ul>
<li><a href="/where-to-buy/">Where to buy</a></li>
<li><a href="/delivery-returns/">Delivery and returns</a></li>
<li><a href="/faq/">FAQs</a></li>
<li><a href="/contact/">Contact</a></li>
<li><a href="/privacy/">Privacy</a></li>
<li><a href="/cookies/">Cookies</a></li>
<li><a href="/terms/">Terms of sale</a></li>
</ul></div>
</div></footer>
<script src="/assets/js/site.js" integrity="{_sri("js/site.js")}" defer></script>
</body>
</html>
"""


def write(path, content):
    out = DIST / path.lstrip("/")
    if path.endswith("/"):
        out = out / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")


def currency_switch():
    names = {"USD": "US dollars", "UGX": "Ugandan shillings", "KES": "Kenyan shillings", "GBP": "Pounds", "EUR": "Euros"}
    opts = "".join(f'<option value="{c}">{n} ({c})</option>' for c, n in names.items())
    return (f'<form class="cur" method="get" action=""><label for="cur">Show a guide price in</label> '
            f'<select id="cur" name="cur">{opts}</select> <button class="btn quiet small" type="submit">Show</button></form>')


def country_switch():
    """Hidden without JavaScript: the Amazon links then go to Amazon.com, which works everywhere."""
    opts = "".join(f'<option value="{c["code"]}">{e(c["country"])}</option>' for c in sorted(AMAZON[:-1], key=lambda c: c["country"]) + AMAZON[-1:])
    data = {c["code"]: {"paperback": c["paperback"], "ebook": c["ebook"], "far": bool(c.get("no_local")), "zones": c["zones"]} for c in AMAZON}
    return (f'<p class="cur" id="country-row" data-stores="{e(json.dumps(data))}" hidden><label for="country">Your country</label> '
            f'<select id="country">{opts}</select></p>')


def shop_label(host):
    return host.replace("www.amazon", "Amazon")


def draft_note():
    return ('<p class="note"><strong>Draft.</strong> This page is a draft and will be checked by a qualified '
            'person before the shop opens.</p>')


def contact_line():
    if CONTACT_EMAIL:
        return f'<a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>'
    return "[our email address, to be added before the shop opens]"


# ---------- pages ----------

def shelf_item(group):
    b = group[0]
    price = price_from(b)
    return (f'<li><a href="/books/{b["slug"]}/">{cover_img(b, "(min-width:1000px) 220px, (min-width:760px) 30vw, 44vw")}'
            f'<span class="t">{e(b["title"])}</span>'
            f'<span class="m">{e(ages_text(group))}</span>'
            f'<span class="m p">{e(price)}</span></a></li>')


def home():
    shelf = "".join(shelf_item(g) for g in title_groups()[1:])
    feat = BOOKS[0]
    fc = company_of(feat)
    body = f"""<div class="wrap">
<section class="intro">
<div class="intro-text">
<h1>Books to read together</h1>
<p>Bible stories, bedtime books and read-alouds for babies and young children.</p>
<div class="actions"><a class="btn" href="/shop/">See all the books</a></div>
<p class="aside-link">Buying for a school, church or shop? <a href="/bulk/">Ask for a group price</a>.</p>
</div>
<a class="feature" href="/books/{feat['slug']}/">
{cover_img(feat, "(min-width:860px) 380px, 90vw", eager=True)}
<span class="feature-label">New from {e(fc['name'])}</span>
<span class="t">{e(feat['title'])}</span>
<span class="m">{e(feat['description'][0])}</span>
</a>
</section>
<h2 class="shelf-head">More of our books</h2>
<ul class="shelf">{shelf}</ul>
<section class="groups">
<h2>For schools, churches and bookshops</h2>
<p>Tell us which books and roughly how many copies, and we will email you a price for printed copies or classroom use. <a href="/bulk/">Ask for a group price</a></p>
</section>
<h2>Who makes these books</h2>
<p class="prose">Acacia Lantern Publishing is a group of small companies, and each one makes one kind of book. The first books come from two of them: <a href="/companies/faith/">Acacia Lantern Faith</a>, which publishes Bible stories as Acacia Lantern Books, and <a href="/companies/little-ones/">Acacia Lantern Little Ones</a>, for babies and toddlers. <a href="/coming-soon/">Books in the making</a></p>
</div>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Acacia Lantern Publishing",
          "url": BASE_URL, "logo": BASE_URL + "/assets/brand/acacia-lantern-publishing-horizontal.svg"}
    write("/", page("/", "Acacia Lantern: books for young children",
                    body, "Bible stories, bedtime books and read-alouds for babies and young children. E-books and paperbacks from Acacia Lantern Publishing.",
                    jsonld=ld))


def shop():
    rows = []
    for b in BOOKS:
        c = company_of(b)
        fm = ", ".join(ed["label"].lower() for ed in b["editions"])
        rows.append(f"""<li data-age="{b['age']}" data-company="{b['company']}" data-formats="{formats(b)}">
<a href="/books/{b['slug']}/" tabindex="-1" aria-hidden="true">{cover_img(b, "140px")}</a>
<div><h2 class="row-title"><a href="/books/{b['slug']}/">{e(b['title'])}</a></h2>
<p class="m">{e(b['age_label'])} · {e(fm.capitalize())}</p>
<p class="m">{e(c['imprint'])}</p>
<p class="m"><strong>{e(price_from(b))}</strong></p></div></li>""")
    ages = sorted({b["age"] for b in BOOKS}, key=lambda a: int(a.split("-")[0]))
    age_opts = "".join(f'<option value="{a}">Ages {a.replace("-", " to ")}</option>' for a in ages)
    co_opts = "".join(f'<option value="{k}">{e(v["name"])}</option>' for k, v in COMPANIES.items())
    body = f"""<div class="wrap">
<h1>All books</h1>
<form id="filters" class="filters" hidden aria-label="Filter the books">
<div><label for="f-age">Age</label><select id="f-age" name="age"><option value="">All ages</option>{age_opts}</select></div>
<div><label for="f-co">Company</label><select id="f-co" name="company"><option value="">All companies</option>{co_opts}</select></div>
<div><label for="f-fmt">Format</label><select id="f-fmt" name="format"><option value="">E-book or paperback</option><option value="ebook">E-book</option><option value="paperback">Paperback</option></select></div>
<p id="count" class="count" role="status" aria-live="polite"></p>
</form>
<ul class="rows">{''.join(rows)}</ul>
<p class="after-list">More books are being made. <a href="/coming-soon/">See what is coming</a>.</p>
</div>"""
    write("/shop/", page("/shop/", "All books", body, "Every Acacia Lantern book you can buy now, with ages, formats and prices."))


def book_page(b):
    c = company_of(b)
    siblings = [x for x in BOOKS if x["title"] == b["title"] and x["slug"] != b["slug"]]
    eds = []
    for ed in b["editions"]:
        about = about_map(ed)
        about_attr = f' data-about="{e(json.dumps(about))}"' if about else ""
        shops = places(b, ed)
        if not shops:
            eds.append(f"""<div class="ed"><p class="fmt">{e(ed['label'])}</p>
<p class="soon-note">Not on sale yet. We will add it here when it is.</p></div>""")
            continue
        price = money_usd(ed["price_usd"]) if ed.get("price_usd") is not None else ""
        items = []
        for i, (kind, link, name, shop_note) in enumerate(shops):
            cls = "btn" if i == 0 else "btn quiet"
            attr = ""
            if kind == "own":
                text, shop_note = f"Buy from us, {price}" if price else "Buy from us", "EPUB file. Download link by email after payment."
            elif kind == "amazon":
                planned = shop_note
                attr = f' data-amazon="{ed["format"]}"'
                text = ("Buy the paperback on " if ed["format"] == "paperback" else "Kindle e-book on ") + '<span class="shop">Amazon.com</span>'
                shop_note = ("Printed and delivered by Amazon, at Amazon's price for your country." if ed["format"] == "paperback"
                             else "For Kindle and the Kindle app.") + planned
            else:
                text = f"{e(name)}"
            items.append(f'<li><a class="{cls}" href="{e(link)}"{attr}>{text}</a><p class="det">{e(shop_note)}</p></li>')
        far = ('<p class="det far" hidden>Amazon has no printed-book store for your country, so this goes to Amazon.com. '
               'Amazon shows at checkout whether it delivers to you and what delivery costs.</p>' if ed["format"] == "paperback" else "")
        eds.append(f"""<div class="ed"><p class="fmt">{e(ed['label'])}{f' <span class="price">{price}</span>' if price else ''}</p>
<p class="about"{about_attr} data-sold="{e(ed.get('sold_by', ''))}" hidden></p>
<ul class="shops">{''.join(items)}</ul>{far}</div>""")
    desc = "".join(f"<p>{e(p)}</p>" for p in b["description"])
    note = f'<p class="note">{e(b["title_note"])}</p>' if b.get("title_note") else ""
    sub = f'<p class="sub">{e(b["subtitle"])}</p>' if b.get("subtitle") else ""
    sib = "".join(f'<p class="sibling">Also for {e(x["age_label"].lower())}: <a href="/books/{x["slug"]}/">{e(x["title"])}, {e(x["age_label"])}</a></p>' for x in siblings)
    series = f"<tr><th>Series</th><td>{e(b['series'])}</td></tr>" if b.get("series") else ""
    bible = f"<tr><th>Bible passage</th><td>{e(b['bible'])}</td></tr>" if b.get("bible") else ""
    fmt_rows = "".join(f"<tr><th>{e(ed['label'])}</th><td>{e(ed['detail'])}</td></tr>" for ed in b["editions"])
    body = f"""<div class="wrap">
<p class="crumbs"><a href="/shop/">All books</a> › <a href="/companies/{b['company']}/">{e(c['name'])}</a></p>
<article class="book">
<div>{cover_img(b, eager=True)}</div>
<div>
<p class="imprint">{e(c['imprint'])}</p>
<h1>{e(b['title'])}</h1>
{sub}{note}
<p class="facts"><strong>{e(b['age_label'])}</strong>, {b['pages']} pages, in {e(b['language'])}</p>
{sib}
<h2 class="buy-head">Where to buy</h2>
{country_switch() if any(k[0] == "amazon" for ed in b["editions"] for k in places(b, ed)) else ""}{currency_switch() if on_sale(b) else ""}
<div class="buy">{''.join(eds)}</div>
<h2>About this book</h2>
{desc}
<p class="group-link">Buying 20 or more for a school, church or shop? <a href="/bulk/?book={b['slug']}">Ask for a group price</a>.</p>
<h2>Details</h2>
<table class="details">
<tr><th>Published by</th><td>{e(c['imprint'])}</td></tr>
{series}{bible}{fmt_rows}
<tr><th>How it was made</th><td>{e(b['how_made'])} <a href="/about/#how-we-make-books">How we make books</a></td></tr>
</table>
</div>
</article>
</div>"""
    offers = []
    for ed in b["editions"]:
        if ed.get("price_usd") is not None:
            offers.append({"@type": "Offer", "price": f"{ed['price_usd']:.2f}", "priceCurrency": "USD",
                           "availability": "https://schema.org/InStock" if LIVE else "https://schema.org/PreOrder",
                           "url": BASE_URL + f"/books/{b['slug']}/"})
    ld = {"@context": "https://schema.org", "@type": ["Book", "Product"], "name": b["title"],
          "image": BASE_URL + f"/assets/covers/{b['cover']}-og.jpg",
          "description": " ".join(b["description"]), "inLanguage": "en",
          "numberOfPages": b["pages"], "typicalAgeRange": b["age"],
          "publisher": {"@type": "Organization", "name": c["imprint"]},
          "brand": {"@type": "Brand", "name": "Acacia Lantern Publishing"}}
    if b.get("subtitle"):
        ld["alternativeHeadline"] = b["subtitle"]
    if offers:
        ld["offers"] = offers
    meta_desc = f"{b['title']}, {b['age_label'].lower()}. {b['description'][0]}"[:300]
    write(f"/books/{b['slug']}/", page(f"/books/{b['slug']}/", f"{b['title']} ({b['age_label']})", body, meta_desc,
                                       og_image=f"/assets/covers/{b['cover']}-og.jpg", jsonld=ld))


def company_page(slug, c):
    books = [b for b in BOOKS if b["company"] == slug]
    body = f"""<div class="wrap">
<div class="co-logo"><img src="/assets/brand/{c['logo']}" width="320" height="84" alt=""></div>
<h1 class="co-title">{e(c['name'])}</h1>
<p class="prose">{e(c['blurb'])}</p>
<ul class="shelf">{''.join(shelf_item(g) for g in title_groups() if g[0]['company'] == slug)}</ul>
</div>"""
    write(f"/companies/{slug}/", page(f"/companies/{slug}/", c["name"], body, c["blurb"]))


def bulk():
    opts = "".join(
        f'<label class="check"><input type="checkbox" name="books" value="{b["slug"]}"> {e(b["title"])} ({e(b["age_label"])})</label>'
        for b in BOOKS)
    turnstile = (f'<div class="cf-turnstile" data-sitekey="{e(TURNSTILE_SITE_KEY)}"></div>' if LIVE else
                 '<p class="hint">[In the live site a short "are you human" check from Cloudflare appears here.]</p>')
    head = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>' if LIVE else ""
    body = f"""<div class="wrap prose">
<h1>For schools, churches and bookshops</h1>
<p>If you are buying books for a group, we can quote for printed copies delivered in Uganda, and talk about e-book use in a classroom or Sunday school. Prices and delivery depend on the number of copies and where you are, so we answer each request by email.</p>
<form method="post" action="/api/quote" novalidate>
<div class="field"><label for="q-name">Your name</label><input type="text" id="q-name" name="name" autocomplete="name" required maxlength="100"></div>
<div class="field"><label for="q-org">School, church or shop</label><input type="text" id="q-org" name="organisation" autocomplete="organization" required maxlength="150"></div>
<div class="field"><label for="q-country">Country</label><input type="text" id="q-country" name="country" autocomplete="country-name" required maxlength="80"></div>
<div class="field"><label for="q-email">Email address</label><p class="hint" id="q-email-hint">We use this only to reply to you.</p><input type="email" id="q-email" name="email" autocomplete="email" required maxlength="200" aria-describedby="q-email-hint"></div>
<fieldset><legend>Which books?</legend>{opts}</fieldset>
<div class="field"><label for="q-qty">Roughly how many copies in total?</label><input type="text" id="q-qty" name="quantity" inputmode="numeric" required maxlength="20"></div>
<div class="field"><label for="q-msg">Anything else we should know? (optional)</label><textarea id="q-msg" name="message" maxlength="2000"></textarea></div>
<div class="hp" aria-hidden="true"><label for="q-web">Leave this empty</label><input type="text" id="q-web" name="website" tabindex="-1" autocomplete="off"></div>
{turnstile}
<p><button class="btn" type="submit">Send request</button></p>
<p class="hint">We keep your request only as long as we need it to answer you and arrange any order. See our <a href="/privacy/">privacy notice</a>.</p>
</form>
</div>"""
    write("/bulk/", page("/bulk/", "For schools, churches and bookshops", body,
                         "Quotes for printed copies and group use of Acacia Lantern books for schools, churches and bookshops.",
                         extra_head=head))
    sent = """<div class="wrap prose"><h1>Thank you, we have your request</h1>
<p>We will reply by email, usually within two working days.</p><p><a href="/shop/">Back to the books</a></p></div>"""
    write("/bulk/sent/", page("/bulk/sent/", "Request sent", sent, "Your quote request has been received."))


def about():
    body = f"""<div class="wrap prose">
<h1>About Acacia Lantern</h1>
<p>Acacia Lantern Publishing makes books for children, from board-book age to early teens. The group is made up of small companies, and each one makes one kind of book: faith, books for babies and toddlers, picture books, social and emotional learning, comics, activity books, non-fiction, learning to read and fiction for older children.</p>
<p>Every story is meant to be read together. We write for the grown-up holding the book as much as for the child listening, and we want children from many backgrounds, including African children, to see themselves in our pages.</p>
<h2 id="how-we-make-books">How we make books</h2>
<p>{e(AI_LINE)}</p>
<p>Each book goes through a set of checks before it is published: the story is read for safety and age fit, Bible stories are checked line by line against a public-domain translation, and the art is checked for accuracy and for anything that could upset or mislead a young child. A person signs off every book.</p>
<h2>Our companies</h2>
<ul>
<li><a href="/companies/faith/">Acacia Lantern Faith</a>, published as Acacia Lantern Books</li>
<li><a href="/companies/little-ones/">Acacia Lantern Little Ones</a></li>
<li>Acacia Lantern Picture Books, Heart, Comics, Play, Discover, Learning and Stories: <a href="/coming-soon/">books coming soon</a></li>
</ul>
</div>"""
    write("/about/", page("/about/", "About us", body, "Who we are and how Acacia Lantern books are made, including how we use AI tools."))


FAQ = [
    ("What do I get when I buy an e-book?",
     "A file you can open on a phone, tablet, computer or e-reader. The download link arrives by email straight after payment."),
    ("Which devices can read the e-books?",
     "Our e-books are fixed-layout EPUB files, which keep each page looking like the printed book. They open in Apple Books, Google Play Books and most EPUB reading apps. [To test on Kindle and common Android apps before the shop opens.]"),
    ("How do I pay?",
     "By card or mobile money. Payment happens on our checkout provider's secure page, so we never see your card or mobile money details. [Payment options to be confirmed when the checkout is set up.]"),
    ("Can I buy a paperback?",
     "Yes, through Amazon, which prints each copy to order and delivers it. The button on each book's page opens the Amazon store for your country. In Uganda we plan to take orders for printed copies once a local print run is arranged."),
    ("Where else can I buy the e-books?",
     "Each book's page lists every shop that sells it. The words and pictures are the same in all of them, so choose the one that suits your device and how you like to pay."),
    ("Are the books made with AI?", AI_LINE),
    ("Are these books for children to use the website?",
     "No. The shop is for parents, carers, teachers and churches. We do not create accounts for children or collect information about them."),
    ("Can I get a refund?", "Yes, in the cases set out on our delivery and returns page."),
]


def faq():
    items = "".join(f"<h2>{e(q)}</h2><p>{e(a)}</p>" for q, a in FAQ)
    body = f'<div class="wrap prose"><h1>Questions</h1>{items}<p>Still stuck? <a href="/contact/">Contact us</a>.</p></div>'
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ if "[" not in a]}
    write("/faq/", page("/faq/", "Questions", body, "Answers about e-books, devices, paying, paperbacks and how our books are made.", jsonld=ld))


def where_to_buy():
    by_host = {}
    for c in AMAZON:
        if not c.get("no_local"):
            by_host.setdefault(c["paperback"], []).append(c["country"])
    rows = "".join(f"<tr><th>{e(', '.join(cs))}</th><td>{e(shop_label(h))}</td></tr>" for h, cs in by_host.items())
    named = {k for b in BOOKS for ed in b["editions"] for _, _, k, _ in places(b, ed) if k}
    others = "".join(f"<li><strong>{e(st['name'])}</strong>: {e(st['note'])}{'' if LIVE else ' (Planned: we have no account there yet.)'}</li>"
                     for st in STORES["stores"].values() if st["name"] in named)
    body = f"""<div class="wrap prose">
<h1>Where to buy our books</h1>
<p>Open a <a href="/shop/">book's page</a> to see every shop that sells it. Not every book is in every shop yet.</p>
<h2>E-books</h2>
<ul><li><strong>From us</strong>: an EPUB file, with a download link by email.</li>
<li><strong>Amazon Kindle</strong>: for Kindle and the Kindle app.</li>{others}</ul>
<h2>Paperbacks</h2>
<p>Amazon prints and delivers our paperbacks. The button on each book's page opens the store for your country:</p>
<table class="details">{rows}<tr><th>Everywhere else, including Uganda and Kenya</th><td>Amazon.com</td></tr></table>
<p>If your country has no Amazon store, Amazon.com shows at checkout whether it delivers to you and what delivery costs. For a school, church or shop, <a href="/bulk/">ask us for a group price</a>.</p>
</div>"""
    write("/where-to-buy/", page("/where-to-buy/", "Where to buy our books", body,
                                 "Every shop that sells Acacia Lantern e-books and paperbacks, and the Amazon store for each country."))


def delivery_returns():
    body = f"""<div class="wrap prose">
<h1>Delivery and returns</h1>
{draft_note()}
<h2>E-books</h2>
<p>After payment you get an email with a download link. The link can be used up to 5 times. If it does not arrive within an hour, check your spam folder, then <a href="/contact/">contact us</a> and we will send it again.</p>
<p>Because an e-book can be downloaded straight away, at checkout you will be asked to agree to the download starting at once. Once you do, you cannot cancel just because you changed your mind. If the file is faulty or will not open, we will replace it or refund you.</p>
<h2>Paperbacks bought on Amazon</h2>
<p>Amazon prints, delivers and handles returns for these orders, under Amazon's own terms.</p>
<h2>Printed copies in Uganda</h2>
<p>When we start taking orders for printed copies in Uganda, delivery times and costs will be shown before you pay. You will have 14 days from delivery to return an unused book if you change your mind. If a book arrives damaged or faulty, we will replace it or refund you, including postage.</p>
<h2>Orders for schools, churches and bookshops</h2>
<p>Delivery and returns are set out in your quote.</p>
</div>"""
    write("/delivery-returns/", page("/delivery-returns/", "Delivery and returns", body, "How e-books are delivered, how paperbacks are sold, and how returns and refunds work."))


def contact():
    body = f"""<div class="wrap prose">
<h1>Contact</h1>
<p>Email us at {contact_line()}. We usually reply within two working days.</p>
<p>For orders of 20 or more copies, please use the <a href="/bulk/">quote form</a> so we have the details we need.</p>
<p>To report a security problem with this website, see our <a href="/.well-known/security.txt">security contact</a>.</p>
</div>"""
    write("/contact/", page("/contact/", "Contact", body, "How to contact Acacia Lantern Publishing."))


def privacy():
    body = f"""<div class="wrap prose">
<h1>Privacy notice</h1>
{draft_note()}
<p>This notice explains what information we collect through this website, why, and what you can ask us to do with it.</p>
<h2>Who we are</h2>
<p>Acacia Lantern Publishing. [Registered name, address and data protection registration number to be added.] Contact: {contact_line()}.</p>
<h2>What we collect</h2>
<ul>
<li><strong>When you buy:</strong> your name, email address, country and, for printed copies, your delivery address. Our checkout provider collects these on our behalf. Card and mobile money details are handled by the payment company and never reach us.</li>
<li><strong>When you ask for a quote:</strong> your name, organisation, country, email address and the details you write in the form.</li>
<li><strong>When you browse:</strong> nothing that identifies you. We set no cookies and run no advertising or tracking. Our web host keeps basic technical logs to protect the site from attack.</li>
</ul>
<h2>Why we use it</h2>
<p>To deliver what you bought, to answer your request, to keep records the law requires, and to protect the site from misuse. We do not sell your information and do not send marketing emails unless you ask for them.</p>
<h2>Children</h2>
<p>This website is for adults. We do not knowingly collect information from or about children.</p>
<h2>Who we share it with</h2>
<p>Our checkout provider, our payment company, our web host and our email provider, only so they can do their part. Some are outside Uganda, so your information may be stored abroad under their protections. [Names and locations to be listed once accounts are set up.]</p>
<h2>How long we keep it</h2>
<p>Order records for as long as tax law requires. Quote requests for up to 12 months after we last hear from you, unless they become an order.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete your information, or object to how we use it, by emailing us. If you are not happy with our answer, you can complain to Uganda's Personal Data Protection Office, or to the data protection authority where you live.</p>
</div>"""
    write("/privacy/", page("/privacy/", "Privacy notice", body, "What information Acacia Lantern collects, why, and your rights."))


def cookies():
    body = f"""<div class="wrap prose">
<h1>Cookies</h1>
{draft_note()}
<p>Our own pages set no cookies and use no tracking. If you choose a currency or a country, your choice is kept in the page address, not in a cookie. To suggest the right Amazon store we look at the time zone your browser is set to. That happens on your own device and is not sent to us.</p>
<p>When you press a Buy button, you move to our checkout provider's pages or to the shop you chose, such as Amazon. Those pages may set their own cookies, which are described in that company's own cookie policy.</p>
</div>"""
    write("/cookies/", page("/cookies/", "Cookies", body, "Our pages set no cookies. Here is what happens at checkout."))


def terms():
    body = f"""<div class="wrap prose">
<h1>Terms of sale</h1>
{draft_note()}
<p>These terms apply when you buy an e-book from us on this website. If you buy from Amazon or another shop, that shop's terms apply. [Seller's registered name and address to be added.]</p>
<h2>Prices and payment</h2>
<p>Prices are charged in US dollars and include any VAT our checkout provider must collect for your country. Amounts shown in other currencies are a guide only. Your bank or mobile money provider may charge for currency conversion.</p>
<h2>E-books</h2>
<p>You get a personal licence to read the e-book on your own devices and share it within your household. Please do not upload it, sell it or share it more widely. Rules on cancelling are on our <a href="/delivery-returns/">delivery and returns page</a>.</p>
<h2>Printed copies</h2>
<p>Delivery, cancellation and returns are set out on our delivery and returns page.</p>
<h2>Our responsibility</h2>
<p>Nothing in these terms takes away rights you have by law in the country where you live.</p>
<h2>Law</h2>
<p>[Governing law to be confirmed by our lawyer.]</p>
</div>"""
    write("/terms/", page("/terms/", "Terms of sale", body, "The terms that apply when you buy from Acacia Lantern."))


def coming_soon():
    items = "".join(f"<li>{e(t['title'])}<span>{e(t['company'])}</span></li>" for t in DATA["coming_soon"])
    body = f"""<div class="wrap">
<h1>Coming soon</h1>
<p class="prose">These books are being written, illustrated or checked now. We will add each one to the shop when it is ready, and we will not take orders before then.</p>
<ul class="soon">{items}</ul>
</div>"""
    write("/coming-soon/", page("/coming-soon/", "Coming soon", body, "Acacia Lantern books in development."))


def not_found():
    body = """<div class="wrap prose"><h1>We could not find that page</h1>
<p>It may have moved, or the address may have a typo.</p>
<p><a href="/shop/">See all the books</a> or <a href="/">go to the home page</a>.</p></div>"""
    write("/404.html", page("/404.html", "Page not found", body, "Page not found."))


def preview_checkout():
    if LIVE:
        return
    body = """<div class="wrap prose"><h1>This is where checkout will open</h1>
<p>In the live shop, this button opens the shop named on it: our own secure payment page for "Buy from us", or the book's page at Amazon or another shop.</p>
<p>Nothing has been charged and nothing has been sent. This is a preview.</p>
<p><a href="/shop/">Back to the books</a></p></div>"""
    write("/preview-checkout/", page("/preview-checkout/", "Preview checkout", body, "Preview of where checkout opens."))


def extras():
    paths = ["/", "/shop/", "/bulk/", "/about/", "/faq/", "/where-to-buy/", "/delivery-returns/", "/contact/",
             "/privacy/", "/cookies/", "/terms/", "/coming-soon/"]
    paths += [f"/books/{b['slug']}/" for b in BOOKS] + [f"/companies/{k}/" for k in COMPANIES]
    sm = "".join(f"<url><loc>{BASE_URL}{p}</loc></url>" for p in paths)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    robots = (f"User-agent: *\nDisallow:\n\nSitemap: {BASE_URL}/sitemap.xml\n" if INDEXABLE
              else "User-agent: *\nDisallow: /\n")
    write("/robots.txt", robots)
    sec_contact = f"mailto:{SECURITY_EMAIL}" if SECURITY_EMAIL else "mailto:[security address to be set up]"
    write("/.well-known/security.txt",
          f"Contact: {sec_contact}\nExpires: 2027-12-31T23:59:59Z\nPreferred-Languages: en\n"
          f"Canonical: {BASE_URL}/.well-known/security.txt\n")
    shutil.copy(SRC / "_headers", DIST / "_headers")


def main():
    if LIVE and not (CONTACT_EMAIL and SECURITY_EMAIL and TURNSTILE_SITE_KEY):
        sys.exit("Live build stopped: set CONTACT_EMAIL, SECURITY_EMAIL and TURNSTILE_SITE_KEY at the top of build.py first.")
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SRC / "assets", DIST / "assets")
    home(); shop(); bulk(); about(); faq(); where_to_buy(); delivery_returns(); contact()
    privacy(); cookies(); terms(); coming_soon(); not_found(); preview_checkout()
    for b in BOOKS:
        book_page(b)
    for k, v in COMPANIES.items():
        company_page(k, v)
    extras()
    print(f"Built {'LIVE' if LIVE else 'PREVIEW'} site into {DIST}")


if __name__ == "__main__":
    main()
