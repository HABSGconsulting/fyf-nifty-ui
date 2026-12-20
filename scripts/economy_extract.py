#!/usr/bin/env python3
"""Latest official figures via one Gemini call with Google Search, then verified against the source page before anything is stored.

For each target the model must return JSON {value, period, unit, source_url, quote}. We then
  1. accept only official domains,
  2. fetch the source page ourselves and require the quoted sentence (or the number plus the period) to be on it,
  3. require the value to be inside a plausible range and the period to be newer than what we already hold.
If any check fails nothing is stored and the card keeps its last good value. Uses secret GEMINI_API_KEY_DATA (never printed).
Usage: python scripts/economy_extract.py [--dry] [id ...]      output: data/economy/extracted.csv"""
import csv, io, json, os, re, sys, time
from datetime import date, datetime, timezone

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "economy", "extracted.csv")
FIELDS = ["indicator", "period", "value", "unit", "source_url", "quote", "checks", "model", "fetched_at", "parser"]
PARSER = "extract-1"
OFFICIAL = ("pib.gov.in", "mospi.gov.in", "rbi.org.in", "gst.gov.in", "gstcouncil.gov.in", "commerce.gov.in", "finmin.nic.in", "incometaxindia.gov.in", "eaindustry.nic.in", "amfiindia.com", "nsdl.co.in", "cdslindia.com")

TARGETS = {
    "cpi_headline": dict(what="the all-India year-on-year CPI (combined) inflation rate for the latest month, from the MoSPI press release", unit="% year on year", lo=-5, hi=15, freq="M", lag=1),
    "cpi_food": dict(what="the year-on-year Consumer Food Price Index (CFPI) inflation rate, all-India combined, for the latest month, from the MoSPI press release", unit="% year on year", lo=-15, hi=25, freq="M", lag=1),
    "wpi": dict(what="the year-on-year WPI inflation rate (all commodities) for the latest month, from the Office of the Economic Adviser press release", unit="% year on year", lo=-10, hi=25, freq="M", lag=1),
    "iip": dict(what="the year-on-year growth rate of the Index of Industrial Production (IIP) for the latest month, from the MoSPI press release", unit="% year on year", lo=-15, hi=25, freq="M", lag=2),
    "gst": dict(what="the gross GST revenue collected in the latest month, in Rs lakh crore (convert from crore if needed), from the Ministry of Finance press release", unit="Rs lakh crore", lo=0.5, hi=4, freq="M", lag=1, source_scale=100000),
    "gdp": dict(what="the year-on-year real GDP growth rate for the latest quarter (the period is the LAST month of that quarter, e.g. 2026-09 for July-September 2026), from the MoSPI quarterly estimates press release", unit="% year on year, real", lo=-10, hi=15, freq="M", lag=6),
    "sip": dict(what="the total monthly SIP contribution (SIP inflow) of the Indian mutual fund industry in Rs crore for the latest month, from AMFI's monthly data release", unit="Rs crore", lo=5000, hi=60000, freq="M", lag=1),
    "forex": dict(what="India's total foreign exchange reserves in US$ billion as on the last Friday of the latest month, from the RBI weekly statistical supplement or RBI press release", unit="US$ billion", lo=300, hi=1000, freq="M", lag=1),
    "demat": dict(what="the total number of demat accounts in India in crore at the end of the latest month, from NSDL and CDSL data (give the combined total if both are reported)", unit="crore", lo=5, hi=60, freq="M", lag=1),
    "ca": dict(what="India's current account balance as a percentage of GDP for the latest quarter (negative means deficit; the period is the LAST month of that quarter, e.g. 2026-09 for July-September 2026), from the RBI balance of payments press release", unit="% of GDP", lo=-8, hi=5, freq="M", lag=6, quarterly=True),
}

