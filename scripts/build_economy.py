#!/usr/bin/env python3
"""Render the Economy page (English and Hindi) in the terminal's pattern: data cards that open a slide-in insight drawer.

  config/economy_indicators.json      structure, sources, guide links, English text
  config/economy_indicators.hi.json   Hindi text (must pass the Hindi vetting checker)
The cards carry numbers and a "Read insight" cue only. Guides are reached from inside the drawer, never from the face.
Everything the drawer needs is embedded as JSON (#econContent); economy.js fills it with the latest numbers from
/economy/data.json. Replaces everything between <!-- ECON:START --> and <!-- ECON:END --> in
public/economy/index.html and public/hi/economy/index.html. Fails loudly on a missing guide or missing Hindi text.

FYF_HI_GUIDES_DIR (optional) points at a folder of *.hi.md to take Hindi guide titles from.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "config", "economy_indicators.json")
REG_HI = os.path.join(ROOT, "config", "economy_indicators.hi.json")
LINKS = os.path.join(ROOT, "config", "economy_links.json")
GUIDES = os.path.join(ROOT, "content", "guides")
START, END = "<!-- ECON:START -->", "<!-- ECON:END -->"
e = html.escape

UI_EN = {
    "h_ctx": "In context",
    "ctx_range": "Over the last {n} readings the figure ranged from {lo} to {hi}. The latest, {v}, sits {pos} of that range.",
    "ctx_hi": "in the upper part",
    "ctx_mid": "in the middle",
    "ctx_lo": "in the lower part",
    "ctx_up": "Compared with the first of those readings ({first}) it is {d} higher.",
    "ctx_dn": "Compared with the first of those readings ({first}) it is {d} lower.",
    "ctx_flat": "Compared with the first of those readings ({first}) it is about the same.",
    "ctx_note": "A short window shows recent movement only. It is not a long-run average and not a forecast.",
    "cue": "Read insight →", "h_what": "What you are looking at", "h_mislead": "Why the headline can mislead", "h_mech": "How the mechanism works",
    "guide_cta": "Read the full guide: {title} →", "related": "Related guides", "kicker_ind": "Indicator", "kicker_sec": "Section",
    "m_latest": "Latest", "m_asof": "As of", "m_1m": "1-month change", "m_1y": "1-year change", "m_since": "In effect since", "m_lastmove": "Last move",
    "pending": "Live figure being connected",
    "pending_drawer": "A live figure for this indicator is being connected. The explanation below applies whatever the latest reading is.",
    "now": "The latest reading is {v} ({unit}), as of {date}. Over the past month it changed {c1m}, and over the past year {c1y}.",
    "now_nohist": "The latest reading is {v} ({unit}), as of {date}.",
    "now_repo": "The policy repo rate is {v}%, in effect since {date}. The last move was {mv} percentage points.",
    "boundary": "<strong>Where personal context matters:</strong> An economic figure can explain the backdrop, but it cannot know your household cash flow, goal horizon, liquidity needs or tax position. Treat these numbers as background, not as a trigger for action.",
    "close": "Close", "source_line": "Source: {src}", "method_btn": "How to read this page",
    "method_title": "How to read this page", "method_kicker": "Method and sources",
    "method_p1": "Each card shows the latest reading of one official or data-provider series, with its as-of date. Opening \"Read insight\" puts that same reading into a plain-language explanation.",
    "method_p2": "Cards without a number are waiting for an automatic feed; their explanations and guides work now. Figures can be revised, and every card shows its own as-of date.",
    "method_guides": "Guides on reading data", "method_sources": "Sources",
    "sec_cue": "Read insight →", "sec_what": "What this section covers",
    "asof_prefix": "As of", "c1m": "1M", "c1y": "1Y", "stale": "Older than expected; a newer release is awaited",
    "verify": "Awaiting verification against the RBI press release",
    "weekly_note": "* A weekly figure, as of {date}, from data the RBI publishes for everyone. Daily bond yields belong to the organisations that publish them and need their permission to republish, so we show only figures we are free to share.", "nochg": "No change at the last meeting", "pp": " pp",
    "built": "Data file built {date}. Each card shows its own as-of date.",
    "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "cue_aria": "Open insight: {title}",
    "jump": "Jump to a section",
    "note": "<strong>Education, not advice.</strong> These figures describe what has been published or quoted. They are not forecasts and not a recommendation to buy, sell or hold anything. Cards without a number are waiting for an automatic feed; their explanations and guides work now.",
}
POLICY_BLURB = ("Each box summarises one meeting of the RBI's Monetary Policy Committee: the decision on the repo rate and the stance, what the RBI said about inflation, "
                "growth, the rupee, liquidity and rates, and what to follow until the next meeting. The text describes what the RBI published, in plain words. It does not "
                "predict the next decision, and a rate decision reads best alongside the inflation and growth assessment that came with it.")
POLICY_GUIDES = ["how-to-read-rbi-policy-statement", "what-the-rbi-does", "rbi-inflation-target"]
LANGS = {
    "en": {"page": os.path.join(ROOT, "public", "economy", "index.html"), "gp": "https://guides.fundyourfreedom.in/"},
    "hi": {"page": os.path.join(ROOT, "public", "hi", "economy", "index.html"), "gp": "https://guides.fundyourfreedom.in/hi/"},
}
HI_NEEDED_UI = [k for k in UI_EN if k != "jump"] + ["jump"]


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
    def __init__(self, reg, hi, lang):
        self.reg, self.hi, self.lang = reg, hi, lang
        self.ui = UI_EN if lang == "en" else hi["ui"]

    def ind(self, k, f):
        return self.reg["indicators"][k][f] if self.lang == "en" else self.hi["indicators"][k][f]

    def src_name(self, k):
        return self.reg["indicators"][k]["source"]["name"] if self.lang == "en" else self.hi["indicators"][k]["source"]

    def sec(self, s, f):
        return s[f] if self.lang == "en" else self.hi["sections"][s["id"]][f]

    def breakdown(self):
        return self.reg["breakdown"] if self.lang == "en" else self.hi["breakdown"]


def check_complete(reg, hi):
    miss = [f"section {s['id']}" for s in reg["sections"] if s["id"] not in hi["sections"]]
    for k in reg["indicators"]:
        got = hi["indicators"].get(k, {})
        miss += [f"{k}.{f}" for f in ("title", "unit", "freq", "lag", "what", "caution", "mechanism", "prompt", "source") if not got.get(f)]
    miss += [f"ui.{f}" for f in UI_EN if f not in hi["ui"]]
    if "breakdown" not in hi:
        miss.append("breakdown")
    if miss:
        raise SystemExit(f"Hindi text missing for: {miss}")


def card(key, T):
    title = T.ind(key, "title")
    return (
        f'<article class="econ-card" id="ind-{key}" data-ind="{key}" tabindex="0" role="button" aria-label="{e(T.ui["cue_aria"].format(title=title))}">'
        f'<div class="econ-card-top"><span class="econ-kick">{e(T.ind(key, "freq"))}</span><span class="econ-cue">{e(T.ui["cue"])}</span></div>'
        f'<h3>{e(title)}</h3>'
        f'<div class="econ-val" data-val><span class="econ-pending">{e(T.ui["pending"])}</span></div>'
        f'<div class="econ-spark" data-spark></div>'
        f'<p class="econ-what">{e(T.ind(key, "what"))}</p>'
        f'<span class="econ-src">{e(T.ui["source_line"].format(src=T.src_name(key)))}</span></article>')


def content_json(reg, titles, T, gp, lang="en"):
    def glinks(slugs):
        return [{"href": f"{gp}{g}/", "title": titles[g]} for g in slugs]
    inds = {}
    for k, i in reg["indicators"].items():
        sec = next(s for s in reg["sections"] if k in s.get("indicators", []))
        inds[k] = {"title": T.ind(k, "title"), "unit": T.ind(k, "unit"), "freq": T.ind(k, "freq"), "lag": T.ind(k, "lag"),
                   "what": T.ind(k, "what"), "caution": T.ind(k, "caution"), "mechanism": T.ind(k, "mechanism"), "prompt": T.ind(k, "prompt"),
                   "source": T.src_name(k), "sourceUrl": i["source"].get("url"), "section": T.sec(sec, "title"),
                   "guides": glinks(i["guides"]), "weekly_note": bool(i.get("weekly_note"))}
    secs = {s["id"]: {"title": T.sec(s, "title"), "blurb": T.sec(s, "blurb"), "guides": glinks(s.get("guides", []))} for s in reg["sections"]}
    if lang == "en":   # the RBI policy box is English-only; its pop-up uses the same section drawer as the others
        secs["policy"] = {"title": "RBI monetary policy: what it said, what to watch",
                          "blurb": POLICY_BLURB, "guides": glinks([g for g in POLICY_GUIDES if g in titles])}
    library = next(s for s in reg["sections"] if s["id"] == "library")
    srcs, seen = [], set()
    for k, i in reg["indicators"].items():
        n = T.src_name(k)
        if n not in seen:
            seen.add(n); srcs.append({"name": n, "url": i["source"].get("url")})
    return {"ui": {k: v for k, v in T.ui.items() if k not in ("note",)}, "inds": inds, "secs": secs, "breakdown": T.breakdown(),
            "method": {"guides": glinks(library["guides"]), "sources": srcs}}


def links_text(lang, titles, gp):
    """Text for the 'How the pieces connect' section, with guide links resolved. Fails loudly on a guide that does not exist."""
    allcfg = json.load(open(LINKS, encoding="utf-8"))
    cfg, en = allcfg[lang], allcfg["en"]                       # guide lists live in the English block and are shared
    for k, p in cfg["panels"].items():
        p["guides"] = en["panels"][k].get("guides", [])
    cfg["matrix"]["guides"] = en["matrix"].get("guides", [])
    wanted = {g for p in cfg["panels"].values() for g in p.get("guides", [])} | set(cfg["matrix"].get("guides", []))
    missing = wanted - set(titles)
    if missing:
        raise SystemExit(f"Connections section points to guides that do not exist ({lang}): {sorted(missing)}")
    for p in list(cfg["panels"].values()) + [cfg["matrix"]]:
        p["guides"] = [{"href": f"{gp}{g}/", "title": titles[g]} for g in p.get("guides", [])]
    return cfg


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
    L = links_text(lang, titles, gp)
    shown = [s for s in reg["sections"] if s["id"] not in ("library",)]
    out = ['<div class="econ-bar"><nav class="econ-jump" aria-label="{}">'.format(e(T.ui["jump"])) +
           "".join(f'<a href="#sec-{s["id"]}">{e(T.sec(s, "title"))}</a>' for s in shown if s["id"] != "snapshot") +
           ('<a href="#sec-policy">RBI policy</a>' if lang == "en" else "") +
           f'<a href="#sec-links" id="econLinksJump" hidden>{e(L["title"])}</a></nav>'
           f'<button type="button" class="econ-method-btn" id="econMethodBtn">{e(T.ui["method_btn"])}</button></div>']
    for s in shown:
        cue = (f'<button type="button" class="econ-sec-cue" data-sec="{s["id"]}">{e(T.ui["sec_cue"])}</button>'
               if s.get("guides") else "")
        out.append(f'<section class="econ-sec" id="sec-{s["id"]}"><div class="econ-sec-head"><h2>{e(T.sec(s, "title"))}</h2>{cue}</div>'
                   f'<p class="econ-blurb">{e(T.sec(s, "blurb"))}</p>')
        if s.get("strip"):
            items = "".join(
                f'<button type="button" class="econ-strip-item" data-strip="{k}" hidden><span>{e(T.ind(k, "title"))}</span><b data-sval></b></button>'
                for k in s["strip"])
            out.append(f'<div class="econ-strip" id="econStrip">{items}</div>')
        if s.get("indicators"):
            out.append('<div class="econ-grid">' + "".join(card(k, T) for k in s["indicators"]) + "</div>")
        out.append("</section>")
    if lang == "en":
        import mpc_policy
        docs = mpc_policy.load_all()
        bad = [(d["id"], p) for i, d in enumerate(docs) for p in mpc_policy.check(d, docs[i - 1] if i else None)]
        if bad:
            raise SystemExit(f"RBI policy files failed their checks: {bad[:3]}")
        if docs:
            out.append('<section class="econ-sec econ-mpc" id="sec-policy"><div class="econ-sec-head"><h2>RBI monetary policy: what it said, what to watch</h2>'
                       f'<button type="button" class="econ-sec-cue" data-sec="policy">{e(T.ui["sec_cue"])}</button></div>'
                       '<p class="econ-blurb">A plain reading of each policy: the decision, what the RBI said on inflation, growth, the rupee, liquidity and rates, and what to follow until the next meeting. '
                       'It describes what the RBI published. The three most recent policies are shown, newest first.</p>' + mpc_policy.render_html(docs) +
                       f'<p class="econ-note">{mpc_policy.DISCLAIMER}</p></section>')
    out.append(f'<section class="econ-sec econ-links" id="sec-links" hidden><div class="econ-sec-head"><h2>{e(L["title"])}</h2></div>'
               f'<p class="econ-blurb">{e(L["blurb"])}</p><div id="econLinksBody"></div></section>')
    out.append(f'<p class="econ-note">{T.ui["note"]}</p><p class="econ-asof" id="econAsOf" hidden></p>')
    out.append('<div class="econ-backdrop" id="econBackdrop" hidden></div>'
               '<aside class="econ-drawer" id="econDrawer" aria-hidden="true" aria-labelledby="econDrawerTitle">'
               '<div class="econ-drawer-head"><div><span class="econ-kick" id="econDrawerKicker"></span><h3 id="econDrawerTitle"></h3></div>'
               f'<button type="button" class="econ-drawer-close" id="econDrawerClose" aria-label="{e(T.ui["close"])}">✕</button></div>'
               '<div class="econ-drawer-body" id="econDrawerBody"></div></aside>')
    payload = json.dumps(content_json(reg, titles, T, gp, lang), ensure_ascii=False).replace("</", "<\\/")
    out.append(f'<script type="application/json" id="econContent">{payload}</script>')
    out.append('<script type="application/json" id="econLinksText">' + json.dumps(L, ensure_ascii=False).replace("</", "<\\/") + "</script>")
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
        page = page[:a] + block + "\n    " + page[b:]
    # build_guides.py rewrites the page shell; keep the header PDF button and the sign-in helper in place.
    if "econ-hdr-btn" not in page:
        ttl = "भारतीय अर्थव्यवस्था रिपोर्ट डाउनलोड करें (PDF)" if lang == "hi" else "Download the Indian Economy Report (PDF)"
        btn = f'    <button type="button" class="econ-hdr-btn" data-pdf="economy" title="{ttl}">⎙ PDF</button>\n'
        page = page.replace('    <p class="fyfh-fallback">', btn + '    <p class="fyfh-fallback">', 1)
        page = page.replace('<div id="fyf-header" ', '<div id="fyf-header" data-pdf-from=".econ-hdr-btn" ', 1)
    if "/economy/economy.css" not in page:
        page = page.replace("</head>", '  <link rel="stylesheet" href="/economy/economy.css">\n</head>')
    if "/economy/economy.js" not in page:
        page = page.replace("</body>", '  <script src="/economy/economy.js" defer></script>\n</body>')
    if "/fyf-ui/fyf-auth.js" not in page:
        page = page.replace('  <script src="/economy/economy.js"', '  <script src="/fyf-ui/fyf-auth.js" defer></script>\n  <script src="/economy/economy.js"', 1)
    open(path, "w", encoding="utf-8").write(page)


def main():
    reg = json.load(open(REG, encoding="utf-8"))
    hi = json.load(open(REG_HI, encoding="utf-8"))
    for lang in ("en", "hi"):
        write_page(lang, render(reg, guide_titles(lang), hi, lang))
    print("economy pages rendered (en, hi):", len(reg["indicators"]), "cards each")
    return 0


if __name__ == "__main__":
    sys.exit(main())
