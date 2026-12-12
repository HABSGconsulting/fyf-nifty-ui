#!/usr/bin/env python3
"""Render the Economy page (English) from config/economy_indicators.json and the guides' front matter.

Replaces everything between <!-- ECON:START --> and <!-- ECON:END --> in public/economy/index.html
(on first run: the old placeholder tiles). Idempotent. Fails loudly if a registry guide slug has no guide file,
so a typo can never ship a dead link.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "config", "economy_indicators.json")
PAGE = os.path.join(ROOT, "public", "economy", "index.html")
GUIDES = os.path.join(ROOT, "content", "guides")
START, END = "<!-- ECON:START -->", "<!-- ECON:END -->"
e = html.escape


def guide_titles():
    out = {}
    for fn in os.listdir(GUIDES):
        if fn.endswith(".md") and not fn.endswith(".hi.md"):
            t = open(os.path.join(GUIDES, fn), encoding="utf-8").read(4000)
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)
            out[fn[:-3]] = m.group(1) if m else fn[:-3]
    return out


def guide_links(slugs, titles, primary=True):
    if not slugs:
        return ""
    s = []
    first = slugs[0]
    if primary:
        s.append(f'<a class="econ-cta" href="/guides/{first}/">Read the guide: {e(titles[first])} →</a>')
        rest = slugs[1:]
    else:
        rest = slugs
    if rest:
        s.append('<div class="gd-pill-row">' + "".join(f'<a class="gd-pill" href="/guides/{g}/">{e(titles[g])}</a>' for g in rest) + "</div>")
    return '<div class="econ-guides">' + "".join(s) + "</div>"


def tile(key, ind, titles):
    src = ind["source"]
    link = f'<a href="{e(src["url"])}" target="_blank" rel="noopener">{e(src["name"])} ↗</a>' if src.get("url") else e(src["name"])
    fallback = (f'<a href="{e(src["url"])}" target="_blank" rel="noopener">Latest figure: {e(src["name"])} ↗</a>'
                if src.get("url") else "Latest figure: see the official release")
    return (
        f'<article class="econ-tile" id="ind-{key}" data-ind="{key}">'
        f'<span class="kicker">{e(ind["freq"])}</span><h3>{e(ind["title"])}</h3>'
        f'<div class="econ-val" data-val>{fallback}</div>'
        f'<p>{e(ind["what"])}</p>'
        f'<details class="econ-more"><summary>How to read this tile</summary>'
        f'<p><strong>Watch for:</strong> {e(ind["caution"])}</p>'
        f'<p class="econ-meta">Unit: {e(ind["unit"])} · Released: {e(ind["lag"])} · Source: {link}</p></details>'
        f'{guide_links(ind["guides"], titles)}</article>')


def render(reg, titles):
    missing = {g for i in reg["indicators"].values() for g in i["guides"]} | {g for s in reg["sections"] for g in s.get("guides", [])}
    missing -= set(titles)
    if missing:
        raise SystemExit(f"Registry points to guides that do not exist: {sorted(missing)}")
    out = ['<nav class="econ-jump" aria-label="Jump to a section">' +
           "".join(f'<a href="#sec-{s["id"]}">{e(s["title"])}</a>' for s in reg["sections"] if s["id"] != "snapshot") + "</nav>"]
    for s in reg["sections"]:
        out.append(f'<section class="econ-sec" id="sec-{s["id"]}"><h2>{e(s["title"])}</h2><p class="econ-blurb">{e(s["blurb"])}</p>')
        if s.get("strip"):
            items = "".join(
                f'<div class="econ-strip-item" data-strip="{k}" hidden><span>{e(reg["indicators"][k]["title"])}</span><b data-sval></b></div>'
                for k in s["strip"])
            out.append(f'<div class="econ-strip" id="econStrip">{items}</div>')
        if s.get("indicators"):
            out.append('<div class="econ-grid">' + "".join(tile(k, reg["indicators"][k], titles) for k in s["indicators"]) + "</div>")
        if s.get("guides"):
            out.append('<div class="econ-lib"><h4>' + ("Guides for this section" if s.get("indicators") or s.get("strip") else "Reading list") + "</h4>"
                       + guide_links(s["guides"], titles, primary=False) + "</div>")
        out.append("</section>")
    out.append('<p class="econ-note"><strong>Education, not advice.</strong> These figures describe what has been published or quoted. '
               'They are not forecasts and not a recommendation to buy, sell or hold anything. Official sources are linked on each tile. '
               'Tiles without a number are waiting for an automatic feed; their guides and official release links work now.</p>'
               '<p class="econ-asof" id="econAsOf" hidden></p>')
    return "\n".join(out)


def main():
    reg = json.load(open(REG, encoding="utf-8"))
    body = render(reg, guide_titles())
    page = open(PAGE, encoding="utf-8").read()
    block = f"{START}\n{body}\n{END}"
    if START in page:
        page = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, page, flags=re.S)
    else:
        a = page.index('<div class="econ-grid">')
        b = page.index("</p>", page.index("<strong>Automated feeds in progress:</strong>")) + 4
        page = page[:a] + block + page[b:]
    if "/economy/economy.css" not in page:
        page = page.replace("</head>", '  <link rel="stylesheet" href="/economy/economy.css">\n</head>')
    if "/economy/economy.js" not in page:
        page = page.replace("</body>", '  <script src="/economy/economy.js" defer></script>\n</body>')
    open(PAGE, "w", encoding="utf-8").write(page)
    print("economy page rendered:", sum(len(s.get("indicators", [])) for s in reg["sections"]), "tiles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