PROMPT = """Today is {today}. Use Google Search to find {what}.
The most recent release is expected to cover {expected} (look for that first; if it is not out yet, take the latest one you can find, but never one older than {oldest}).
Rules: use ONLY an official release page (pib.gov.in, mospi.gov.in, rbi.org.in, gst.gov.in). Report the most recent release, not an older one.
Reply with ONE JSON object and nothing else:
{{"value": <number>, "period": "<YYYY-MM of the month the figure is for>", "unit": "{unit}", "source_url": "<exact URL of the official page>", "quote": "<one sentence copied word for word from that page that contains the number>"}}
If you cannot find it on an official page, reply {{"value": null}}."""


PROMPT_PERIOD = """Today is {today}. Use Google Search to find {what}, but for {label}, not the latest one.
Rules: use ONLY an official release page (pib.gov.in, mospi.gov.in, rbi.org.in, gst.gov.in). The figure must be the one published for {label}.
Reply with ONE JSON object and nothing else:
{{"value": <number>, "period": "{period}", "unit": "{unit}", "source_url": "<exact URL of the official page>", "quote": "<one sentence copied word for word from that page that contains the number>"}}
If you cannot find it on an official page, reply {{"value": null}}."""

MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def period_label(period, quarterly=False):
    y, m = int(period[:4]), int(period[5:])
    return f"the quarter ending {MONTH_NAMES[m - 1]} {y}" if quarterly else f"{MONTH_NAMES[m - 1]} {y}"


def backfill_periods(i, today, months=12):
    t = TARGETS[i]
    latest = months_back(today, t.get("lag", 1))
    if t.get("quarterly") or i == "gdp":                       # quarter-end months, going back
        y, m = int(latest[:4]), int(latest[5:])
        out = []
        for _ in range(5):
            out.append(f"{y:04d}-{m:02d}")
            m -= 3
            if m < 1:
                y, m = y - 1, m + 12
        return out
    return [months_back(today, t.get("lag", 1) + k) for k in range(1, months + 1)]


def norm(t):
    t = str(t).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-").replace(" ", " ")
    return re.sub(r"\s+", " ", t).strip().lower()


def parse_model_json(text):
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except ValueError:
        return None


def domain_ok(url):
    host = re.sub(r"^https?://", "", str(url)).split("/")[0].lower().split(":")[0]
    return any(host == d or host.endswith("." + d) for d in OFFICIAL)


def period_ok(period, freq="M"):
    return bool(re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", str(period)))


def months_back(today, n):
    m = today.year * 12 + today.month - 1 - n
    return f"{m // 12:04d}-{m % 12 + 1:02d}"


def indian(n):
    s_ = f"{int(round(n)):d}"
    if len(s_) <= 3:
        return s_
    head, tail = s_[:-3], s_[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def number_forms(v, scale=1):
    f = {f"{v:g}", f"{v:.1f}", f"{v:.2f}"}
    if abs(v) >= 1000:
        f.add(f"{v:,.0f}")
    if scale != 1:                                        # value stored in lakh crore, source printed in crore
        big = v * scale
        f |= {indian(big), f"{int(round(big)):,}", f"{int(round(big))}"}
    return f


def pib_url(url):
    m = re.search(r"(?i)pib\.gov\.in/.*PRID=(\d+)", str(url))
    return f"https://pib.gov.in/PressReleasePage.aspx?PRID={m.group(1)}" if m else url


def quote_on_page(quote, page, value, scale=1):
    """Exact normalised match, or: the number occurs on the page and >=80% of the quote's words sit within 300 characters of it."""
    p, q = norm(page), norm(quote)
    if len(q) >= 25 and q in p:
        return "quote found on page"
    words = [w for w in re.findall(r"[a-z0-9%]+(?:[.,][a-z0-9%]+)*", q) if len(w) > 2]
    for f in number_forms(value, scale):
        for m in re.finditer(r"(?<![\d.,])" + re.escape(f) + r"(?!\d|\.\d)", p):
            win = p[max(0, m.start() - 300): m.end() + 300]
            if words and sum(w in win for w in words) / len(words) >= 0.8:
                return "quote words found around the number on the page"
    return None


LAST_STATUS = {}


def page_text(session, url):
    r = session.get(url, timeout=45)
    LAST_STATUS[url] = f"HTTP {r.status_code}"
    if r.status_code != 200:
        return None
    if r.content[:4] == b"%PDF":
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(r.content)).pages)
    return re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", r.text)


