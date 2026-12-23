"""Approved wording and banned phrases on everything this repo publishes. Runs on its own: python3 -m pytest -q tests/test_compliance.py

tests/compliance/ holds copies made by fyf-main scripts/sync-compliance.mjs. Change the wording there, not here.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(HERE, "compliance"))
from compliance_guard import find_banned, find_nukta, find_own_copies  # noqa: E402

C = json.load(open(os.path.join(HERE, "compliance", "compliance.json"), encoding="utf-8"))
# Names of government offices and reference files that quote the banned list.
OFFICES = re.compile(r"Office of (?:the )?Economic Adviser", re.I)
SKIP = ("fyf-ui/",)


def published():
    for base, _, names in os.walk(PUB):
        for name in names:
            path = os.path.join(base, name)
            rel = os.path.relpath(path, PUB).replace(os.sep, "/")
            if rel.startswith(SKIP) or not name.endswith((".html", ".js", ".json")):
                continue
            text = open(path, encoding="utf-8").read()
            if name.endswith(".html"):  # what a reader sees, plus inline scripts; not ids, classes or links
                text = html.unescape(re.sub(r"<[^>]+>", " ", text))
            yield rel, OFFICES.sub(" ", text)


def test_no_banned_phrase_own_warning_or_nukta():
    bad = []
    for rel, text in published():
        bad += [f"{rel}: {h}" for h in find_banned(C, text) if "index-rebalancing" not in h]
        bad += [f"{rel}: own copy of {h}" for h in find_own_copies(C, text)]
        bad += [f"{rel}: nukta in {w}" for w in find_nukta(text)[:3]]
    assert not bad, "\n".join(bad[:30])


def test_no_public_debt_yield_page():
    """AMFI code 4(g): a distributor may not publish indicative yields. This repository is public, so the figures and the job that reads them live elsewhere."""
    assert not os.path.exists(os.path.join(PUB, "debt"))
    for rel, text in published():
        assert "debtData" not in text, rel
    for rel in ("index.html", "economy/index.html", "hi/economy/index.html", "sitemap.xml"):
        assert "/debt/" not in open(os.path.join(PUB, rel), encoding="utf-8").read(), rel
    for rel in ("data/debt", "internal/debt", "worker/debt-email", "scripts/debt_yields_ingest.py", "scripts/build_debt.py", ".github/workflows/debt-yields.yml"):
        assert not os.path.exists(os.path.join(ROOT, rel)), rel


def test_the_three_pdf_downloads_still_redirect():
    rules = open(os.path.join(PUB, "_redirects"), encoding="utf-8").read()
    for name in ("fyf-market-booklet", "fyf-weekly-review", "fyf-economy-report"):
        assert f"/pdf/{name}.pdf https://github.com/HABSGconsulting/fyf-nifty-ui/releases/download/booklet-latest/{name}.pdf 302" in rules


def test_reports_carry_the_identity_and_warning_at_12pt():
    kit = open(os.path.join(ROOT, "scripts", "report", "kit.py"), encoding="utf-8").read()
    booklet = open(os.path.join(ROOT, "scripts", "build_booklet.js"), encoding="utf-8").read()
    assert re.search(r"\.ft \.id \{[^}]*font-size: 12pt", kit) and re.search(r"\.pg-f \.id \{[^}]*font-size: 12pt", booklet)
    for src in (kit.replace("&#8209;", "-"), booklet):
        assert C["identity_en"] in src and C["standard_warning_en"] in src


def test_pages_show_the_full_past_performance_line():
    assert C["past_performance_en"] in open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
