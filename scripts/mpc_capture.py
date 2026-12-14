#!/usr/bin/env python3
"""Daily job: after each MPC decision, read the RBI documents once, fill the synopsis schema with a free-tier Gemini model,
check it, and store it. Later, add the members' views from the minutes.

Runs every day (the workflow is cheap on non-policy days: nothing is due, so nothing is fetched and no Gemini call is made).
What is due, from config/mpc_calendar.json and data/policy/state.json:
  policy   decision day D .. D+2 (settings.window_days_after_decision), until a synopsis for D exists. The D+1 and D+2 runs are the failsafe
           for a page that is posted late; once the synopsis is stored they do nothing. After D+2 with nothing stored: state 'gave_up' and a warning.
  minutes  minutes_due .. +2, only for a stored synopsis whose minutes are still empty.
Files: data/policy/<D>.json (the synopsis, schema config/mpc_policy.schema.json), data/policy/<D>.md (the same as text),
       data/policy/state.json (attempts and outcomes), data/usage/gemini_usage.csv (one row per Gemini call).
Gemini: role 'reader' (free-tier keys GEMINI_API_KEY_FREE_1 / _2 only; never the paid key). One call per document set, one repair retry.
Usage: python scripts/mpc_capture.py [--today YYYY-MM-DD] [--dry]"""
import hashlib, json, os, re, sys, time
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
import mpc_policy

INDEX_URL = "https://www.rbi.org.in/Scripts/Annualpolicy.aspx"
PRID_URL = "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid="
KINDS = [("resolution", r"resolution of the monetary policy committee"), ("governor_statement", r"governor.{0,3}s statement"),
         ("developmental_policies", r"statement on developmental and regulatory policies"), ("minutes", r"minutes of the monetary policy committee")]
TITLES = {"resolution": "MPC Resolution", "governor_statement": "Governor's Statement", "developmental_policies": "Statement on Developmental and Regulatory Policies", "minutes": "Minutes of the MPC meeting"}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def paths(root=ROOT):
    d = os.path.join(root, "data", "policy")
    return {"dir": d, "state": os.path.join(d, "state.json"), "cal": os.path.join(root, "config", "mpc_calendar.json"),
            "settings": os.path.join(root, "config", "mpc_settings.json"), "usage": os.path.join(root, "data", "usage", "gemini_usage.csv")}


def jload(p, default):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return default


def settings(root=ROOT):
    return {"window_days_after_decision": 2, "minutes_window_days": 2, "publish": "pr", **jload(paths(root)["settings"], {})}


# ---------------- what is due ----------------
def decisions(root=ROOT):
    out = []
    for y in jload(paths(root)["cal"], {"years": []}).get("years", []):
        out += [m for m in y["meetings"]]
    return sorted(out, key=lambda m: m["decision"])


def synopses(root=ROOT):
    d = paths(root)["dir"]
    return {f[:-5]: jload(os.path.join(d, f), None) for f in sorted(os.listdir(d)) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.json", f)} if os.path.isdir(d) else {}


def due(today, root=ROOT):
    """List of (lane, decision_id, last_day_of_window). Pure function of the calendar, the state and the stored files."""
    st, sy, cfg = jload(paths(root)["state"], {}), synopses(root), settings(root)
    newest = max(sy) if sy else ""
    todo = []
    for m in decisions(root):
        D = m["decision"]
        d0 = date.fromisoformat(D)
        last = d0 + timedelta(days=cfg["window_days_after_decision"])
        if D > newest and d0 <= today <= last and not (st.get(D) or {}).get("gave_up"):
            todo.append(("policy", D, last))
    for D, s in sy.items():
        md = (s or {}).get("meeting", {}).get("minutes_due")
        if s and not s.get("minutes") and md and not (st.get(D) or {}).get("minutes_gave_up"):
            a = date.fromisoformat(md)
            if a <= today <= a + timedelta(days=cfg["minutes_window_days"]):
                todo.append(("minutes", D, a + timedelta(days=cfg["minutes_window_days"])))
    return todo


def expired(today, root=ROOT):
    """Policies whose window has closed with nothing stored (and not yet marked), so the job can report them once."""
    st, sy, cfg = jload(paths(root)["state"], {}), synopses(root), settings(root)
    newest = max(sy) if sy else ""
    return [m["decision"] for m in decisions(root) if m["decision"] > newest and date.fromisoformat(m["decision"]) + timedelta(days=cfg["window_days_after_decision"]) < today
            and not (st.get(m["decision"]) or {}).get("gave_up") and (st.get(m["decision"]) or {}).get("attempts")]


# ---------------- finding and fetching the documents ----------------
def classify(text):
    """The kind whose title appears first in the page text (pages start with site menus, so look well beyond the first lines)."""
    t = " ".join(text[:8000].lower().replace("’", "'").split())
    best, at = None, 10 ** 9
    for k, rx in KINDS:
        m = re.search(rx, t)
        if m and m.start() < at:
            best, at = k, m.start()
    return best


def date_words(iso):
    d = date.fromisoformat(iso)
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}", f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def date_forms(iso):
    d = date.fromisoformat(iso)
    return [*date_words(iso), f"{MONTHS[d.month - 1]} {d.day:02d}, {d.year}", f"{d.day:02d} {MONTHS[d.month - 1]} {d.year}", f"{MONTHS[d.month - 1][:3]} {d.day:02d}, {d.year}"]


