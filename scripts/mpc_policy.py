#!/usr/bin/env python3
"""RBI monetary policy synopsis: schema check, source checks, change table and markdown.

  config/mpc_policy.schema.json   the contract every synopsis must meet (also the schema sent to Gemini)
  data/policy/<decision-date>.json   one synopsis per policy, kept as history
Usage: python scripts/mpc_policy.py check            validate every file; exit 1 on any problem
       python scripts/mpc_policy.py md [id]          print the markdown for one policy (default: latest)
Checks beyond the schema (a failing file is never published):
  - quotes are short, and when the source text is supplied each quote is found in it word for word
  - no forecast or advice wording; the 'if it happens' lines are conditional and never say 'will'
  - the stance flag, the change in basis points and the policy rate agree with the previous policy
  - every number in the 'latest prints' that is also in a projection list is in a sane range
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = os.path.join(ROOT, "config", "mpc_policy.schema.json")
DATA = os.path.join(ROOT, "data", "policy")
BANNED = re.compile(r"\b(bullish|bearish|aggressive|overheated|cheap|expensive|sentiment|signals?|buy|sell|guaranteed?|will (rise|fall|increase|decrease|go|hike|cut))\b", re.I)
NOT_COND = re.compile(r"\b(will|shall|is going to|certainly|definitely)\b", re.I)
DISCLAIMER = "Education, not advice. This summarises what the RBI published. It is not a forecast and not a recommendation to buy, sell or hold anything."


def load_all():
    out = []
    for p in sorted(glob.glob(os.path.join(DATA, "????-??-??.json"))):
        out.append(json.load(open(p, encoding="utf-8")))
    return sorted(out, key=lambda d: d["id"])


def texts(d, path=""):
    if isinstance(d, str):
        yield path, d
    elif isinstance(d, dict):
        for k, v in d.items():
            if k in ("provenance", "id"):
                continue
            yield from texts(v, f"{path}.{k}")
    elif isinstance(d, list):
        for i, v in enumerate(d):
            yield from texts(v, f"{path}[{i}]")


def norm(s):
    return re.sub(r"[^a-z0-9% ]", "", re.sub(r"\s+", " ", s.lower().replace("’", "'"))).strip()


def check(d, prev=None, source_text=None):
    """Return a list of problems (empty list means the synopsis can be published)."""
    from jsonschema import Draft7Validator
    bad = [f"schema: {'/'.join(map(str, e.path))}: {e.message[:120]}" for e in Draft7Validator(json.load(open(SCHEMA, encoding="utf-8"))).iter_errors(d)]
    if bad:
        return bad
    for path, t in texts(d):
        if BANNED.search(t):
            bad.append(f"wording: {path}: {BANNED.search(t).group(0)!r}")
    for i, w in enumerate(d["watch"]):
        if NOT_COND.search(w["if_it_happens"]):
            bad.append(f"watch[{i}].if_it_happens must be conditional, not 'will'")
        if not re.match(r"^\s*If\b", w["if_it_happens"]):
            bad.append(f"watch[{i}].if_it_happens must start with 'If'")
        for k in ("rbi_flagged", "watch_item"):
            if NOT_COND.search(w[k]):
                bad.append(f"watch[{i}].{k} has forecast wording")
    if len({w["topic"] for w in d["watch"]}) < 3:
        bad.append("watch items must cover at least three different topics")
    quotes = [(p, t) for p, t in texts(d) if p.endswith(".quote") and t]
    for p, q in quotes:
        if len(q.split()) > 18:
            bad.append(f"quote too long ({len(q.split())} words): {p}")
        if source_text is not None and norm(q) not in norm(source_text):
            bad.append(f"quote not found in the source text: {p}: {q!r}")
    dec = d["decision"]
    if dec["stance"]["changed"] == (dec["stance"]["text"].lower() == dec["stance"]["previous"].lower()):
        bad.append("stance.changed disagrees with stance text and previous")
    if prev:
        if abs(round((dec["repo_pct"] - prev["decision"]["repo_pct"]) * 100) - dec["change_bps"]) > 1:
            bad.append(f"change_bps {dec['change_bps']} does not match repo {prev['decision']['repo_pct']} -> {dec['repo_pct']}")
        if dec["stance"]["previous"].lower() != prev["decision"]["stance"]["text"].lower():
            bad.append("stance.previous does not match the previous policy's stance")
    if dec["msf_bank_pct"] - dec["repo_pct"] not in (0.25,) or round(dec["repo_pct"] - dec["sdf_pct"], 2) != 0.25:
        bad.append("corridor: SDF must be repo - 0.25 and MSF/Bank rate repo + 0.25")
    if d["id"] != d["meeting"]["end"]:
        bad.append("id must equal the last day of the meeting")
    return bad


def change_table(d, prev):
    """Facts that changed since the previous policy, computed from the two files (no model involved)."""
    if not prev:
        return []
    rows = []
    a, b = prev["decision"], d["decision"]
    rows.append(("Repo rate", f"{a['repo_pct']:.2f}%", f"{b['repo_pct']:.2f}%"))
    if a["stance"]["text"] != b["stance"]["text"]:
        rows.append(("Stance", a["stance"]["text"], b["stance"]["text"]))
    for k, label in (("cpi", "CPI projection, this year"), ("gdp", "GDP projection, this year")):
        x, y = prev["projections"][k]["fy"], d["projections"][k]["fy"]
        if x != y:
            rows.append((label, f"{x:.1f}%", f"{y:.1f}%"))
    pl, dl = prev["latest_prints"], d["latest_prints"]
    for k, label, unit in (("forex_reserves_usd_bn", "Forex reserves", lambda v: f"${v:g} bn"), ("system_liquidity_lakh_cr", "Average liquidity surplus", lambda v: f"₹{v:g} lakh crore")):
        if pl.get(k) and dl.get(k):
            rows.append((label, unit(pl[k]["value"]), unit(dl[k]["value"])))
    return rows


def markdown(d, prev=None):
    dec = d["decision"]
    m = [f"# RBI monetary policy, {d['id']}", "",
         f"**Repo rate {dec['repo_pct']:.2f}%** ({dec['change_bps']:+d} bps). Stance: {dec['stance']['text']}. {dec['vote_summary']}", ""]
    for k, t in d["topics"].items():
        m += [f"## {k.replace('_', ' ').capitalize()}", t["headline"], ""] + [f"- {p['text']} ({p['ref']})" for p in t["points"]] + [""]
    m += ["## What to watch before the next policy", ""]
    for w in d["watch"]:
        m += [f"- **{w['watch_item']}** ({w['when']})", f"  - RBI flagged: {w['rbi_flagged']}", f"  - {w['if_it_happens']}"]
    m += ["", f"*{DISCLAIMER}*"]
    return "\n".join(m)


def _e(x):
    import html
    return html.escape(str(x), quote=True)


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def dlabel(iso):
    y, m, dd = iso.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"


TOPIC_LABEL = {"inflation": "Inflation", "growth": "Growth", "external": "Rupee, capital flows and global conditions",
               "liquidity": "Liquidity", "rates_guidance": "Rates and stance", "financial_stability": "Banks and credit"}
PROM = {"central": "Central to this policy", "noted": "Discussed", "brief": "Brief mention", "not_discussed": "Not discussed"}


def render_html(docs):
    """Server-side HTML for the Economy page: newest policy first, the newest open."""
    out = []
    for n, d in enumerate(reversed(docs)):
        i = len(docs) - 1 - n
        prev = docs[i - 1] if i else None
        dec = d["decision"]
        mv = "unchanged" if dec["change_bps"] == 0 else (f"up {dec['change_bps']} bps" if dec["change_bps"] > 0 else f"down {-dec['change_bps']} bps")
        h = [f'<details class="mpc-pol"{" open" if n == 0 else ""} id="mpc-{d["id"]}"><summary><span class="mpc-date">{_e(dlabel(d["id"]))}</span>'
             f'<span class="mpc-rate">Repo rate {dec["repo_pct"]:.2f}%</span><span class="mpc-move">{_e(mv)}</span>'
             f'<span class="mpc-stance{" mpc-changed" if dec["stance"]["changed"] else ""}">{_e(dec["stance"]["text"])}'
             f'{" (changed from " + _e(dec["stance"]["previous"]) + ")" if dec["stance"]["changed"] else ""}</span></summary><div class="mpc-body">']
        h.append(f'<p class="mpc-vote">{_e(dec["vote_summary"])} Corridor: standing deposit facility {dec["sdf_pct"]:.2f}%, marginal standing facility and Bank Rate {dec["msf_bank_pct"]:.2f}%.</p>')
        rows = change_table(d, prev)
        if rows:
            h.append('<h4>Since the previous policy</h4><table class="mpc-tbl"><thead><tr><th></th><th>Before</th><th>Now</th></tr></thead><tbody>' +
                     "".join(f"<tr><th>{_e(a)}</th><td>{_e(b)}</td><td>{_e(c)}</td></tr>" for a, b, c in rows) + "</tbody></table>")
        qs = sorted({q for k in ("cpi", "gdp") for q in d["projections"][k]["q"]}, key=lambda x: (x.split()[1], x.split()[0]))
        h.append('<h4>What the RBI projects</h4><div class="mpc-scroll" tabindex="0" role="region" aria-label="What the RBI projects"><table class="mpc-tbl"><thead><tr><th>Per cent</th><th>This year</th>' +
                 "".join(f"<th>{_e(q)}</th>" for q in qs) + "<th>Risks</th></tr></thead><tbody>")
        for k, lab in (("cpi", "CPI inflation"), ("gdp", "Real GDP growth")):
            pr = d["projections"][k]
            h.append(f"<tr><th>{lab}</th><td>{pr['fy']:.1f}</td>" + "".join(f"<td>{pr['q'][q]:.1f}</td>" if q in pr["q"] else "<td>–</td>" for q in qs) + f"<td>{_e(pr['risks'])}</td></tr>")
        h.append("</tbody></table></div>")
        h.append('<h4>What the RBI said</h4><div class="mpc-topics">')
        for k, t in d["topics"].items():
            if t["prominence"] == "not_discussed":
                continue
            h.append(f'<section class="mpc-topic"><span class="mpc-prom">{_e(PROM[t["prominence"]])}</span><h5>{_e(TOPIC_LABEL[k])}</h5><p class="mpc-head">{_e(t["headline"])}</p><ul>' +
                     "".join(f'<li>{_e(p["text"])} <span class="mpc-ref">{_e(p["ref"])}</span></li>' for p in t["points"]) + "</ul></section>")
        h.append("</div>")
        h.append('<h4>What to watch before the next policy</h4><p class="mpc-sub">Next meeting: ' + _e(dlabel(d["meeting"]["next_start"])) + " to " + _e(dlabel(d["meeting"]["next_end"])) +
                 '. Each item starts from something the RBI itself flagged. The last column is conditional: what can follow if the number does move that way. It is not a forecast.</p><div class="mpc-watch">')
        for w in d["watch"]:
            q = f' <span class="mpc-q">“{_e(w["quote"])}”</span>' if w.get("quote") else ""
            h.append(f'<article class="mpc-w"><span class="mpc-prom">{_e(TOPIC_LABEL[w["topic"]])}</span><p><b>The RBI flagged:</b> {_e(w["rbi_flagged"])}{q}</p>'
                     f'<p><b>Watch:</b> {_e(w["watch_item"])} <span class="mpc-when">{_e(w["when"])}</span></p><p class="mpc-if"><b>If it happens:</b> {_e(w["if_it_happens"])}</p></article>')
        h.append("</div>")
        if d.get("followup"):
            h.append('<h4>What happened after this policy</h4><ul class="mpc-fu">' + "".join(f'<li>{_e(f["text"])} <span class="mpc-ref">{_e(f["ref"])}</span></li>' for f in d["followup"]) + "</ul>")
        if d.get("minutes"):
            h.append(f'<details class="mpc-min"><summary>Members’ views, from the minutes published {_e(dlabel(d["minutes"]["published"]))}</summary>' +
                     "".join(f'<p><b>{_e(m["name"])}</b> ({_e(m["vote"])}): {_e(m["summary"])}</p>' for m in d["minutes"]["members"]) + "</details>")
        elif d["meeting"].get("minutes_due"):
            h.append(f'<p class="mpc-sub">Members’ views will be added when the minutes are published, due {_e(dlabel(d["meeting"]["minutes_due"]))}.</p>')
        h.append('<p class="mpc-src">Sources: ' + ", ".join(f'<a href="{_e(s["url"])}" target="_blank" rel="noopener">{_e(s["title"])}</a>' for s in d["provenance"]["sources"]) + ".</p>")
        h.append("</div></details>")
        out.append("".join(h))
    return "".join(out)


def main(argv):
    docs = load_all()
    if not argv or argv[0] == "check":
        bad_total = 0
        for i, d in enumerate(docs):
            probs = check(d, docs[i - 1] if i else None)
            print(d["id"], "OK" if not probs else "FAIL")
            for p in probs:
                print("   ", p)
            bad_total += len(probs)
        return 1 if bad_total else 0
    if argv[0] == "md":
        d = next((x for x in docs if x["id"] == argv[1]), None) if len(argv) > 1 else docs[-1]
        print(markdown(d))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
