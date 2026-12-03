#!/usr/bin/env python3
"""Turn this repository's own site into forwarding pages to the Explorer's home in the Data Asset Management Hub (D-40).

Owner decision (3 Dec 2026): the Explorer lives in the Hub. The full site is still built and checked here (the Hub installs
it from a pinned commit), but what this repository publishes is a forwarding page for every page, so old links,
bookmarks and shared addresses land on the same page in the Hub, keeping any #section.

  python3 -I tools/retire.py out forward

- Each page: a meta refresh and a canonical link to its Hub address, noindex, a strict Content Security Policy with no
  inline script, and a plain link for anyone whose browser does not follow the refresh.
- assets/retired.js keeps the #section, and only ever forwards to the Hub's address (allowlist).
- vocab/ is published unchanged: the vocabulary's first identifiers (22 Nov to 3 Dec 2026) use this address and must keep
  resolving; the files declare each one owl:sameAs its canonical identifier in the Hub (D-41).
- sw.js is replaced by one that clears this app's offline copies and unregisters itself, so an installed copy of the old
  app cannot keep showing old pages.
"""
import html
import os
import shutil
import sys
from pathlib import Path

HUB = "https://gds-dtx.github.io/data-asset-management-hub/dam-policy-explorer/"
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; "
       "base-uri 'none'; form-action 'none'; object-src 'none'")
RETIRED_JS = """// Forward to the same place in the Data Asset Management Hub, keeping any #section (tools/retire.py, D-40).
(function () {
  var t = document.documentElement.getAttribute('data-target');
  if (t && /^https:\\/\\/gds-dtx\\.github\\.io\\/data-asset-management-hub\\/dam-policy-explorer\\//.test(t)) {
    var h = location.hash && t.indexOf('#') < 0 ? location.hash : '';
    location.replace(t + h);
  }
})();
"""
SW_JS = """/* D-40 (3 Dec 2026): the DAM Policy Explorer moved into the Data Asset Management Hub. This replaces the old offline
   worker: it removes the app's offline copies and unregisters itself, so an installed copy shows the forwarding pages. */
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('dpe-') === 0; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.registration.unregister(); }).then(function () { return self.clients.matchAll(); })
    .then(function (cs) { cs.forEach(function (c) { if (c.url && 'navigate' in c) { c.navigate(c.url); } }); }));
});
"""


def page(target, depth):
    t = html.escape(target, quote=True)
    js = "../" * depth + "assets/retired.js"
    return ('<!doctype html><html lang="en-GB" data-target="' + t + '"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'
            '<meta name="dpe-retired" content="2026-12-03"><meta name="robots" content="noindex">'
            '<title>The DAM Policy Explorer has moved to the Data Asset Management Hub</title>'
            '<meta name="description" content="The DAM Policy Explorer is now part of the Data Asset Management Hub. This address forwards there.">'
            f'<link rel="canonical" href="{t}"><meta http-equiv="refresh" content="0; url={t}">'
            f'<script src="{js}"></script></head><body><main><h1>The DAM Policy Explorer has moved</h1>'
            '<p>It is now part of the Data Asset Management Hub, with the same content. '
            f'<a href="{t}">Go to this page in the Hub</a>.</p></main></body></html>\n')


def build(src, dst):
    src, dst = Path(src), Path(dst)
    shutil.rmtree(dst, ignore_errors=True)
    dst.mkdir(parents=True)
    n = 0
    for f in sorted(src.rglob("*.html")):
        rel = f.relative_to(src).as_posix()
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(HUB + rel, rel.count("/")), encoding="utf-8")
        n += 1
    (dst / "404.html").write_text(page(HUB, 0), encoding="utf-8")
    (dst / "assets").mkdir(exist_ok=True)
    (dst / "assets" / "retired.js").write_text(RETIRED_JS, encoding="utf-8")
    (dst / "sw.js").write_text(SW_JS, encoding="utf-8")
    if (src / "vocab").is_dir():
        shutil.copytree(src / "vocab", dst / "vocab")
    (dst / ".nojekyll").write_text("", encoding="utf-8")
    return n


if __name__ == "__main__":
    if len(sys.argv) != 3 or not os.path.isdir(sys.argv[1]):
        sys.exit("usage: python3 -I tools/retire.py <built site> <forwarding site>")
    print(f"D-40: {build(sys.argv[1], sys.argv[2])} forwarding pages to {HUB}")