def mentions_meeting(text, meeting):
    """A document belongs to a meeting when it names the decision day, or the 'start to end' dates of the meeting."""
    t = " ".join(text.replace("’", "'").split())
    s, e = date.fromisoformat(meeting["start"]), date.fromisoformat(meeting["end"])
    forms = [*date_forms(meeting["decision"]), f"{MONTHS[s.month - 1]} {s.day} to {e.day}, {e.year}", f"{MONTHS[s.month - 1]} {s.day}-{e.day}, {e.year}",
             f"{s.day}-{e.day} {MONTHS[s.month - 1]} {e.year}", f"{s.day} to {e.day} {MONTHS[s.month - 1]} {e.year}"]
    return any(f.lower() in t.lower() for f in forms)


def index_candidates(html):
    """prid numbers on the index page, in page order (the titles sit near the links, so context decides the kind later)."""
    out = []
    for m in re.finditer(r"prid=(\d+)", html, re.I):
        if int(m.group(1)) not in out:
            out.append(int(m.group(1)))
    return out


DIAG = []


def diag(msg):
    DIAG.append(msg); print("  discover:", msg)


def discover(meeting, wanted, fetch, root=ROOT, scan=900):
    """Return {kind: (url, text)} for the wanted kinds. `fetch(url)` -> text or None.
    1) prid numbers on the RBI index page; 2) fallback: probe numbers after the newest release we held BEFORE this meeting
    (RBI numbers only go up, about 150 a month), several at a time."""
    found = {}

    def consider(n):
        txt = fetch(PRID_URL + str(n))
        k = classify(txt or "")
        return n, txt, k

    html = fetch(INDEX_URL, raw=True) or ""
    cands = sorted(set(index_candidates(html)), reverse=True)
    diag(f"index page: {len(html)} characters, {len(cands)} release links")
    for n in cands[:40]:
        if len(found) == len(wanted):
            break
        n, txt, k = consider(n)
        if k in wanted and k not in found and mentions_meeting(txt, meeting):
            found[k] = (PRID_URL + str(n), txt)
    if not found:
        before = [s for i, s in synopses(root).items() if i < meeting["decision"]]
        known = [int(m.group(1)) for s in before for src in s["provenance"]["sources"] for m in [re.search(r"prid=(\d+)", src["url"])] if m]
        if known:
            from concurrent.futures import ThreadPoolExecutor
            lo = max(known) + 1
            diag(f"fallback scan of release numbers {lo}..{lo + scan - 1}")
            real, t0 = 0, time.time()
            with ThreadPoolExecutor(8) as ex:
                for start in range(lo, lo + scan, 32):                       # in batches, so a blocked site stops the scan early
                    for n, txt, k in ex.map(consider, range(start, min(start + 32, lo + scan))):
                        real += bool(txt)
                        if k in wanted and k not in found and mentions_meeting(txt, meeting):
                            found[k] = (PRID_URL + str(n), txt)
                    if len(found) == len(wanted) or (start == lo and not real) or time.time() - t0 > 480:
                        break
            diag(f"fallback scan read {real} pages, matched {sorted(found)}" + (" (RBI pages are not reachable from here)" if not real else ""))
        else:
            diag("no earlier policy on file to start the fallback scan from")
    return found


