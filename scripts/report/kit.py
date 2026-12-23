"""Report kit: one type scale, one palette, reusable page parts and native SVG charts.

Everything a report page needs is built here from plain numbers, so every report (market, economy,
future ones for other sites) looks the same and no page is a copy of a web page.
Units: chart coordinates are CSS px for a 680-wide full-width chart (1 unit = 0.26 mm).
"""
import base64
import html
import math
import os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))

INK, BODY, MUTED, LINE = "#122B25", "#3D524C", "#5B6E68", "#DDD5C6"
PAPER, SOFT = "#FAF7F2", "#F1ECE2"
TEAL, TEAL_D, TEAL_S = "#0F766E", "#0B4F4A", "#DCEEEA"
AMBER, AMBER_S = "#C26A05", "#FBEBD0"
LOSS = "#B4452A"

e = html.escape


def font_css():
    def b64(n):
        return base64.b64encode(open(os.path.join(HERE, "fonts", n), "rb").read()).decode()
    return (
        "@font-face{font-family:'Fraunces';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:100 900;}" % b64("fraunces-latin-wght-normal.woff2")
        + "".join("@font-face{font-family:'Noto Sans';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:%d;}" % (b64("noto-sans-latin-%d-normal.woff2" % w), w) for w in (400, 600, 700))
    )