def verify(item, target, page, held_period=None, today=None, requested=None):
    """Return (ok, checks list). Pure function: easy to test."""
    checks = []
    try:
        v = float(item.get("value"))
    except (TypeError, ValueError):
        return False, ["value is not a number"]
    if not (target["lo"] <= v <= target["hi"]):
        return False, [f"value {v} outside plausible range {target['lo']}..{target['hi']}"]
    checks.append("range ok")
    if not period_ok(item.get("period"), target["freq"]):
        return False, checks + [f"bad period {item.get('period')!r}"]
    checks.append("period format ok")
    today = today or date.today()
    if requested:                                              # history mode: it must be exactly the month we asked for
        if str(item["period"]) != requested:
            return False, checks + [f"asked for {requested}, got {item['period']}"]
        checks.append("period is the one requested")
    else:
        oldest = months_back(today, target.get("lag", 1) + 1)
        if str(item["period"]) < oldest:
            return False, checks + [f"too old: {item['period']} is before {oldest}"]
        checks.append("recent enough")
        if held_period and str(item["period"]) <= held_period:
            return False, checks + [f"not newer than held {held_period}"]
        checks.append("newer than held")
    if not domain_ok(item.get("source_url", "")):
        return False, checks + ["source is not an official domain"]
    checks.append("official domain")
    if page is None:
        return False, checks + ["source page could not be fetched"]
    scale = target.get("source_scale", 1)
    how = quote_on_page(item.get("quote", ""), page, v, scale)
    if not how:
        return False, checks + ["quote not found on the fetched page"]
    checks.append(how)
    q = norm(item.get("quote", ""))
    forms = number_forms(v, scale)
    if not any(re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d]|\.\d)", q) for n in forms):
        return False, checks + ["number not in the quote"]
    checks.append("number in quote")
    return True, checks


def ask(models, key, prompt, search=True):
    last = ""
    for model in models:
        for attempt in range(2):
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                  headers={"x-goog-api-key": key, "Content-Type": "application/json"},
                                  json={"contents": [{"parts": [{"text": prompt}]}], **({"tools": [{"google_search": {}}]} if search else {}),
                                        "generationConfig": {"temperature": 0}}, timeout=120)
            except Exception as e:
                last = type(e).__name__; time.sleep(3); continue
            if r.status_code == 200:
                j = r.json()
                parts = (((j.get("candidates") or [{}])[0].get("content") or {}).get("parts")) or []
                return model, "".join(p.get("text", "") for p in parts), j
            last = f"HTTP {r.status_code} {r.text[:160]}"
            if r.status_code in (400, 403, 404):
                break                                    # wrong model or no access: try the next model
            time.sleep(4)
    return None, last, None


def held(indicator):
    best = ""
    if os.path.isfile(OUT):
        for r in csv.DictReader(open(OUT, encoding="utf-8")):
            if r["indicator"] == indicator and r["period"] > best:
                best = r["period"]
    return best or None


def held_periods(indicator):
    if not os.path.isfile(OUT):
        return set()
    return {r["period"] for r in csv.DictReader(open(OUT, encoding="utf-8")) if r["indicator"] == indicator}


