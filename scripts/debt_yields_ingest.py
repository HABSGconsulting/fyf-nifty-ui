#!/usr/bin/env python3
"""Validate a raw yield-table extraction and merge it into data/debt/yields.json.

Input  : data/debt/inbox/<file>.json  written by the email worker (worker/debt-email), or by hand:
         {"as_of":"YYYY-MM-DD","rows":[{"label":"Liquid Fund","ytm":7.47,"md":0.13}, ...],
          "target_maturity":[{"kind":"G-Sec index","maturity":"Jun 2036","ytm":7.34,"md":6.59}, ...]}
No image is ever stored in the repository (the source sheet is marked not for distribution).
Rules (all must hold or nothing is written and the exit code is 1):
  * the date is real, not in the future, and not older than the figures already held
  * at least MIN_ROWS of the 15 categories the table covers are found, none twice; every label maps through config/debt_aliases.json
  * yield between 3 and 15 %, duration between 0 and 15 years
  * no category moves more than MAX_JUMP_BP from the held yield, nor MAX_MD_JUMP years in duration, unless --force
  * durations are ordered sensibly: overnight <= liquid <= long duration
Usage: python scripts/debt_yields_ingest.py data/debt/inbox/2026-12-15.json [--force]"""
import json, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YIELDS = os.path.join(ROOT, "data", "debt", "yields.json")
ALIASES = os.path.join(ROOT, "config", "debt_aliases.json")
CATS = os.path.join(ROOT, "config", "debt_categories.json")
MIN_ROWS, MAX_JUMP_BP, MAX_MD_JUMP = 12, 150, 2.0
DROP = {"fund", "nippon", "india", "mutual"}


def norm(label):
    words = re.sub(r"[^a-z ]+", " ", str(label).lower().replace("&", " and ")).split()
    return " ".join(w for w in words if w not in DROP)


def num(v):
    if isinstance(v, bool) or v is None:
        raise ValueError("missing number")
    return float(str(v).replace("%", "").replace(",", "").strip())


def validate(raw, held, today=None, force=False):
    """Return (new_yields_dict, problems). New dict is None when problems is not empty."""
    today = today or date.today()
    problems = []
    aliases = json.load(open(ALIASES, encoding="utf-8"))["aliases"]
    ids = {c["id"] for c in json.load(open(CATS, encoding="utf-8"))["categories"]}
    try:
        as_of = date.fromisoformat(str(raw.get("as_of")))
    except Exception:
        return None, ["the date is missing or not YYYY-MM-DD"]
    if as_of > today:
        problems.append(f"the date {as_of} is in the future")
    if held.get("as_of") and as_of < date.fromisoformat(held["as_of"]):
        problems.append(f"the date {as_of} is older than the figures held ({held['as_of']})")
    cats = {}
    for r in raw.get("rows") or []:
        cid = aliases.get(norm(r.get("label", "")))
        if not cid:
            problems.append(f"unknown row label: {r.get('label')!r} (add it to config/debt_aliases.json)")
            continue
        if cid in cats:
            problems.append(f"{cid} appears twice")
            continue
        try:
            y, d = num(r.get("ytm")), num(r.get("md"))
        except Exception:
            problems.append(f"{cid}: yield or duration is not a number")
            continue
        if not 3 <= y <= 15:
            problems.append(f"{cid}: yield {y} outside 3 to 15")
        if not 0 <= d <= 15:
            problems.append(f"{cid}: duration {d} outside 0 to 15")
        cats[cid] = [round(y, 2), round(d, 2)]
    if len(cats) < MIN_ROWS:
        problems.append(f"only {len(cats)} categories found, need {MIN_ROWS}")
    for cid in cats:
        if cid not in ids:
            problems.append(f"{cid} is not a category")
    if not force:
        for cid, (y, d) in cats.items():
            old = (held.get("categories") or {}).get(cid)
            if old:
                if abs(y - old[0]) * 100 > MAX_JUMP_BP:
                    problems.append(f"{cid}: yield moved {y - old[0]:+.2f} points since {held.get('as_of')}")
                if abs(d - old[1]) > MAX_MD_JUMP:
                    problems.append(f"{cid}: duration moved {d - old[1]:+.2f} years since {held.get('as_of')}")
    if "overnight" in cats and "liquid" in cats and cats["overnight"][1] > cats["liquid"][1] + 0.05:
        problems.append("overnight duration is above liquid duration")
    if "liquid" in cats and "long" in cats and cats["liquid"][1] > cats["long"][1]:
        problems.append("liquid duration is above long duration")
    tm = []
    for t in raw.get("target_maturity") or []:
        try:
            tm.append({"kind": str(t["kind"])[:60], "maturity": str(t["maturity"])[:20], "ytm": round(num(t["ytm"]), 2), "md": round(num(t["md"]), 2)})
        except Exception:
            problems.append(f"bad target maturity row: {t!r}")
    for t in tm:
        if not 3 <= t["ytm"] <= 15 or not 0 <= t["md"] <= 15:
            problems.append(f"target maturity row out of range: {t['maturity']}")
    if problems:
        return None, problems
    out = dict(held)
    out["as_of"] = as_of.isoformat()
    out["categories"] = cats
    if tm:
        out["target_maturity"] = tm
    out["not_in_source"] = sorted(ids - set(cats))
    return out, []


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__); return 2
    force = "--force" in argv
    raw = json.load(open(argv[0], encoding="utf-8"))
    held = json.load(open(YIELDS, encoding="utf-8"))
    new, problems = validate(raw, held, force=force)
    if problems:
        print("NOT stored:"); [print(" -", p) for p in problems]; return 1
    json.dump(new, open(YIELDS, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(YIELDS, "a").write("\n")
    print(f"stored {len(new['categories'])} categories as of {new['as_of']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