CSS = """
@page { size: 210mm 297mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: %(PAPER)s; }
body { font-family: 'Noto Sans', sans-serif; color: %(BODY)s; font-size: 9.4pt; line-height: 1.55; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.pg { width: 210mm; height: 297mm; position: relative; overflow: hidden; background: %(PAPER)s; page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.pg:last-child { page-break-after: auto; break-after: auto; }
.hd { flex: 0 0 13mm; background: %(INK)s; color: #fff; display: flex; align-items: center; justify-content: space-between; padding: 0 14mm; }
.hd b { font-family: 'Fraunces', serif; font-size: 11.5pt; font-weight: 600; letter-spacing: .01em; } .hd small { display: block; font-size: 6.8pt; color: #9EE6DA; letter-spacing: .04em; }
.hd .r { text-align: right; font-size: 7.4pt; color: #D7E6E1; line-height: 1.4; }
.ft { flex: 0 0 18mm; background: %(INK)s; color: #D7E6E1; display: flex; flex-direction: column; justify-content: center; padding: 0 9mm; font-size: 6.9pt; gap: 1mm; line-height: 1.25; }
.ft .sm { display: flex; justify-content: space-between; gap: 6mm; }
/* identity line and warning: 12pt */
.ft .id { font-size: 12pt; line-height: 1.18; color: #fff; display: block; letter-spacing: -.012em; }
.ft strong { color: #fff; } .ft .n { color: #9EE6DA; font-weight: 700; white-space: nowrap; font-size: 7.4pt; }
.bd { flex: 1; padding: 9mm 14mm 5mm; overflow: hidden; position: relative; }
.kick { font-size: 7.2pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: %(AMBER)s; margin: 0 0 1.6mm; }
h1 { font-family: 'Fraunces', serif; font-weight: 600; font-size: 21pt; line-height: 1.15; color: %(INK)s; margin: 0 0 2mm; letter-spacing: -.005em; }
.lead { font-size: 10.2pt; line-height: 1.55; color: %(BODY)s; margin: 0 0 5mm; max-width: 165mm; }
h2 { font-family: 'Noto Sans', sans-serif; font-size: 9.6pt; font-weight: 700; color: %(INK)s; margin: 5.5mm 0 1.6mm; letter-spacing: .01em; }
h2 small { font-weight: 400; color: %(MUTED)s; font-size: 7.8pt; margin-left: 6px; }
p { margin: 0 0 2.4mm; } .note { font-size: 7.8pt; line-height: 1.5; color: %(MUTED)s; margin: 1.6mm 0 0; }
.kpis { display: grid; gap: 3mm; margin: 0 0 4mm; } .k3 { grid-template-columns: repeat(3,1fr); } .k4 { grid-template-columns: repeat(4,1fr); } .k2 { grid-template-columns: repeat(2,1fr); }
.kpi { background: %(SOFT)s; border-radius: 2.2mm; padding: 3mm 3.4mm; border-left: 1.1mm solid %(TEAL)s; }
.kpi .l { font-size: 6.8pt; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: %(MUTED)s; }
.kpi .v { font-family: 'Fraunces', serif; font-size: 17pt; font-weight: 600; color: %(INK)s; line-height: 1.15; margin: .6mm 0; }
.kpi .s { font-size: 7.6pt; color: %(MUTED)s; line-height: 1.4; } .kpi.amber { border-left-color: %(AMBER)s; } .kpi.loss { border-left-color: %(LOSS)s; }
table { width: 100%%; border-collapse: collapse; font-size: 8.2pt; line-height: 1.35; margin: 0 0 1.5mm; }
th { text-align: left; font-size: 6.9pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: %(MUTED)s; padding: 1.6mm 2mm; border-bottom: .3mm solid %(INK)s; background: transparent; }
td { padding: 1.55mm 2mm; border-bottom: .2mm solid %(LINE)s; vertical-align: top; }
td.r, th.r { text-align: right; font-variant-numeric: tabular-nums; } tr.hl td { background: %(TEAL_S)s; font-weight: 600; color: %(INK)s; }
.pos { color: %(TEAL_D)s; } .neg { color: %(LOSS)s; }
.fig { margin: 0 0 1.5mm; } .fig svg { display: block; width: 100%%; height: auto; }
.cap { font-size: 7.8pt; color: %(MUTED)s; margin: 0 0 3mm; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; } .cols > div { min-width: 0; }
.box { background: %(SOFT)s; border-radius: 2.2mm; padding: 3.2mm 4mm; margin: 0 0 3mm; } .box p:last-child { margin: 0; }
.box.am { background: %(AMBER_S)s; }
ul.pts { margin: 0 0 2mm; padding: 0; list-style: none; } ul.pts li { padding: 0 0 1.8mm 5mm; position: relative; } ul.pts li:before { content: ''; position: absolute; left: 0; top: 2.1mm; width: 2mm; height: 2mm; border-radius: 50%%; background: %(TEAL)s; }
.ins { border-left: 1.1mm solid %(TEAL)s; background: %(SOFT)s; padding: 2.4mm 3.4mm; margin: 3.2mm 0 0; border-radius: 0 1.6mm 1.6mm 0; font-size: 8.3pt; line-height: 1.42; color: %(BODY)s; }
.ins b { color: %(TEAL_D)s; } .ins p { margin: 0 0 1.2mm; } .ins p:last-child { margin: 0; }
.ins .t { font: 700 6.9pt "Noto Sans"; letter-spacing: .12em; text-transform: uppercase; color: %(AMBER)s; margin-bottom: .8mm; }
.more { position: absolute; left: 14mm; right: 14mm; bottom: 4mm; border-top: .25mm solid %(LINE)s; padding-top: 2mm; font-size: 7.6pt; color: %(MUTED)s; display: flex; justify-content: space-between; gap: 6mm; }
.more a { color: %(TEAL_D)s; font-weight: 600; text-decoration: none; }
.cover { background: linear-gradient(160deg, #0B2B26 0%%, #0F5F58 100%%); color: #fff; }
.cover .hd, .cover .ft { background: rgba(0,0,0,.25); }
.cv { flex: 1; padding: 24mm 18mm 0; display: flex; flex-direction: column; }
.cv .kick { color: #9EE6DA; } .cv h1 { color: #fff; font-size: 36pt; line-height: 1.08; margin: 0 0 5mm; } .cv .lead { color: #D7E6E1; }
.cv .meta { font-size: 9.6pt; color: #D7E6E1; margin: 4mm 0 8mm; } .cv .meta b { color: #fff; }
.cv .qr { display: flex; gap: 6mm; align-items: center; background: rgba(255,255,255,.08); border-radius: 3mm; padding: 4.5mm 5mm; margin: 0 0 8mm; }
.cv .qr .q { background: #FAF7F2; padding: 2mm; border-radius: 2mm; width: 31mm; height: 31mm; flex: none; } .cv .qr svg { width: 100%%; height: 100%%; display: block; }
.cv .qr a { color: #fff; font-weight: 700; font-size: 11.5pt; text-decoration: none; border-bottom: .3mm solid #9EE6DA; } .cv .qr p { color: #D7E6E1; font-size: 8.6pt; margin: 1.6mm 0 0; }
.toc { columns: 2; column-gap: 10mm; font-size: 8.6pt; } .toc div { display: flex; gap: 3mm; padding: 1.4mm 0; border-bottom: .2mm solid rgba(255,255,255,.2); break-inside: avoid; color: #EAF3F0; } .toc span:last-child { margin-left: auto; color: #9EE6DA; font-weight: 700; }
.toch { font-size: 7.2pt; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: #9EE6DA; margin: 0 0 2mm; }
.guide { display: flex; gap: 5mm; align-items: center; padding: 4mm 0; border-bottom: .2mm solid %(LINE)s; } .guide .gq { width: 24mm; height: 24mm; flex: none; background: #fff; padding: 1.6mm; border-radius: 1.6mm; } .guide .gq svg { width: 100%%; height: 100%%; display: block; }
.guide h3 { font-family: 'Fraunces', serif; font-size: 12pt; margin: 0 0 1mm; color: %(INK)s; font-weight: 600; } .guide .tag { font-size: 6.9pt; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: %(AMBER)s; } .guide a { font-size: 8pt; color: %(TEAL_D)s; word-break: break-all; }
.legal { font-size: 8.6pt; line-height: 1.6; max-width: 170mm; } .legal p { margin: 0 0 3.2mm; }
""" % dict(INK=INK, BODY=BODY, MUTED=MUTED, LINE=LINE, PAPER=PAPER, SOFT=SOFT, TEAL=TEAL, TEAL_D=TEAL_D, TEAL_S=TEAL_S, AMBER=AMBER, AMBER_S=AMBER_S, LOSS=LOSS)