def run_backfill(ids, key, models, session, dry):
    """One-time history: ask for each missing month separately; every figure goes through the same checks."""
    from concurrent.futures import ThreadPoolExecutor
    jobs = []
    for i in ids:
        have = held_periods(i)
        jobs += [(i, p) for p in backfill_periods(i, date.today()) if p not in have]
    print(f"backfill: {len(jobs)} month(s) to look up")

    def work(job):
        i, p = job
        t = TARGETS[i]
        label = period_label(p, quarterly=bool(TARGETS[i].get("quarterly") or i == "gdp"))
        prompt = PROMPT_PERIOD.format(today=date.today().isoformat(), what=t["what"], label=label, period=p, unit=t["unit"])
        item = None
        for attempt in range(2):                              # second try nudges the search toward the monthly press release / table
            extra = "" if attempt == 0 else f"\nTip: search for the official press release or monthly table published in the weeks after {label} ended, and for later releases that repeat {label} in a comparison table."
            model, text, raw = ask(models, key, prompt + extra)
            if not model:
                return job, None, [f"no answer ({text[:80]})"]
            item = parse_model_json(text)
            if item and item.get("value") is not None:
                break
        if not item or item.get("value") is None:
            return job, None, ["model found nothing on an official page"]
        try:
            page = page_text(session, pib_url(item.get("source_url", ""))) if domain_ok(item.get("source_url", "")) else None
        except Exception as e:
            page = None
        ok, checks = verify(item, t, page, None, None, requested=p)
        return job, ({"indicator": i, "period": p, "value": item["value"], "unit": t["unit"], "source_url": item["source_url"], "quote": item["quote"][:400],
                      "checks": "; ".join(checks), "model": model, "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "parser": PARSER} if ok else None), checks

    rows, bad = [], 0
    with ThreadPoolExecutor(3) as ex:
        for (i, p), row, checks in ex.map(work, jobs):
            if row:
                rows.append(row); print(f"  {i} {p}: {row['value']}  OK")
            else:
                bad += 1; print(f"  {i} {p}: not stored ({checks[-1]})")
    if rows and not dry:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        new = not os.path.isfile(OUT)
        with open(OUT, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
    print(f"backfill: stored {len(rows)}, not stored {bad}")
    return 0


SOURCES = os.path.join(os.path.dirname(OUT), "sources.json")

DISCOVER = """Today is {today}. Use Google Search to find where {what} is published as a MONTH-BY-MONTH series.
Give up to 3 official URLs (pages, tables or PDFs) that show several months at once, or the monthly release page. Use ONLY these official sites: pib.gov.in, mospi.gov.in, rbi.org.in, gst.gov.in, amfiindia.com, nsdl.co.in, cdslindia.com.
Reply with ONE JSON object and nothing else: {{"urls": ["<url>", "<url>"]}}. If you cannot find any, reply {{"urls": []}}."""

READ = """Below is the text of an official page. For each period listed, find the figure for: {what}.
Periods wanted (YYYY-MM): {periods}
Use ONLY numbers that appear in the text. Skip a period if it is not in the text.
Reply with ONE JSON array and nothing else: [{{"period": "YYYY-MM", "value": <number in {unit}>, "quote": "<the line or sentence copied word for word from the text that holds the number>"}}]
TEXT:
{text}"""


def parse_model_list(text):
    m = re.search(r"\[.*\]", text or "", re.S)
    if not m:
        return []
    try:
        v = json.loads(m.group(0))
    except ValueError:
        return []
    return [x for x in v if isinstance(x, dict)]


def load_sources():
    try:
        return json.load(open(SOURCES, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def run_discover(ids, key, models, session, dry):
    """Stage 1 (paid, Search): find where each series is published. Done once per indicator; the URLs are saved."""
    found = load_sources()
    for i in ids:
        if found.get(i):
            print(f"  {i}: sources already saved"); continue
        model, text, raw = ask(models, key, DISCOVER.format(today=date.today().isoformat(), what=TARGETS[i]["what"]))
        item = parse_model_json(text) if model else None
        if not model:
            print(f"  {i}: search call failed ({text[:160]})")
        elif not item:
            print(f"  {i}: search answered but gave no readable list")
        urls = []
        for u in (item or {}).get("urls", []):
            u = pib_url(u)
            try:
                ok = domain_ok(u) and len(page_text(session, u) or "") > 500
            except Exception:
                ok = False
            print(f"  {i}: {u} {'kept' if ok else 'dropped (not official or not fetchable)'}")
            if ok:
                urls.append(u)
        if urls:
            found[i] = urls
    if not dry:
        os.makedirs(os.path.dirname(SOURCES), exist_ok=True)
        json.dump(found, open(SOURCES, "w", encoding="utf-8"), indent=1)
    print(f"discover: sources for {len([k for k in found if found[k]])} indicator(s)")
    return 0


def free_keys():
    """Free-tier keys, in order. The reader never uses the paid key."""
    return [k for k in (os.environ.get("GEMINI_API_KEY_FREE_1", ""), os.environ.get("GEMINI_API_KEY_FREE_2", "")) if k]


TEMPLATES = {   # addresses that follow a pattern; filled in for each wanted month (see template_urls)
    "demat": ["https://www.cdslindia.com/Downloads/Publications/Periodic%20Stats/{Month}%20-{YYYY}.pdf",
              "https://www.cdslindia.com/Downloads/Publications/Depository%20Statistics/Investor%20Archive/BO-Aggregate-{Month}-{YYYY}.csv"],
    "sip": ["https://portal.amfiindia.com/spages/am{mon}{YYYY}repo.pdf"],
    "forex": ["https://www.rbi.org.in/Scripts/BS_viewWssExtract.aspx?SelectedDate={LASTFRI}"],
}
LINK_WORDS = {"ca": "balance of payments"}   # for these, an index link is followed only if its text has these words
PRID_STATE = os.path.join(os.path.dirname(OUT), "prid_scan.json")
PRID_BATCH = 150        # release numbers probed per run (resumable)
FOLLOW_MAX = 6          # newest links followed from each index page


def page_links(session, url, words=None):
    """Links on an index page that point at a PDF or a release page, in page order, same official domain only.
    With `words`, only links whose visible text contains them."""
    try:
        r = session.get(url, timeout=45)
    except Exception:
        return []
    if r.status_code != 200 or r.content[:4] == b"%PDF":
        return []
    from urllib.parse import urljoin
    out = []
    for h, label in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', r.text, re.I | re.S):
        u = urljoin(url, h.strip())
        text = re.sub(r"<[^>]+>", " ", label).lower()
        if words and words not in " ".join(text.split()):
            continue
        if domain_ok(u) and (u.lower().split("?")[0].endswith(".pdf") or "pressrelease" in u.lower() or "prid=" in u.lower()) and u not in out:
            out.append(u)
    return out


def last_friday(period):
    import calendar
    y, m = int(period[:4]), int(period[5:])
    d = calendar.monthrange(y, m)[1]
    while date(y, m, d).weekday() != 4:
        d -= 1
    return f"{m:02d}/{d:02d}/{y}"


def template_urls(i, periods):
    urls = []
    for p in periods:
        for t in TEMPLATES.get(i, []):
            urls.append(t.format(Month=MONTH_NAMES[int(p[5:]) - 1], mon=MONTH_NAMES[int(p[5:]) - 1][:3].lower(), YYYY=p[:4], LASTFRI=last_friday(p)))
    return urls


def scan_prids(session, known, dry=False):
    """RBI release numbers only go up (about 600 a quarter). Starting after the highest one we know, probe a batch of numbers
    and keep those whose page is a balance-of-payments release. Progress is saved so each run continues where the last stopped."""
    base = "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid="
    nums = [int(m.group(1)) for u in known for m in [re.search(r"prid=(\d+)", u, re.I)] if m]
    try:
        start = int(json.load(open(PRID_STATE)).get("next", 0))
    except (OSError, ValueError):
        start = 0
    start = max(start, max(nums) + 1 if nums else 0)
    if not start:
        return []
    found, last_real = [], start - 1
    for n in range(start, start + PRID_BATCH):
        try:
            txt = page_text(session, base + str(n)) or ""
        except Exception:
            continue
        if len(txt) > 1500:
            last_real = n
            if "balance of payments" in " ".join(txt.lower().split())[:3000]:
                found.append(base + str(n))
        time.sleep(0.2)
    if not dry:
        json.dump({"next": last_real + 1}, open(PRID_STATE, "w"))
    print(f"  ca: probed release numbers {start}..{start + PRID_BATCH - 1}, found {len(found)} balance-of-payments release(s)")
    return found

def rescale(item, target):
    """Pages often print US$ million where we store US$ billion (687,930 instead of 687.9). Divide by 1000 only when the
    original number is really in the quoted line, so the check against the page still means something."""
    try:
        v = float(item.get("value"))
    except (TypeError, ValueError):
        return item
    if "billion" in target.get("unit", "").lower() and v >= 10000:
        q = str(item.get("quote", ""))
        raw = f"{v:,.0f}"
        if raw in q or f"{v:.0f}" in q:
            return {**item, "value": round(v / 1000, 3), "quote": q + f" [page prints {raw} in millions]"}
    return item


def ask_free(models, keys, prompt):
    """Try each free key in turn; move to the next when one is out of quota or refused. Never prints a key."""
    last = "no free key set"
    for n, k in enumerate(keys, 1):
        model, text, raw = ask(models, k, prompt, search=False)
        if model:
            return model, text, raw
        last = f"free key {n}: {text[:80]}"
    return None, last, None


def run_direct(ids, key, session, dry, latest=False):
    """Stage 2 (free model, no Search): fetch each saved page ourselves and have the model read the wanted months from it.
    Every figure still passes verify(): official domain, quote on the fetched page, number in the quote, exact period."""
    from gemini_models import models_for
    readers = models_for("reader")
    keys = free_keys()
    if not keys:
        print("direct read: no free key set (GEMINI_API_KEY_FREE_1 / _2); nothing read. The paid key is not used for this step.")
        return 0
    src = load_sources()
    rows, left = [], 0
    for i in ids:
        t = TARGETS[i]
        if latest:                                              # monthly update: only the newest period, and only if we lack it
            lp = months_back(date.today(), t.get("lag", 1))
            want = [lp] if lp not in held_periods(i) else []
        else:
            want = [p for p in backfill_periods(i, date.today()) if p not in held_periods(i)]
        if not want:
            continue
        got = set()
        urls = list(src.get(i, [])) + template_urls(i, want)
        if i == "ca" and latest:
            urls += scan_prids(session, src.get(i, []), dry)
        seen = set(urls)
        queue = list(urls)
        followed = 0
        for url in queue:
            try:
                page = page_text(session, url)
            except Exception as ex:
                page = None; LAST_STATUS[url] = type(ex).__name__
            if not page:
                print(f"  {i}: could not fetch {url} ({LAST_STATUS.get(url, 'no answer')})"); continue
            if followed < FOLLOW_MAX * 3 and url in src.get(i, []):       # an index page: also try its newest release links
                for u in page_links(session, url, LINK_WORDS.get(i))[:FOLLOW_MAX]:
                    if u not in seen:
                        seen.add(u); queue.append(u); followed += 1
            need = [p for p in want if p not in got]
            if not need:
                break
            model, text, raw = ask_free(readers, keys, READ.format(what=t["what"], unit=t["unit"], periods=", ".join(need), text=page[:200000]))
            if not model:
                print(f"  {i}: reader gave no answer ({text[:80]})"); continue
            for item in parse_model_list(text):
                p = str(item.get("period", ""))
                if p not in need or p in got:
                    continue
                item = rescale({**item, "source_url": url}, t)
                ok, checks = verify(item, t, page, None, None, requested=p)
                print(f"  {i} {p}: {item.get('value')}  {'OK' if ok else 'not stored (' + checks[-1] + ')'}")
                if ok:
                    got.add(p)
                    rows.append({"indicator": i, "period": p, "value": item["value"], "unit": t["unit"], "source_url": url, "quote": str(item["quote"])[:400],
                                 "checks": "; ".join(checks), "model": model, "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "parser": PARSER})
        left += len([p for p in want if p not in got])
    if rows and not dry:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        new = not os.path.isfile(OUT)
        with open(OUT, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
    print(f"direct read: stored {len(rows)}, still missing {left} (the search fallback is run with --backfill --search)")
    return 0


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    dry = "--dry" in a
    ids = [x for x in a if x in TARGETS] or list(TARGETS)
    backfill = "--backfill" in a
    key = os.environ.get("GEMINI_API_KEY_DATA", "")
    free_only = "--latest" in a or (backfill and "--search" not in a and "--discover" not in a)
    if free_only:                                              # these modes use only the free keys
        s = requests.Session(); s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"})
        return run_direct(ids, key, s, dry, latest="--latest" in a)
    if not key:
        print("GEMINI_API_KEY_DATA is not set"); return 0
    from gemini_models import models_for, check_models
    models = models_for("extractor")
    try:
        missing = check_models(key)
        print("models missing from the API:", missing if missing is not None else "(could not list)")
    except Exception as e:
        print("model check skipped:", type(e).__name__)
    s = requests.Session(); s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"})
    rows = []
    credit_warned = False
    if "--discover" in a:
        return run_discover(ids, key, models, s, dry)
    if "--latest" in a:                                        # monthly update on the free keys: saved pages, patterns and index links
        return run_direct(ids, key, s, dry, latest=True)
    if backfill and "--search" not in a:                       # default: saved URLs + free reader, no Search
        return run_direct(ids, key, s, dry)
    if backfill:
        return run_backfill(ids, key, models, s, dry)
    for i in ids:
        t = TARGETS[i]
        h = held(i)
        if h and h >= months_back(date.today(), t.get("lag", 1)) and "--force" not in a:
            print(f"{i}: already have {h}, nothing newer expected yet"); continue
        model, text, raw = ask(models, key, PROMPT.format(today=date.today().isoformat(), what=t["what"], unit=t["unit"], expected=months_back(date.today(), t.get("lag", 1)), oldest=months_back(date.today(), t.get("lag", 1) + 1)))
        if not model:
            print(f"{i}: no answer ({text[:200]})")
            if "402" in text[:40] and not credit_warned:
                credit_warned = True
                print("::warning::Gemini paid key (GEMINI_API_KEY_DATA) has no prepaid credit left; the AI reader is off until it is topped up. "
                      "CPI and WPI still update from MoSPI's own data.")
            continue
        item = parse_model_json(text)
        print(f"{i}: model={model} answer={json.dumps(item, ensure_ascii=False)[:420] if item else text[:200]!r}")
        if not item or item.get("value") is None:
            continue
        try:
            page = page_text(s, pib_url(item.get("source_url", ""))) if domain_ok(item.get("source_url", "")) else None
        except Exception as e:
            page = None; print(f"   fetch failed: {type(e).__name__}")
        ok, checks = verify(item, t, page, held(i))
        print(f"   {'ACCEPTED' if ok else 'REJECTED'}: {'; '.join(checks)}")
        if not ok and page and "quote" in checks[-1]:
            k = norm(page).find(f"{float(item['value']):g}")
            print("   page length", len(page), "| number on page:", k >= 0, "| around it:", norm(page)[max(0, k - 150): k + 150] if k >= 0 else norm(page)[:200])
        if ok:
            rows.append({"indicator": i, "period": item["period"], "value": item["value"], "unit": t["unit"], "source_url": item["source_url"],
                         "quote": item["quote"][:400], "checks": "; ".join(checks), "model": model,
                         "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "parser": PARSER})
    if rows and not dry:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        new = not os.path.isfile(OUT)
        with open(OUT, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if new:
                w.writeheader()
            w.writerows(rows)
    print(f"accepted {len(rows)} of {len(ids)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
