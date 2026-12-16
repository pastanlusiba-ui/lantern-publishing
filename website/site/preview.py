#!/usr/bin/env python3
"""Local preview server (done by Claude Duet acting as Chief IT Officer).

Serves dist/ on http://127.0.0.1:8080 with the same headers as src/_headers,
and a mock /api/quote that checks the form like the live function but sends
nothing and stores nothing. For local testing only.
"""
import http.server, socketserver, sys, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


def load_headers():
    rules, cur = [], None
    for line in (ROOT / "src" / "_headers").read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" "):
            cur = (line.strip(), []); rules.append(cur)
        else:
            cur[1].append(line.strip())
    return rules


RULES = load_headers()


def headers_for(path):
    out = {}
    for pattern, lines in RULES:
        if pattern.endswith("*") and path.startswith(pattern[:-1]) or path == pattern:
            for l in lines:
                if l.startswith("!"):
                    out.pop(l[1:].strip(), None)
                else:
                    k, v = l.split(":", 1); out[k.strip()] = v.strip()
    out.pop("Strict-Transport-Security", None)  # not over plain local http
    if "Content-Security-Policy" in out:
        out["Content-Security-Policy"] = out["Content-Security-Policy"].replace("; upgrade-insecure-requests", "")
    return out


FIELDS = {"name": 100, "organisation": 150, "country": 80, "email": 200, "quantity": 20, "message": 2000}


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(DIST), **k)

    def end_headers(self):
        for k, v in headers_for(urllib.parse.urlparse(self.path).path).items():
            self.send_header(k, v)
        super().end_headers()

    def list_directory(self, path):
        # Cloudflare Pages never lists folders; behave the same locally.
        self.send_error(404)
        return None

    def do_GET(self):
        if urllib.parse.urlparse(self.path).path in ("/_headers", "/_redirects"):
            return self.send_error(404)  # Pages reads these files but does not serve them [TO VERIFY on staging]
        return super().do_GET()

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = (DIST / "404.html").read_bytes()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
            return
        super().send_error(code, message, explain)

    def do_POST(self):
        if urllib.parse.urlparse(self.path).path != "/api/quote":
            return self.send_error(405)
        n = int(self.headers.get("Content-Length") or 0)
        if n > 10000:
            return self._reply(413, "The form was too long to send.")
        form = urllib.parse.parse_qs(self.rfile.read(n).decode("utf-8", "replace"))
        if form.get("website", [""])[0]:
            return self._redirect()  # honeypot filled: pretend success, drop it
        for f, mx in FIELDS.items():
            v = form.get(f, [""])[0].strip()
            if f != "message" and not v:
                return self._reply(400, f"Please fill in {f}.")
            if len(v) > mx:
                return self._reply(400, f"{f} is too long.")
        if "@" not in form["email"][0] or "\n" in form["email"][0]:
            return self._reply(400, "Please check the email address.")
        self.log_message("mock quote accepted (nothing stored, nothing sent)")
        self._redirect()

    def _redirect(self):
        self.send_response(303); self.send_header("Location", "/bulk/sent/"); self.end_headers()

    def _reply(self, code, msg):
        page = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
                '<title>Please check the form - Acacia Lantern Publishing</title><link rel="stylesheet" href="/assets/css/site.css"></head>'
                f'<body><main class="wrap" id="main"><h1>Please check the form</h1><p>{msg}</p><p><a href="/bulk/">Go back to the form</a></p></main></body></html>')
        b = page.encode(); self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)


socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), H) as s:
    print(f"Preview on http://127.0.0.1:{PORT}")
    s.serve_forever()