# ---------------------------------------------------------------- number formats
def num(x, d=2, sign=False):
    if x is None:
        return "–"
    s = f"{abs(x):,.{d}f}"
    return ("+" if sign and x > 0 else "−" if x < 0 else "") + s


def pct(x, d=2, sign=True):
    return "–" if x is None else num(x, d, sign) + "%"


def nth(p):
    """Whole number with its English ordinal suffix: 1st, 2nd, 3rd, 4th, 11th, 12th, 13th, 21st, 32nd."""
    p = int(round(p))
    suf = "th" if 10 <= p % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(p % 10, "th")
    return f"{p}{suf}"


def cls(x):
    return "pos" if (x or 0) > 0 else "neg" if (x or 0) < 0 else ""


def dstr(iso, fmt="d M Y"):
    y, m, d = (int(p) for p in iso[:10].split("-"))
    mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][m - 1]
    return {"d M Y": f"{d} {mon} {y}", "M Y": f"{mon} {y}", "d M": f"{d} {mon}", "M y": f"{mon} ’{str(y)[2:]}"}[fmt]


# ---------------------------------------------------------------- page parts
def kpi(label, value, sub="", tone=""):
    return f'<div class="kpi {tone}"><div class="l">{e(label)}</div><div class="v">{value}</div><div class="s">{sub}</div></div>'


def kpis(items, n=3):
    return f'<div class="kpis k{n}">' + "".join(kpi(*i) for i in items) + "</div>"


