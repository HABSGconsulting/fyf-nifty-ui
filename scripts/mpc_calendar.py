#!/usr/bin/env python3
"""MPC meeting calendar for the financial year: config/mpc_calendar.json.

The RBI publishes the year's six meeting dates in one press release (late March, linked from rbi.org.in/Scripts/Annualpolicy.aspx).
This script reads it and writes {fy, source_url, read_on, meetings:[{start, end, decision}]}. When to run it (the workflow decides):
  - every day from 1 to 15 April (the release is out by then),
  - on the 1st of every month (a date can move, and an extra meeting can be added),
  - whenever the file does not cover today's financial year.
Parsing order: (1) the plain-text patterns below, (2) a free-tier Gemini read of the same text, (3) keep the old file and report.
A new file is accepted only if it passes validate(): six meetings, in order, 3 days or fewer long, about two months apart.
The decision day is the last day of each meeting. Usage: python scripts/mpc_calendar.py [--force] [--text file]"""
import json, os, re, sys
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "config", "mpc_calendar.json")
INDEX_URL = "https://www.rbi.org.in/Scripts/Annualpolicy.aspx"
MONTHS = {m: i + 1 for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"])}
MON_RE = "|".join(MONTHS)


def fy_of(d):
    y = d.year if d.month >= 4 else d.year - 1
    return f"{y}-{str(y + 1)[2:]}"


def parse_schedule(text):
    """Dates such as 'April 6 to 8, 2026', 'June 3-5, 2026', 'February 3 to 5, 2027' or 'December 30, 2026 to January 1, 2027'."""
    t = re.sub(r"\s+", " ", text.replace("–", "-").replace("—", "-"))
    found = []
    for m in re.finditer(rf"\b({MON_RE})\s+(\d{{1,2}})\s*(?:to|-)\s*(\d{{1,2}}),?\s+(20\d\d)", t, re.I):
        mo, a, b, y = MONTHS[m.group(1).lower()], int(m.group(2)), int(m.group(3)), int(m.group(4))
        found.append((date(y, mo, a), date(y, mo, b)))
    for m in re.finditer(rf"\b({MON_RE})\s+(\d{{1,2}}),?\s+(20\d\d)\s*(?:to|-)\s*({MON_RE})\s+(\d{{1,2}}),?\s+(20\d\d)", t, re.I):
        found.append((date(int(m.group(3)), MONTHS[m.group(1).lower()], int(m.group(2))), date(int(m.group(6)), MONTHS[m.group(4).lower()], int(m.group(5)))))
    return sorted(set(found))


def validate(meetings, fy=None):
    """Return a list of problems; empty means the calendar can be written."""
    bad = []
    if len(meetings) != 6:
        bad.append(f"expected 6 meetings, found {len(meetings)}")
    for i, (s, e) in enumerate(meetings):
        if not (0 <= (e - s).days <= 3):
            bad.append(f"meeting {i + 1} is {(e - s).days + 1} days long")
        if i and not (40 <= (s - meetings[i - 1][1]).days <= 80):
            bad.append(f"gap before meeting {i + 1} is {(s - meetings[i - 1][1]).days} days")
        if fy and fy_of(e) != fy:
            bad.append(f"meeting {i + 1} ({e}) is outside {fy}")
    return bad


def load(path=PATH):
    try:
        return json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return {"years": []}


def covers(cal, today):
    fy = fy_of(today)
    return any(y["fy"] == fy and len(y["meetings"]) == 6 for y in cal.get("years", []))


def due_to_refresh(cal, today, force=False):
    return force or (today.month == 4 and today.day <= 15) or today.day == 1 or not covers(cal, today)


def save_year(cal, fy, meetings, url, today, path=PATH):
    years = [y for y in cal.get("years", []) if y["fy"] != fy]
    years.append({"fy": fy, "source_url": url, "read_on": today.isoformat(),
                  "meetings": [{"start": s.isoformat(), "end": e.isoformat(), "decision": e.isoformat()} for s, e in meetings]})
    cal = {"note": "Meeting dates from the RBI's own schedule. Read by scripts/mpc_calendar.py; the daily job uses them to know which days to look for a policy.",
           "years": sorted(years, key=lambda y: y["fy"])}
    json.dump(cal, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return cal


def find_schedule_url(session, html):
    """The index page lists the schedule release as 'MPC meeting schedule for 2026-27'; follow its link when it has one."""
    from urllib.parse import urljoin
    for h, label in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.I | re.S):
        txt = re.sub(r"<[^>]+>", " ", label).lower()
        if "schedule" in txt and "monetary policy committee" in txt:
            return urljoin(INDEX_URL, h.strip())
    return None


def gemini_read(text, fy):
    """Fallback: a free-tier model reads the page text and returns the meeting dates; validate() still decides."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import economy_extract as ex, gemini_models, gemini_usage
    keys = ex.free_keys()
    if not keys:
        return []
    prompt = (f"From the text below, list the Monetary Policy Committee meetings of the RBI for financial year {fy}. "
              'Reply with ONE JSON object only: {"meetings": [{"start": "YYYY-MM-DD", "end": "YYYY-MM-DD"}]}. Use only dates printed in the text.\n\n' + text[:20000])
    model, out, raw = ex.ask_free(gemini_models.models_for("reader"), keys, prompt)
    gemini_usage.log("mpc_calendar", "reader", model, raw, ok=bool(model))
    obj = ex.parse_model_json(out) if model else None
    try:
        return sorted((date.fromisoformat(m["start"]), date.fromisoformat(m["end"])) for m in (obj or {}).get("meetings", []))
    except (KeyError, ValueError, TypeError):
        return []


def refresh(today=None, force=False, text=None, path=PATH):
    """Returns (status, message). status: 'written' | 'unchanged' | 'skipped' | 'failed'."""
    today = today or datetime.now(timezone.utc).date()
    cal = load(path)
    if not due_to_refresh(cal, today, force):
        return "skipped", "not due"
    fy = fy_of(today)
    url = INDEX_URL
    if text is None:
        import requests
        s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (compatible; FYF-data/1.0)"
        r = s.get(INDEX_URL, timeout=45)
        if r.status_code != 200:
            return "failed", f"RBI index page returned HTTP {r.status_code}"
        text = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", r.text)
        link = find_schedule_url(s, r.text)
        if link:
            url = link
            try:
                rr = s.get(link, timeout=45)
                if rr.status_code == 200:
                    text += " " + re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", rr.text)
            except Exception:
                pass
    # keep only dates that fall in this financial year (the index page also lists past meetings and minutes)
    lo, hi = date(int(fy[:4]), 4, 1), date(int(fy[:4]) + 1, 3, 31)
    meetings = [m for m in parse_schedule(text) if lo <= m[1] <= hi]
    how = "text patterns"
    if validate(meetings, fy):
        alt = gemini_read(text, fy)
        alt = [m for m in alt if lo <= m[1] <= hi]
        if alt and not validate(alt, fy):
            meetings, how = alt, "free Gemini read"
    problems = validate(meetings, fy)
    if problems:
        return "failed", f"{fy}: could not read a valid schedule ({'; '.join(problems)}). The existing calendar is kept."
    old = next((y for y in cal.get("years", []) if y["fy"] == fy), None)
    new_list = [{"start": s.isoformat(), "end": e.isoformat(), "decision": e.isoformat()} for s, e in meetings]
    if old and old["meetings"] == new_list:
        return "unchanged", f"{fy}: same six meetings ({how})"
    save_year(cal, fy, meetings, url, today, path)
    return "written", f"{fy}: {len(meetings)} meetings written ({how})"


def seed_from_release_calendar():
    """One-off: the dates already copied into config/release_calendar.json, so the file exists before the first live read."""
    return None


if __name__ == "__main__":
    force = "--force" in sys.argv
    text = open(sys.argv[sys.argv.index("--text") + 1], encoding="utf-8").read() if "--text" in sys.argv else None
    st, msg = refresh(force=force, text=text)
    print(f"mpc calendar: {st}: {msg}")
    if st == "failed":
        print(f"::warning::MPC calendar not updated: {msg}")
    sys.exit(0)
