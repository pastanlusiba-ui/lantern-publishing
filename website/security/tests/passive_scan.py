"""Passive security scan of OUR OWN local preview only (done by Claude Duet acting as Chief Security Officer).

Stands in for an OWASP ZAP baseline scan, which could not be downloaded in the build environment.
Run: python3 -I passive_scan.py http://127.0.0.1:8080   (refuses any host that is not this computer)
"""
import re, sys, urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080"
if urlparse(BASE).hostname not in ("127.0.0.1", "localhost"):
    sys.exit("This script only scans the local preview.")

NEED = {
    "content-security-policy": None, "x-content-type-options": "nosniff", "referrer-policy": None,
    "permissions-policy": None, "cross-origin-opener-policy": "same-origin", "x-frame-options": "DENY",
}
findings, seen, queue = [], set(), ["/"]

class P(HTMLParser):
    def __init__(s): super().__init__(); s.links, s.ext, s.inline, s.forms = [], [], [], []
    def handle_starttag(s, t, a):
        a = dict(a)
        for k in ("href", "src", "action"):
            v = a.get(k)
            if not v: continue
            u = urlparse(v)
            if t == "link" and a.get("rel") in ("canonical", "alternate"): continue  # address of the page, not loaded
            if u.scheme in ("http", "https") and u.hostname not in ("127.0.0.1", "localhost"):
                if t in ("script", "link", "img", "iframe", "form") or k == "src": s.ext.append((t, v))
            elif t == "a" and k == "href" and not u.scheme and not v.startswith("#") and not v.startswith("mailto"):
                s.links.append(v)
        if t == "form": s.forms.append(a)
        if "style" in a or any(k.startswith("on") for k in a): s.inline.append(t)
        if t == "script" and "src" not in a and a.get("type") != "application/ld+json": s.inline.append("script")
    def handle_data(s, d): pass

def get(path, method="GET"):
    req = urllib.request.Request(urljoin(BASE, path), method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as r: return r.status, dict((k.lower(), v) for k, v in r.headers.items()), r.read()
    except urllib.error.HTTPError as e: return e.code, dict((k.lower(), v) for k, v in e.headers.items()), e.read()

pages = 0
while queue:
    path = urlparse(queue.pop()).path or "/"
    if path in seen: continue
    seen.add(path)
    st, h, body = get(path)
    ct = h.get("content-type", "")
    for k, want in NEED.items():
        if "text/html" in ct and (k not in h or (want and h[k] != want)): findings.append(f"{path}: header {k} missing or wrong")
    if "server" in h and re.search(r"\d", h["server"]) and "SimpleHTTP" not in h["server"]:
        findings.append(f"{path}: server version shown ({h['server']})")
    if "set-cookie" in h: findings.append(f"{path}: sets a cookie")
    if "text/html" not in ct or st != 200: continue
    pages += 1
    p = P(); p.feed(body.decode("utf-8", "replace"))
    csp = h.get("content-security-policy", "")
    if "unsafe-inline" in csp or "unsafe-eval" in csp: findings.append(f"{path}: CSP allows unsafe code")
    for t, v in p.ext:
        if not (path.startswith("/bulk") and "challenges.cloudflare.com" in v): findings.append(f"{path}: loads outside {t} {v}")
    for t in p.inline: findings.append(f"{path}: inline {t} code or style")
    for f in p.forms:
        act = f.get("action", "")
        if urlparse(act).scheme: findings.append(f"{path}: form posts off-site to {act}")
        if f.get("method", "get").lower() == "post" and "/api/quote" not in act: findings.append(f"{path}: unexpected POST form {act}")
    if re.search(rb"(api[_-]?key|secret|password|BEGIN [A-Z ]*PRIVATE)", body, re.I): findings.append(f"{path}: secret-like words in page")
    queue += [l for l in p.links if urlparse(urljoin(BASE, l)).hostname in ("127.0.0.1", "localhost")]

# Extra probes, all against the local preview
for probe in ["/.git/config", "/../build.py", "/%2e%2e/build.py", "/_headers", "/dist/", "/assets/", "/.env"]:
    st, h, body = get(probe)
    if st == 200 and len(body) and b"<title>Page not found" not in body: findings.append(f"probe {probe}: returned {st}, {len(body)} bytes")
st, h, _ = get("/api/quote")
if st not in (404, 405): findings.append(f"GET /api/quote returned {st}")
st, h, body = get("/.well-known/security.txt")
if st != 200 or b"Expires:" not in body or b"Contact:" not in body: findings.append("security.txt missing Contact or Expires")

print(f"Pages crawled: {pages}")
print(f"Findings: {len(findings)}")
for f in findings: print(" -", f)