def table(headers, rows, right=(), hl=None):
    h = "".join(f'<th class="{"r" if i in right else ""}">{e(c)}</th>' for i, c in enumerate(headers))
    body = ""
    for ri, r in enumerate(rows):
        body += f'<tr class="{"hl" if hl == ri else ""}">' + "".join(f'<td class="{"r" if i in right else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>"
    return f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>"


def fig(svg, caption=""):
    return f'<div class="fig">{svg}</div>' + (f'<div class="cap">{caption}</div>' if caption else "")


def points(items):
    return '<ul class="pts">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def more(guide_title, url):
    short = url.replace("https://", "")
    return f'<div class="more"><span>Read more: <a href="{e(url)}">{e(guide_title)}</a></span><span><a href="{e(url)}">{e(short)}</a></span></div>'


def qr_svg(url):
    import segno
    q = segno.make(url, error="m", micro=False)
    return q.svg_inline(dark=INK, light=None, border=0, scale=1, omitsize=True)


# ---------------------------------------------------------------- charts
def _ticks(lo, hi, n=5):
    if hi == lo:
        hi = lo + 1
    raw = (hi - lo) / n
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    t = math.ceil(lo / step) * step
    out = []
    while t <= hi + 1e-9:
        out.append(round(t, 10))
        t += step
    return out


def line_chart(series, w=680, h=210, yfmt=lambda v: f"{v:,.0f}", xticks=(), log=False, ylim=None, hlines=(), bands=(), area=None, zero=False, marks=(), ypad=0.06, nticks=5):
    """series: [{'pts': [(x, y)...], 'color': hex, 'width': 1.6, 'dash': '4 3'}]; x numeric."""
    x0, x1, y0, y1 = 46, w - 10, 10, h - 24
    allx = [p[0] for s in series for p in s["pts"]]
    ally = [p[1] for s in series for p in s["pts"]] + [b for bd in bands for b in (bd[1] + bd[2])] if bands else [p[1] for s in series for p in s["pts"]]
    for hl in hlines:
        ally.append(hl[0])
    lo, hi = (ylim if ylim else (min(ally), max(ally)))
    if zero:
        lo, hi = min(lo, 0), max(hi, 0)
    if not ylim:
        pad = (hi - lo) * ypad or 1
        lo, hi = lo - pad, hi + pad
    f = (lambda v: math.log(v)) if log else (lambda v: v)
    flo, fhi = f(lo), f(hi)
    xa, xb = min(allx), max(allx)
    X = lambda x: x0 + (x - xa) / ((xb - xa) or 1) * (x1 - x0)
    Y = lambda v: y1 - (f(v) - flo) / ((fhi - flo) or 1) * (y1 - y0)
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">']
    ticks = [t for t in (_ticks(lo, hi, nticks) if not log else [v for v in (10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000) if lo <= v <= hi])]
    for t in ticks:
        zy = abs(t) < 1e-9
        o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{INK if zy else LINE}" stroke-width="{0.9 if zy else 0.6}"/>')
        o.append(f'<text x="{x0 - 6}" y="{Y(t) + 3:.1f}" text-anchor="end" font-size="9.5" fill="{MUTED}" font-family="Noto Sans">{e(yfmt(t))}</text>')
    for bd in bands:                                   # (color, lows, highs) aligned with series[0]
        col, lows, highs = bd
        xs = [p[0] for p in series[0]["pts"]]
        top = " ".join(f"{X(x):.1f},{Y(v):.1f}" for x, v in zip(xs, highs))
        bot = " ".join(f"{X(x):.1f},{Y(v):.1f}" for x, v in reversed(list(zip(xs, lows))))
        o.append(f'<polygon points="{top} {bot}" fill="{col}" opacity=".5"/>')
    for hv, label, col in hlines:
        o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(hv):.1f}" y2="{Y(hv):.1f}" stroke="{col}" stroke-width="0.9" stroke-dasharray="4 3"/>')
        o.append(f'<text x="{x1}" y="{Y(hv) - 3:.1f}" text-anchor="end" font-size="9" fill="{col}" font-weight="700" font-family="Noto Sans">{e(label)}</text>')
    for si, s in enumerate(series):
        pts = " ".join(f"{X(x):.1f},{Y(v):.1f}" for x, v in s["pts"])
        if area is not None and si == 0:
            base = Y(area) if area is not False else y1
            o.append(f'<polygon points="{X(s["pts"][0][0]):.1f},{base:.1f} {pts} {X(s["pts"][-1][0]):.1f},{base:.1f}" fill="{s.get("fill", TEAL_S)}" opacity=".9"/>')
        o.append(f'<polyline points="{pts}" fill="none" stroke="{s.get("color", TEAL)}" stroke-width="{s.get("width", 1.6)}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{s["dash"]}"' if s.get("dash") else "") + "/>")
    for mx, my, label, col in marks:
        o.append(f'<circle cx="{X(mx):.1f}" cy="{Y(my):.1f}" r="3.2" fill="{col}" stroke="#fff" stroke-width="1"/>')
        if label:
            o.append(f'<text x="{min(X(mx) + 6, x1 - 2):.1f}" y="{Y(my) - 6:.1f}" font-size="9" fill="{INK}" font-weight="700" font-family="Noto Sans" text-anchor="{"end" if X(mx) > x1 - 90 else "start"}">{e(label)}</text>')
    for xv, label in xticks:
        o.append(f'<text x="{X(xv):.1f}" y="{h - 7}" text-anchor="middle" font-size="9.5" fill="{MUTED}" font-family="Noto Sans">{e(label)}</text>')
    o.append("</svg>")
    return "".join(o)


