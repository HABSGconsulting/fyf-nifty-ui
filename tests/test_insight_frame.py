"""The Read insight pattern: one cue per data box, guide links only inside the pop-up, every guide link resolves."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")


def read(*p):
    return open(os.path.join(PUB, *p), encoding="utf-8").read()


def test_terminal_has_one_cue_style():
    h = read("index.html")
    assert "tm-card-cue" not in h and "tm-link-cue" not in h
    assert h.count('class="tm-ri"') == 20


def test_terminal_cue_topics_have_popup_text():
    h = read("index.html")
    topics = set(re.findall(r'class="tm-ri" data-drawer-btn="([a-z0-9_]+)"', h))
    app = read("app.js") + read("terminal-guides-patch.js") + read("deep-insights.js")
    for t in topics:
        assert re.search(r'(?<![\w])' + t + r'\s*[:=]', app), f"no pop-up text for cue topic {t}"
    assert {"deep", "deep2", "deep3"} <= topics


def test_every_terminal_guide_link_resolves():
    for f in ("app.js", "terminal-guides-patch.js", "futures-panel.js", "deep-insights.js"):
        txt = read(f)
        assert "/guides/" not in txt, f"{f}: found unmigrated /guides/ path"
        for slug in set(re.findall(r'https://guides\.fundyourfreedom\.in/([a-z0-9\-]+)/', txt)):
            assert os.path.isfile(os.path.join(ROOT, "content", "guides", slug + ".md")), f"{f}: broken guide link {slug}"
    fut_json = read("futures", "latest.json")
    assert "/guides/" not in fut_json
    for slug in set(re.findall(r'https://guides\.fundyourfreedom\.in/([a-z0-9\-]+)/', fut_json)):
        assert os.path.isfile(os.path.join(ROOT, "content", "guides", slug + ".md")), f"futures/latest.json: broken guide link {slug}"


def test_guides_301_redirects_and_no_shadow_static_dirs():
    redirects = read("_redirects")
    assert "/guides/* https://guides.fundyourfreedom.in/:splat 301" in redirects
    assert "/hi/guides/* https://guides.fundyourfreedom.in/hi/:splat 301" in redirects
    assert not os.path.exists(os.path.join(PUB, "guides"))
    assert not os.path.exists(os.path.join(PUB, "hi", "guides"))


def test_terminal_plain_page_has_no_guide_links_except_nav():
    h = read("index.html")
    body = h.split("<main", 1)[1].split("</main>", 1)[0]
    assert "/guides/" not in body and "guides.fundyourfreedom.in" not in body


def test_economy_face_has_no_guide_lists():
    js, css = read("economy", "economy.js"), read("economy", "economy.css")
    for gone in ("econ-lguides", "econ-ldet", "econ-insight-btn"):
        assert gone not in js and gone not in css
    for lang in ("economy", os.path.join("hi", "economy")):
        page = read(lang, "index.html")
        face = re.sub(r'<script type="application/json".*?</script>', "", page, flags=re.S)
        face = face.split('<main', 1)[-1]
        assert "Read the guide" not in face


def test_economy_policy_box_has_a_cue():
    page = read("economy", "index.html")
    assert 'data-sec="policy"' in page
    assert '"policy": {"title"' in page


def test_sitemap_and_robots_txt():
    import xml.etree.ElementTree as ET
    robots = read("robots.txt")
    assert "Sitemap: https://markets.fundyourfreedom.in/sitemap.xml" in robots
    root = ET.fromstring(read("sitemap.xml"))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in root.findall("s:url/s:loc", ns)]
    assert locs == [
        "https://markets.fundyourfreedom.in/",
        "https://markets.fundyourfreedom.in/economy/",
        "https://markets.fundyourfreedom.in/hi/economy/",
        "https://markets.fundyourfreedom.in/debt/",
        "https://markets.fundyourfreedom.in/methodology/",
        "https://markets.fundyourfreedom.in/hi/methodology/",
        "https://markets.fundyourfreedom.in/glossary/",
        "https://markets.fundyourfreedom.in/hi/glossary/",
    ]
    for u in locs:
        assert "/guides/" not in u
        rel = u.removeprefix("https://markets.fundyourfreedom.in/").strip("/")
        target = os.path.join(PUB, rel, "index.html") if rel else os.path.join(PUB, "index.html")
        assert os.path.isfile(target), f"Missing 200-OK HTML file for sitemap URL {u}"
