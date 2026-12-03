#!/usr/bin/env python3
"""D-40 checks for the forwarding site (tools/retire.py), with negative tests.

  python3 -I tests/check_retire.py out forward [--negative]

R1 every page of the built site has a forwarding page whose canonical, refresh, data-target and link all name the same
   page in the Hub, and nothing else
R2 no inline script or style, and the strict Content Security Policy is on every page
R3 the vocabulary files are published byte for byte (identifiers never change)
R4 sw.js clears the old offline copies and unregisters itself
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

HUB = "https://gds-dtx.github.io/data-asset-management-hub/dam-policy-explorer/"


def check(src, fwd):
    src, fwd, bad = Path(src), Path(fwd), []
    for f in sorted(src.rglob("*.html")):
        rel = f.relative_to(src).as_posix(); p = fwd / rel; want = HUB + rel
        if not p.exists():
            bad.append(f"R1 {rel} has no forwarding page"); continue
        h = p.read_text(encoding="utf-8")
        urls = set(re.findall(r'(?:href|data-target)="([^"]+)"', h)) | set(re.findall(r'url=([^"]+)"', h))
        if urls != {want}: bad.append(f"R1 {rel} forwards to {sorted(urls)}, not {want}")
        if re.search(r"<script(?![^>]*\bsrc=)", h) or re.search(r"\sstyle=|<style", h): bad.append(f"R2 {rel} has inline script or style")
        if "script-src 'self'" not in h: bad.append(f"R2 {rel} lacks the Content Security Policy")
    for f in sorted((src / "vocab").glob("*")) if (src / "vocab").is_dir() else []:
        g = fwd / "vocab" / f.name
        if not g.exists() or g.read_bytes() != f.read_bytes(): bad.append(f"R3 vocab/{f.name} is not published unchanged")
    sw = (fwd / "sw.js").read_text(encoding="utf-8") if (fwd / "sw.js").exists() else ""
    if "unregister()" not in sw or "caches.delete" not in sw: bad.append("R4 sw.js does not clear the old offline copies and unregister")
    js = (fwd / "assets" / "retired.js").read_text(encoding="utf-8") if (fwd / "assets" / "retired.js").exists() else ""
    if "gds-dtx\\.github\\.io\\/data-asset-management-hub\\/dam-policy-explorer" not in js: bad.append("R1 retired.js does not limit forwarding to the Hub")
    return bad


def negatives(src, fwd):
    def broken(fn):
        t = Path(tempfile.mkdtemp()) / "f"; shutil.copytree(fwd, t); fn(t); return check(src, t)
    first = min(Path(src).rglob("*.html")).relative_to(src).as_posix()
    cases = {
        "wrong host": lambda t: (t / first).write_text((t / first).read_text().replace("gds-dtx.github.io", "evil.example", 1)),
        "missing page": lambda t: (t / first).unlink(),
        "inline script": lambda t: (t / first).write_text((t / first).read_text().replace("</body>", "<script>alert(1)</script></body>")),
        "old worker": lambda t: (t / "sw.js").write_text("self.addEventListener('fetch', function () {});"),
    }
    if (Path(src) / "vocab").is_dir():
        v = min((Path(src) / "vocab").glob("*")).name
        cases["changed vocabulary"] = lambda t: (t / "vocab" / v).write_text("changed")
    return [k for k, fn in cases.items() if not broken(fn)]


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    bad = check(a[0], a[1])
    print("PASS D-40 forwarding site" if not bad else "FAIL D-40 forwarding site:\n  " + "\n  ".join(bad))
    if "--negative" in sys.argv:
        missed = negatives(a[0], a[1])
        print("PASS negative tests: every breakage caught" if not missed else f"FAIL negative tests not caught: {missed}")
        bad += missed
    sys.exit(1 if bad else 0)