def bars(values, labels, w=680, h=170, colors=None, yfmt=lambda v: f"{v:,.0f}", line=None, label_fmt=None, gap=0.28):
    x0, x1, y0, y1 = 46, w - 10, 12, h - 26
    lo, hi = min(0, min(values)), max(0, max(values))
    pad = (hi - lo) * .1 or 1
    hi += pad
    lo = lo - pad if lo < 0 else 0
    Y = lambda v: y1 - (v - lo) / ((hi - lo) or 1) * (y1 - y0)
    n = len(values)
    bw = (x1 - x0) / n
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">']
    for t in _ticks(lo, hi, 4):
        o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{INK if abs(t) < 1e-9 else LINE}" stroke-width=".7"/>')
        o.append(f'<text x="{x0 - 6}" y="{Y(t) + 3:.1f}" text-anchor="end" font-size="9.5" fill="{MUTED}" font-family="Noto Sans">{e(yfmt(t))}</text>')
    for i, v in enumerate(values):
        c = (colors[i] if colors else (TEAL if v >= 0 else LOSS))
        bx = x0 + i * bw + bw * gap / 2
        top, bot = Y(max(v, 0)), Y(min(v, 0))
        o.append(f'<rect x="{bx:.1f}" y="{top:.1f}" width="{bw * (1 - gap):.1f}" height="{max(bot - top, .6):.1f}" fill="{c}" rx="1"/>')
        if label_fmt:
            o.append(f'<text x="{bx + bw * (1 - gap) / 2:.1f}" y="{(top - 3) if v >= 0 else (bot + 10):.1f}" text-anchor="middle" font-size="8.6" fill="{INK}" font-family="Noto Sans" font-weight="600">{e(label_fmt(v))}</text>')
        if labels[i]:
            o.append(f'<text x="{bx + bw * (1 - gap) / 2:.1f}" y="{h - 8}" text-anchor="middle" font-size="9" fill="{MUTED}" font-family="Noto Sans">{e(labels[i])}</text>')
    if line:
        pts = " ".join(f"{x0 + i * bw + bw / 2:.1f},{Y(v):.1f}" for i, v in enumerate(line))
        o.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    o.append("</svg>")
    return "".join(o)