# ---------------- the Gemini step ----------------
RULES = """You are summarising Reserve Bank of India monetary policy documents for an educational website.
Return ONE JSON object: {"policy": <object that follows the schema>, "prev_followup": [{"text": ..., "ref": ...}]} and nothing else.
Rules:
1. Use only the document text supplied. Never add outside facts. If the text does not cover a subject, use prominence "not_discussed" and one honest sentence.
2. Every "quote" must be copied word for word from the text, at most 15 words, or "" if there is none.
3. Describe what the RBI said or published. No forecast, no advice, no judgement words such as bullish, bearish, aggressive, cheap, expensive.
4. "watch": 3 to 6 items. Each starts from a concern the RBI itself raised. "watch_item" names a published series. "when" must use the release dates listed below when one fits.
   Cover at least three different topics. Include the rupee and capital flows ("external"), liquidity, and the rate path ("rates_guidance") whenever the text discusses them, not only inflation and growth.
   "if_it_happens" must begin with "If", be conditional, never use the word "will", and give only general economics or arithmetic from published numbers.
5. "latest_prints" values must be numbers printed in the text. Use null for what the text does not give.
6. "prev_followup": 2 to 4 factual sentences on what the numbers did since the previous policy, comparing against the previous policy's watch items given below. Facts only.
7. Keep the id, meeting dates and provenance fields as given; they are overwritten by the program."""


def build_prompt(schema, meeting, prev, texts, upcoming):
    docs = "\n\n".join(f"=== {TITLES[k]} ({url}) ===\n{t[:90000]}" for k, (url, t) in texts.items())
    return (RULES + "\n\nSCHEMA:\n" + json.dumps(schema) + f"\n\nMEETING: {json.dumps(meeting)}\n\nPREVIOUS POLICY (for the stance, the change and prev_followup):\n" +
            json.dumps({k: prev[k] for k in ("id", "decision", "projections", "latest_prints", "watch")} if prev else None) +
            "\n\nUPCOMING RELEASE DATES:\n" + json.dumps(upcoming) + "\n\nDOCUMENTS:\n" + docs)


def sha(t):
    return hashlib.sha256(re.sub(r"\s+", " ", t).strip().encode("utf-8")).hexdigest()


