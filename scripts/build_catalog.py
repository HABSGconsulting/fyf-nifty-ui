#!/usr/bin/env python3
"""Write data/catalog.json: one entry per dataset in config/datasets.json, with coverage computed from the files.
Never fetches anything. Missing files are listed as present=false, not hidden."""
import csv, glob, json, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def csv_cover(path, col):
    first = last = None; n = 0
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            d = (r.get(col) or "")[:10]
            if col == "year" and r.get("month"):
                d = f"{r['year']}-{r['month']}"
            if re.match(r"\d{4}(-\d{2}(-\d{2})?)?$", d):
                n += 1; first = d if first is None or d < first else first; last = d if last is None or d > last else last
    return first, last, n


def entry(ds):
    full = os.path.join(ROOT, ds["path"])
    e = {k: v for k, v in ds.items() if k not in ("date_col", "key_is_month")}
    e["present"] = os.path.exists(full)
    if not e["present"]:
        return e
    size = (sum(os.path.getsize(f) for f in glob.glob(full + "/**", recursive=True) if os.path.isfile(f))
            if os.path.isdir(full) else os.path.getsize(full))
    e["bytes"] = size
    try:
        if ds.get("date_col") and full.endswith(".csv"):
            e["first"], e["last"], e["rows"] = csv_cover(full, ds["date_col"])
        elif ds.get("key_is_month"):
            keys = sorted(json.load(open(full, encoding="utf-8")))
            e["first"], e["last"], e["rows"] = keys[0], keys[-1], len(keys)
        elif os.path.isdir(full):
            names = sorted(re.sub(r"\.json$", "", os.path.basename(f)) for f in glob.glob(full + "/*.json") if re.match(r"\d{4}-\d{2}-\d{2}", os.path.basename(f)))
            if names:
                e["first"], e["last"], e["rows"] = names[0], names[-1], len(names)
    except Exception as ex:
        e["coverage_error"] = type(ex).__name__
    return e


def main():
    reg = json.load(open(os.path.join(ROOT, "config", "datasets.json"), encoding="utf-8"))
    out = {"schema_version": reg["schema_version"], "private": True, "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "datasets": [entry(d) for d in reg["datasets"]]}
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, "data", "catalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for d in out["datasets"]:
        print(f"{d['id']:26} {'ok ' if d['present'] else 'MISSING'} {d.get('first','')} → {d.get('last','')} {d.get('rows','')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
