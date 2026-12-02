#!/usr/bin/env python3
"""Checks for the Microsoft 365 app package (Teams, Outlook, Microsoft 365 app, Copilot). Run after the build:
   python3 -I tests/check_teams.py [--negative]
Each check names the defect that created it (docs/defect-register.md). --negative breaks a copy once per check
and proves the check fails when it should."""
import json, subprocess, sys, tempfile, zipfile, copy
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ZIP = ROOT / "dist" / "dam-policy-explorer-teams.zip"
OUT = ROOT / "out"

def schema_errors(man, agent):
    """D-37: Microsoft's own schemas must accept the manifest and the agent (a blank developer URL failed Preview in Teams)."""
    with tempfile.TemporaryDirectory() as d:
        m, a = Path(d) / "manifest.json", Path(d) / "agent.json"
        m.write_text(json.dumps(man)); a.write_text(json.dumps(agent))
        r = subprocess.run(["node", str(ROOT / "tests" / "teams_schema.cjs"), str(m), str(a)], capture_output=True, text=True)
        if r.returncode: return [f"validator did not run: {r.stderr.strip()[:300]}"]
        res = json.loads(r.stdout)
        return [f"manifest {e}" for e in res["manifest"]] + [f"agent {e}" for e in res["agent"]]

def store_rules(man, agent):
    """D-37: Teams store checklist: real https links for website, privacy and terms (terms is its own page), no unused permissions, every page on a listed domain."""
    bad, dev = [], man.get("developer", {})
    for k in ("websiteUrl", "privacyUrl", "termsOfUseUrl"):
        if not str(dev.get(k, "")).startswith("https://"): bad.append(f"developer.{k} is not an https address")
    if "#" in str(dev.get("termsOfUseUrl", "")): bad.append("termsOfUseUrl points into another page, not to terms of use")
    if man.get("permissions"): bad.append(f"permissions declared but not used: {man['permissions']}")
    doms = set(man.get("validDomains", []))
    for t in man.get("staticTabs", []):
        for k in ("contentUrl", "websiteUrl"):
            u = t.get(k)
            if u and u.split("/")[2] not in doms: bad.append(f"{t['entityId']}.{k} host not in validDomains")
    host = dev.get("websiteUrl", "").rsplit("/", 1)[0] + "/"
    for u in [dev.get(k, "") for k in ("websiteUrl", "privacyUrl", "termsOfUseUrl")] + [t.get("contentUrl", "") for t in man.get("staticTabs", [])]:
        if u.startswith(host):
            f = u[len(host):].split("?")[0].split("#")[0]
            if f and not (OUT / f).exists(): bad.append(f"{u} is not a page in the build")
    return bad

def load():
    with zipfile.ZipFile(ZIP) as z:
        return json.loads(z.read("manifest.json")), json.loads(z.read("declarativeAgent.json")), set(z.namelist())

def main():
    if not ZIP.exists(): print(f"FAIL no package at {ZIP}: build with --home-url first"); sys.exit(1)
    man, agent, names = load(); fails = []
    for name, r in (("schema_errors", schema_errors(man, agent)), ("store_rules", store_rules(man, agent)),
                    ("package_files", [f"missing {f}" for f in ("manifest.json", "declarativeAgent.json", "color.png", "outline.png") if f not in names])):
        print(f"{'PASS' if not r else 'FAIL'} {name}" + ("" if not r else "\n   " + "\n   ".join(r[:10]))); fails += r
    if "--negative" in sys.argv:
        neg = []
        for label, fn, mutate in (
            ("blank websiteUrl", schema_errors, lambda m, a: m["developer"].__setitem__("websiteUrl", "")),
            ("agent without a name", schema_errors, lambda m, a: a.pop("name")),
            ("terms inside about page", store_rules, lambda m, a: m["developer"].__setitem__("termsOfUseUrl", m["developer"]["websiteUrl"] + "#transparency")),
            ("unused permission", store_rules, lambda m, a: m.__setitem__("permissions", ["identity"])),
            ("tab off the domain list", store_rules, lambda m, a: m.__setitem__("validDomains", ["example.invalid"])),
            ("link to a page not built", store_rules, lambda m, a: m["developer"].__setitem__("termsOfUseUrl", m["developer"]["websiteUrl"].rsplit("/", 1)[0] + "/no-such-page.html"))):
            m, a = copy.deepcopy(man), copy.deepcopy(agent); mutate(m, a)
            if not fn(m, a): neg.append(f"NEGATIVE {fn.__name__} did not fail on: {label}")
        print(f"{'PASS' if not neg else 'FAIL'} negative tests: 6 breakages, each caught" + ("" if not neg else "\n   " + "\n   ".join(neg))); fails += neg
    print("ALL PASS" if not fails else f"{len(fails)} FAILURES"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
