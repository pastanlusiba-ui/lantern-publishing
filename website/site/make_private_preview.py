"""Copy the built preview into a folder that works as a multi-file Claude artifact:
root-relative links become relative, folders point at index.html, SRI removed
(CSS is rewritten), and the currency picker and group form work without a server."""
import os, re, shutil, sys
src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out): shutil.rmtree(out)
shutil.copytree(src, out, ignore=shutil.ignore_patterns('_headers', '_redirects', 'sitemap.xml', 'robots.txt'))

def rel(target, page_dir):
    path, sep, rest = re.match(r'([^?#]*)([?#]?)(.*)', target).groups()
    if path.endswith('/') or path == '':
        path = path + 'index.html'
    r = os.path.relpath(path.lstrip('/') or 'index.html', page_dir or '.')
    return r + (sep + rest if sep else '')

attr = re.compile(r'\b(href|src|action)="(/[^"/][^"]*|/)"')
srcset = re.compile(r'srcset="([^"]*)"')
for root, _, files in os.walk(out):
    for f in files:
        p = os.path.join(root, f)
        d = os.path.relpath(root, out)
        d = '' if d == '.' else d
        if f.endswith('.html'):
            s = open(p, encoding='utf-8').read()
            s = attr.sub(lambda m: f'{m.group(1)}="{rel(m.group(2), d)}"', s)
            s = srcset.sub(lambda m: 'srcset="' + ', '.join(
                (rel(x.split()[0], d) + ' ' + ' '.join(x.split()[1:])).strip() if x.strip().startswith('/') else x.strip()
                for x in m.group(1).split(',')) + '"', s)
            s = re.sub(r'\s+integrity="[^"]*"', '', s)
            s = re.sub(r'\s+crossorigin="[^"]*"', '', s)
            if p == os.path.join(out, 'index.html'):
                s = s.replace('</title>', '</title>\n<meta name="claude:search" content="Test-mode preview of the Acacia Lantern Publishing bookshop website for children\'s e-books and paperbacks. Browse the shop, book pages, group prices for schools and churches, About and FAQs. Warm paper colours with lantern artwork. No real checkout.">', 1)
            open(p, 'w', encoding='utf-8').write(s)
        elif f == 'site.css':
            s = open(p, encoding='utf-8').read()
            s = re.sub(r'url\("/assets/', 'url("../', s)
            open(p, 'w', encoding='utf-8').write(s)
        elif f == 'site.js':
            s = open(p, encoding='utf-8').read()
            s = s.replace('sel.addEventListener("change", function () { sel.form.submit(); });',
                          'if (!sel.dataset.bound) { sel.dataset.bound = "1";\n        sel.addEventListener("change", function () { applyCurrency(sel.value); });\n        sel.form.addEventListener("submit", function (e) { e.preventDefault(); applyCurrency(sel.value); }); }')
            s = s.replace('})();', '''  // Preview page only: the group-price form has no server here, so show the thank-you page.
  var q = document.querySelector("form[action*='api/quote']");
  if (q) {
    q.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!q.checkValidity()) { q.reportValidity(); return; }
      window.location.href = new URL("sent/index.html", window.location.href).href;
    });
  }
})();''')
            open(p, 'w', encoding='utf-8').write(s)
print('ok', out)
