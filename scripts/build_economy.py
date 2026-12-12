#!/usr/bin/env python3
"""Render the Economy page in English and Hindi from the registry and the guides' front matter.

  config/economy_indicators.json      structure, sources, guide links, English text
  config/economy_indicators.hi.json   Hindi text (must pass the Hindi vetting checker)
Replaces everything between <!-- ECON:START --> and <!-- ECON:END --> in public/economy/index.html and
public/hi/economy/index.html (first run: the old placeholder tiles). Idempotent. Fails loudly if a guide slug has no
guide file, or if the Hindi file is missing text for any section or indicator, so nothing ships half-translated.

FYF_HI_GUIDES_DIR (optional) points at a folder of *.hi.md to take Hindi guide titles from.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "config", "economy_indicators.json")
REG_HI = os.path.join(ROOT, "config", "economy_indicators.hi.json")
GUIDES = os.path.join(ROOT, "content", "guides")
START, END = "<!-- ECON:START -->", "<!-- ECON:END -->"
e = html.escape

UI_EN = {
    "cta": "Read the guide: {title} →", "how": "How to read this tile", "watch": "Watch for:", "unit": "Unit:",
    "released": "Released:", "source": "Source:", "fallback": "Latest figure: {src} ↗",
    "fallback_nolink": "Latest figure: see the official release", "lib_with": "Guides for this section",
    "lib_only": "Reading list", "jump": "Jump to a section",
    "note": "<strong>Education, not advice.</strong> These figures describe what has been published or quoted. They are not forecasts and not a recommendation to buy, sell or hold anything. Official sources are linked on each tile. Tiles without a number are waiting for an automatic feed; their guides and official release links work now.",
}
LANGS = {
    "en": {"page": os.path.join(ROOT, "public", "economy", "index.html"), "gp": "/guides/"},
    "hi": {"page": os.path.join(ROOT, "public", "hi", "economy", "index.html"), "gp": "/hi/guides/"},
}


def guide_titles(lang="en"):
    out = {}
    d = os.environ.get("FYF_HI_GUIDES_DIR") if lang == "hi" else None
    d = d or GUIDES
    suffix = ".hi.md" if lang == "hi" else ".md"
    for fn in os.listdir(d):
        if fn.endswith(suffix) and (lang == "hi" or not fn.endswith(".hi.md")):
            t = open(os.path.join(d, fn), encoding="utf-8").read(4000)
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M)
            out[fn[: -len(suffix)]] = m.group(1) if m else fn[: -len(suffix)]
    return out


class Text:
    """Looks up display text for one language."""
    def __init__(self, reg, hi, lang):
        self.reg, self.hi, self.lang = reg, hi, lang
        self.ui = UI_EN if lang == "en" else hi["ui"]

    def ind(self, k, f):
        return self.reg["indicators"][k][f] if self.lang == "en" else self.hi["indicators"][k][f]

    def src_name(self, k):
        return self.reg["indicators"][k]["source"]["name"] if self.lang == "en" else self.hi["indicators"][k]["source"]

    def sec(self, s, f):
        return s[f] if self.lang == "en" else self.hi["sections"][s["id"]][f]


def check_complete(reg, hi):
    miss = [f"section {s['id']}" for s in reg["sections"] if s["id"] not in hi["sections"]]
    for k in reg["indicators"]:
        need = ("title", "unit", "freq", "lag", "what", "caution", "source")
        got = hi["indicators"].get(k, {})
        miss += [f"{k}.{f}" for f in need if not got.get(f)]
    for f in UI_EN:
        if f not in hi["ui"]:
            miss.append(f"ui.{f}")
    if miss:
        raise SystemExit(f"Hindi text missing for: {miss}")


def guide_links(slugs, titles, T, gp, primary=True):
    if not slugs:
        return ""
    s, rest = [], slugs
    if primary:
        s.append(f'<a class="econ-cta" href="{gp}{slugs[0]}/">{e(T.ui["cta"].format(title=titles[slugs[0]]))}</a>')
        rest = slugs[1:]
    if rest:
        s.append('<div class="gd-pill-row">' + "".join(f'<a class="gd-pill" href="{gp}{g}/">{e(titles[g])}</a>' for g in rest) + "</div>")
    return '<div class="econ-guides">' + "".join(s) + "</div>"


def tile(key, T, titles, gp):
    ind = T.reg["indicators"][key]
    url, name = ind["source"].get("url"), T.src_name(key)
    link = f'<a href="{e(url)}" target="_blank" rel="noopener">{e(name)} ↗</a>' if url else e(name)
    fallback = (f'<a href="{e(url)}" target="_blank" rel="noopener">{e(T.ui["fallback"].format(src=name))}</a>'
                if url else e(T.ui["fallback_nolink"]))
    return (
        f'<article class="econ-tile" id="ind-{key}" data-ind="{key}" data-unit="{e(T.ind(key, "unit"))}">'
        f'<span class="kicker">{e(T.ind(key, "freq"))}</span><h3>{e(T.ind(key, "title"))}</h3>'
        f'<div class="econ-val" data-val>{fallback}</div>'
        f'<p>{e(T.ind(key, "what"))}</p>'
        f'<details class="econ-more"><summary>{e(T.ui["how"])}</summary>'
        f'<p><strong>{e(T.ui["watch"])}</strong> {e(T.ind(key, "caution"))}</p>'
        f'<p class="econ-meta">{e(T.ui["unit"])} {e(T.ind(key, "unit"))} · {e(T.ui["released"])} {e(T.ind(key, "lag"))} · {e(T.ui["source"])} {link}</p></details>'
        f'{guide_links(ind["guides"], titles, T, gp)}</article>')


def render(reg, titles, hi=None, lang="en"):
    gp = LANGS[lang]["gp"]
    if lang == "hi":
        titles = {**titles, **hi.get("title_overrides", {})}
    missing = {g for i in reg["indicators"].values() for g in i["guides"]} | {g for s in reg["sections"] for g in s.get("guides", [])}
    missing -= set(titles)
    if missing:
        raise SystemExit(f"Registry points to guides that do not exist ({lang}): {sorted(missing)}")
    if lang == "hi":
        check_complete(reg, hi)
    T = Text(reg, hi, lang)
    out = [f'<nav class="econ-jump" aria-label="{e(T.ui["jump"])}">' +
           "".join(f'<a href="#sec-{s["id"]}">{e(T.sec(s, "title"))}</a>' for s in reg["sections"] if s["id"] != "snapshot") + "</nav>"]
    for s in reg["sections"]:
        out.append(f'<section class="econ-sec" id="sec-{s["id"]}"><h2>{e(T.sec(s, "title"))}</h2><p class="econ-blurb">{e(T.sec(s, "blurb"))}</p>')
        if s.get("strip"):
            items = "".join(
                f'<div class="econ-strip-item" data-strip="{k}" hidden><span>{e(T.ind(k, "title"))}</span><b data-sval></b></div>'
                for k in s["strip"])
            out.append(f'<div class="econ-strip" id="econStrip">{items}</div>')
        if s.get("indicators"):
            out.append('<div class="econ-grid">' + "".join(tile(k, T, titles, gp) for k in s["indicators"]) + "</div>")
        if s.get("guides"):
            head = T.ui["lib_with"] if (s.get("indicators") or s.get("strip")) else T.ui["lib_only"]
            out.append(f'<div class="econ-lib"><h4>{e(head)}</h4>' + guide_links(s["guides"], titles, T, gp, primary=False) + "</div>")
        out.append("</section>")
    out.append(f'<p class="econ-note">{T.ui["note"]}</p><p class="econ-asof" id="econAsOf" hidden></p>')
    return "\n".join(out)


def write_page(lang, body):
    path = LANGS[lang]["page"]
    page = open(path, encoding="utf-8").read()
    block = f"{START}\n{body}\n{END}"
    if START in page:
        page = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, page, flags=re.S)
    else:
        a = page.index('<div class="econ-grid">')
        b = page.index("</article>", a)
        if lang == "en":                       # English placeholder ends with a paragraph, not the article
            b = page.index("</p>", page.index("<strong>Automated feeds in progress:</strong>")) + 4
        page = page[:a] + block + "\n    " + page[b:]
    if "/economy/economy.css" not in page:
        page = page.replace("</head>", '  <link rel="stylesheet" href="/economy/economy.css">\n</head>')
    if "/economy/economy.js" not in page:
        page = page.replace("</body>", '  <script src="/economy/economy.js" defer></script>\n</body>')
    open(path, "w", encoding="utf-8").write(page)


def main():
    reg = json.load(open(REG, encoding="utf-8"))
    hi = json.load(open(REG_HI, encoding="utf-8"))
    for lang in ("en", "hi"):
        write_page(lang, render(reg, guide_titles(lang), hi, lang))
    print("economy pages rendered (en, hi):", sum(len(s.get("indicators", [])) for s in reg["sections"]), "tiles each")
    return 0


if __name__ == "__main__":
    sys.exit(main())