def hbars(rows, ref=None, w=680, row_h=22, fmt=lambda v: f"{v:+.2f}%", ref_label="NIFTY 50"):
    """rows: [(label, value)] as horizontal bars from a zero line, gains teal and falls red. ref draws a dashed line for a benchmark."""
    vals = [v for _, v in rows] + ([ref] if ref is not None else []) + [0]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * .12 or 1
    lo, hi = lo - pad, hi + pad
    xl, xr, top = 92, w - 12, 16
    h = top + len(rows) * row_h + 6
    X = lambda v: xl + (v - lo) / ((hi - lo) or 1) * (xr - xl)
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">']
    o.append(f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="{top - 4}" y2="{h - 4}" stroke="{INK}" stroke-width=".8"/>')
    for i, (lab, v) in enumerate(rows):
        y = top + i * row_h
        a, b = sorted((X(0), X(v)))
        o.append(f'<text x="0" y="{y + row_h / 2 + 3:.1f}" font-size="9.6" font-weight="600" fill="{INK}" font-family="Noto Sans">{e(lab)}</text>')
        o.append(f'<rect x="{a:.1f}" y="{y + 4:.1f}" width="{max(b - a, .8):.1f}" height="{row_h - 8}" rx="1.5" fill="{TEAL if v >= 0 else LOSS}"/>')
        tx, anc = (b + 4, "start") if v >= 0 else (a - 4, "end")
        o.append(f'<text x="{tx:.1f}" y="{y + row_h / 2 + 3:.1f}" text-anchor="{anc}" font-size="8.8" font-weight="600" fill="{INK}" font-family="Noto Sans">{e(fmt(v))}</text>')
    if ref is not None:
        o.append(f'<line x1="{X(ref):.1f}" x2="{X(ref):.1f}" y1="{top - 6}" y2="{h - 2}" stroke="{AMBER}" stroke-width="1.2" stroke-dasharray="4 3"/>')
        o.append(f'<text x="{X(ref):.1f}" y="{top - 8}" text-anchor="middle" font-size="8.6" font-weight="700" fill="{AMBER}" font-family="Noto Sans">{e(ref_label)} {e(fmt(ref))}</text>')
    o.append("</svg>")
    return "".join(o)


def scatter(points_xy, xline=None, trend=None, w=680, h=220, xlabel="", yfmt=lambda v: f"{v:.0f}%"):
    x0, x1, y0, y1 = 46, w - 14, 14, h - 34
    xs = [p[0] for p in points_xy]
    ys = [p[1] for p in points_xy] + [0]
    xa, xb, lo, hi = min(xs), max(xs), min(ys), max(ys)
    pad = (hi - lo) * .08
    lo -= pad
    hi += pad
    X = lambda v: x0 + (v - xa) / ((xb - xa) or 1) * (x1 - x0)
    Y = lambda v: y1 - (v - lo) / ((hi - lo) or 1) * (y1 - y0)
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">']
    for t in _ticks(lo, hi, 4):
        o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{INK if abs(t) < 1e-9 else LINE}" stroke-width=".7"/>')
        o.append(f'<text x="{x0 - 6}" y="{Y(t) + 3:.1f}" text-anchor="end" font-size="9.5" fill="{MUTED}" font-family="Noto Sans">{yfmt(t)}</text>')
    for t in _ticks(xa, xb, 6):
        o.append(f'<text x="{X(t):.1f}" y="{h - 18}" text-anchor="middle" font-size="9.5" fill="{MUTED}" font-family="Noto Sans">{t:g}</text>')
    o.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{h - 4}" text-anchor="middle" font-size="9" fill="{MUTED}" font-family="Noto Sans">{e(xlabel)}</text>')
    for px, py in points_xy:
        o.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="2.1" fill="{TEAL}" opacity=".45"/>')
    if trend:
        a, b = trend
        o.append(f'<line x1="{X(xa):.1f}" y1="{Y(a + b * xa):.1f}" x2="{X(xb):.1f}" y2="{Y(a + b * xb):.1f}" stroke="{AMBER}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    if xline is not None:
        o.append(f'<line x1="{X(xline[0]):.1f}" x2="{X(xline[0]):.1f}" y1="{y0}" y2="{y1}" stroke="{INK}" stroke-width="1.1" stroke-dasharray="2 3"/>')
        o.append(f'<text x="{X(xline[0]) + 5:.1f}" y="{y0 + 9}" font-size="9" font-weight="700" fill="{INK}" font-family="Noto Sans">{e(xline[1])}</text>')
    o.append("</svg>")
    return "".join(o)


def range_bars(rows, w=680, row_h=26, fmt=lambda v: f"{v:.1f}"):
    """rows: [(label, min, p25, median, p75, max, current)] drawn as horizontal range bars on one scale each."""
    h = len(rows) * row_h + 10
    xl, xr = 120, w - 14
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">']
    for i, (lab, mn, p25, med, p75, mx, cur) in enumerate(rows):
        y = 6 + i * row_h
        X = lambda v: xl + (v - mn) / ((mx - mn) or 1) * (xr - xl)
        o.append(f'<text x="0" y="{y + 12}" font-size="9.8" font-weight="700" fill="{INK}" font-family="Noto Sans">{e(lab)}</text>')
        o.append(f'<rect x="{xl}" y="{y + 5}" width="{xr - xl}" height="7" rx="3.5" fill="{LINE}"/>')
        o.append(f'<rect x="{X(p25):.1f}" y="{y + 3}" width="{max(X(p75) - X(p25), 1):.1f}" height="11" rx="3" fill="{TEAL_S}" stroke="{TEAL}" stroke-width=".8"/>')
        o.append(f'<line x1="{X(med):.1f}" x2="{X(med):.1f}" y1="{y + 2}" y2="{y + 15}" stroke="{TEAL_D}" stroke-width="1.6"/>')
        o.append(f'<circle cx="{X(cur):.1f}" cy="{y + 8.5}" r="4.4" fill="{AMBER}" stroke="#fff" stroke-width="1.2"/>')
        o.append(f'<text x="{xl}" y="{y + 23}" font-size="8" fill="{MUTED}" font-family="Noto Sans">{fmt(mn)}</text>')
        o.append(f'<text x="{xr}" y="{y + 23}" text-anchor="end" font-size="8" fill="{MUTED}" font-family="Noto Sans">{fmt(mx)}</text>')
    o.append("</svg>")
    return "".join(o)


def heat_months(monthly):
    """monthly: {'2026-01': pct,...} → 2-row grid of coloured cells."""
    cells = ""
    for k, v in monthly.items():
        a = min(abs(v) / 12, 1)
        bg = f"rgba(15,118,110,{.12 + .5 * a:.2f})" if v >= 0 else f"rgba(180,69,42,{.12 + .5 * a:.2f})"
        cells += f'<div style="background:{bg};border-radius:1.6mm;padding:2mm 1.4mm;text-align:center"><div style="font-size:6.9pt;color:{MUTED};font-weight:700;letter-spacing:.08em">{dstr(k + "-01", "M y").upper()}</div><div style="font-family:Fraunces,serif;font-size:11.5pt;font-weight:600;color:{INK}">{num(v, 1, True)}%</div></div>'
    return f'<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:2mm;margin:0 0 2mm">{cells}</div>'


# ---------------------------------------------------------------- assembling
def page(inner, n, total, title, ctx, cls_="", more_html=""):
    hd = (f'<div class="hd"><div><b>Markets</b><small>By Fund Your Freedom</small></div>'
          f'<div class="r"><b style="font-size:8pt;color:#fff;font-family:Noto Sans">{e(ctx["doc"])}</b><br>Data as of {e(ctx["asof"])} · Generated {e(ctx["generated"])}</div></div>')
    ft = (f'<div class="ft"><span class="id"><strong>Akhilesh Gururani · AMFI-registered Mutual Fund Distributor · ARN-76668 · EUIN E&#8209;136766</strong><br>Mutual Fund investments are subject to market risks, read all scheme related documents carefully.</span>'
          f'<span class="sm"><span>Fund Your Freedom. Education, not advice. Descriptive statistics of past data; not a forecast or recommendation.</span><span class="n">Page {n} of {total}</span></span></div>')
    return f'<section class="pg {cls_}">{hd}<div class="bd" data-title="{e(title)}">{inner}{more_html}</div>{ft}</section>'


def document(pages_html, title="Report"):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(title)}</title><style>{font_css()}{CSS}</style></head><body>{"".join(pages_html)}</body></html>'


def reading(title, paras, keep=""):
    """A plain-words box that quotes the page's own numbers (the report's version of a Read insight)."""
    body = "".join(f"<p>{x}</p>" for x in paras)
    return (f'<div class="ins"><div class="t">{e(title)}</div>{body}' + (f'<p><b>Keep in mind.</b> {keep}</p>' if keep else "") + '</div>')


def insight(shows, matters, limit):
    return (f'<div class="ins"><div class="t">In plain words</div><b>What this shows.</b> {shows} <b>Why it matters.</b> {matters} <b>Keep in mind.</b> {limit}</div>')