def trim_quotes(x, n=15):
    """A quote copied from the RBI text is shortened to its first n words (still word for word, so it still checks against the source)."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "quote" and isinstance(v, str) and len(v.split()) > n:
                x[k] = " ".join(v.split()[:n]).rstrip(",;:") + " …"[:0]
            else:
                trim_quotes(v, n)
    elif isinstance(x, list):
        for v in x:
            trim_quotes(v, n)


def prune_quotes(x, source_text):
    """Blank any quote that is not word for word in the RBI text (a quote is optional; the sentence next to it still stands). Returns how many were dropped."""
    dropped = 0
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "quote" and isinstance(v, str) and v and mpc_policy.norm(v) not in mpc_policy.norm(source_text):
                x[k] = ""; dropped += 1
            else:
                dropped += prune_quotes(v, source_text)
    elif isinstance(x, list):
        for v in x:
            dropped += prune_quotes(v, source_text)
    return dropped


def finalise(obj, meeting, nxt, prev, texts, model, today):
    """Overwrite everything the program knows for certain, so the model cannot get it wrong."""
    d = obj["policy"]
    trim_quotes(d)
    d["id"] = meeting["decision"]
    d.setdefault("meeting", {}).update({"start": meeting["start"], "end": meeting["end"], "next_start": nxt["start"] if nxt else d["meeting"].get("next_start"),
                                        "next_end": nxt["end"] if nxt else d["meeting"].get("next_end")})
    d.setdefault("followup", [])
    d["minutes"] = None
    d["provenance"] = {"sources": [{"kind": k, "title": TITLES[k] + ", " + date_words(meeting["decision"])[0], "url": u, "sha256": sha(t), "retrieved_at": today.isoformat()} for k, (u, t) in texts.items()],
                       "method": "gemini", "model": model, "generated_at": today.isoformat(), "quotes_verified": True, "review": "draft"}
    return d


def upcoming_events(root, after, n=8):
    cal = jload(os.path.join(root, "config", "release_calendar.json"), {"events": []})
    return [e for e in sorted(cal["events"], key=lambda e: e["date"]) if e["date"] >= after.isoformat()][:n]


def ask_model(prompt, ex, gm, gu, keys, root):
    model, out, raw = ex.ask_free(gm.models_for("reader"), keys, prompt)
    gu.log("mpc_capture", "reader", model, raw, ok=bool(model), path=paths(root)["usage"])
    return model, out


def run_policy(D, today, fetch, root=ROOT, ask=None, dry=False):
    """Returns (status, message). status: 'stored' | 'waiting' | 'failed'."""
    cal = decisions(root)
    meeting = next(m for m in cal if m["decision"] == D)
    nxt = next((m for m in cal if m["decision"] > D), None)
    sy = synopses(root)
    prev = sy[max(k for k in sy if k < D)] if any(k < D for k in sy) else None
    last_day = date.fromisoformat(D) + timedelta(days=settings(root)["window_days_after_decision"])
    found = discover(meeting, ["resolution", "governor_statement", "developmental_policies"], fetch, root)
    if "resolution" not in found:
        return "waiting", "the resolution is not on the RBI site yet"
    if "governor_statement" not in found and today < last_day:
        return "waiting", "the Governor's statement is not on the RBI site yet (will try again tomorrow)"
    schema = json.load(open(mpc_policy.SCHEMA, encoding="utf-8"))
    prompt = build_prompt(schema, meeting, prev, found, upcoming_events(root, date.fromisoformat(D)))
    source_text = " ".join(t for _, t in found.values())
    if ask is None:
        import economy_extract as ex, gemini_models as gm, gemini_usage as gu
        keys = ex.free_keys()
        if not keys:
            return "failed", "no free Gemini key set (GEMINI_API_KEY_FREE_1 / _2)"
        ask = lambda p: ask_model(p, ex, gm, gu, keys, root)
    import economy_extract as ex
    problems = []
    for attempt in range(2):
        model, out = ask(prompt if not problems else prompt + "\n\nYOUR LAST ANSWER FAILED THESE CHECKS. Fix them and answer again:\n- " + "\n- ".join(problems[:12]))
        obj = ex.parse_model_json(out) if model else None
        if not obj or "policy" not in obj:
            problems = ["the answer was not the requested JSON object"] if model else [str(out)[:120]]
            if not model:
                return "failed", f"Gemini unavailable ({out[:100]}); will try again on the next run"
            continue
        d = finalise(obj, meeting, nxt, prev, found, model, today)
        d["provenance"]["quotes_dropped"] = prune_quotes(d, source_text)
        if d["provenance"]["quotes_dropped"]:
            print(f"  note: {d['provenance']['quotes_dropped']} quote(s) were not word for word in the RBI text and were removed")
        problems = mpc_policy.check(d, prev, source_text)
        fu = obj.get("prev_followup") or []
        bad_fu = [p for p, t in mpc_policy.texts(fu) if mpc_policy.BANNED.search(t) or mpc_policy.NOT_COND.search(t)]
        if bad_fu:
            fu = []
        if not problems:
            if dry:
                print("----- synopsis as it would be stored (markdown) -----\n" + mpc_policy.markdown(d, prev) + "\n-----")
                return "stored", f"dry run: synopsis for {D} passed all checks"
            os.makedirs(paths(root)["dir"], exist_ok=True)
            write_synopsis(d, prev, fu, root)
            return "stored", f"synopsis for {D} stored ({model})"
    return "failed", "checks failed: " + "; ".join(problems[:4])


def write_synopsis(d, prev, followup, root=ROOT):
    p = paths(root)["dir"]
    json.dump(d, open(os.path.join(p, d["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(p, d["id"] + ".md"), "w", encoding="utf-8").write(mpc_policy.markdown(d, prev) + "\n")
    if prev and followup and not prev.get("followup"):
        prev["followup"] = [{"text": f["text"][:300], "ref": f.get("ref", d["id"])[:80]} for f in followup[:4] if f.get("text")]
        json.dump(prev, open(os.path.join(p, prev["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def run_minutes(D, today, fetch, root=ROOT, ask=None, dry=False):
    s = synopses(root)[D]
    meeting = {"start": s["meeting"]["start"], "end": s["meeting"]["end"], "decision": D}
    found = discover(meeting, ["minutes"], fetch, root)
    if "minutes" not in found:
        return "waiting", "the minutes are not on the RBI site yet"
    url, text = found["minutes"]
    prompt = ('Summarise each member\'s statement from these RBI MPC minutes. Reply with ONE JSON object only: {"published": "YYYY-MM-DD", "members": [{"name": ..., "vote": "<their vote on the rate and the stance, in a few words>", "summary": "<one or two plain sentences on what they said about inflation, growth, the external sector or liquidity; max 400 characters; no forecast, no advice>"}]}. '
              "Use only the text.\n\n" + text[:120000])
    if ask is None:
        import economy_extract as ex, gemini_models as gm, gemini_usage as gu
        keys = ex.free_keys()
        if not keys:
            return "failed", "no free Gemini key set"
        ask = lambda p: ask_model(p, ex, gm, gu, keys, root)
    import economy_extract as ex
    model, out = ask(prompt)
    obj = ex.parse_model_json(out) if model else None
    if not obj or not obj.get("members"):
        return "failed", "the minutes could not be read; will try again"
    s["minutes"] = {"published": obj.get("published") or today.isoformat(), "members": [{"name": m["name"], "vote": m.get("vote", ""), "summary": m["summary"][:420]} for m in obj["members"]]}
    s["provenance"]["sources"].append({"kind": "minutes", "title": f"Minutes of the MPC meeting, {date_words(D)[0]}", "url": url, "sha256": sha(text), "retrieved_at": today.isoformat()})
    idx = sorted(synopses(root))
    prev = synopses(root)[idx[idx.index(D) - 1]] if idx.index(D) else None
    problems = mpc_policy.check(s, prev)
    if problems:
        return "failed", "checks failed: " + "; ".join(problems[:3])
    if not dry:
        write_synopsis(s, prev, [], root)
    return "stored", f"minutes added to {D}"


# ---------------- driver ----------------
def make_fetch():
    import requests
    ses = requests.Session()
    ses.headers.update({"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
                        "Accept": "text/html,application/pdf;q=0.9,*/*;q=0.8", "Accept-Language": "en-IN,en;q=0.9"})
    import economy_extract as ex
    seen = {"n": 0}

    def fetch(url, raw=False):
        try:
            if raw:
                r = ses.get(url, timeout=45)
                diag(f"GET {url.split('/')[-1][:40]} -> HTTP {r.status_code}, {len(r.text)} characters")
                return r.text if r.status_code == 200 else None
            txt = ex.page_text(ses, url)
            if txt is None and seen["n"] < 3:
                seen["n"] += 1
                diag(f"{url[-28:]} -> {ex.LAST_STATUS.get(url, 'no answer')}")
            return txt
        except Exception as e:
            if seen["n"] < 3:
                seen["n"] += 1; diag(f"{url[-28:]} -> {type(e).__name__}")
            return None
    return fetch


def main(argv, fetch=None, root=ROOT, ask=None):
    today = date.fromisoformat(argv[argv.index("--today") + 1]) if "--today" in argv else datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=5, minutes=30))).date()
    dry = "--dry" in argv
    if "--rehearse" in argv:                                   # safe live test: run the whole pipeline for a past decision, store nothing
        D = argv[argv.index("--rehearse") + 1]
        if not any(m["decision"] == D for m in decisions(root)):
            print(f"rehearse: {D} is not a decision day in the calendar"); return 1
        fetch = fetch or make_fetch()
        status, msg = run_policy(D, date.fromisoformat(D), fetch, root, ask, True)
        print(f"mpc capture REHEARSAL {D}: {status}: {msg}")
        return 0 if status == "stored" else 1
    st = jload(paths(root)["state"], {})
    orig = json.loads(json.dumps(st))
    changed, lines = False, []
    todo = due(today, root)
    for D in expired(today, root):
        st.setdefault(D, {})["gave_up"] = True
        lines.append(f"::error::No RBI policy synopsis could be stored for {D} within {settings(root)['window_days_after_decision']} days. Check the RBI page and run the workflow by hand.")
        changed = True
    if not todo and not lines:
        print(f"mpc capture {today}: nothing due")
    fetch = fetch or (make_fetch() if todo else None)
    for lane, D, last in todo:
        rec = st.setdefault(D, {})
        key = "attempts" if lane == "policy" else "minutes_attempts"
        rec.setdefault(key, []).append(today.isoformat())
        status, msg = (run_policy if lane == "policy" else run_minutes)(D, today, fetch, root, ask, dry)
        lines.append(f"mpc capture {today}: {lane} {D}: {status}: {msg}")
        if status == "stored" and not dry:
            rec["captured_on" if lane == "policy" else "minutes_captured_on"] = today.isoformat()
            changed = True
        elif today >= last and status != "stored":
            rec["gave_up" if lane == "policy" else "minutes_gave_up"] = True
            lines.append(f"::error::{lane} for {D} not stored by the end of its window: {msg}")
            changed = True
    if not dry and st != orig:                                  # a quiet day must leave no trace in git
        os.makedirs(paths(root)["dir"], exist_ok=True)
        json.dump(st, open(paths(root)["state"], "w", encoding="utf-8"), indent=1)
    print("\n".join(lines))
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        open(out, "a").write(f"changed={'true' if changed else 'false'}\ngave_up={'true' if any(l.startswith('::error::') for l in lines) else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
