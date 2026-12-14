"""Refresh config/arn.json from the live compliance file. Safe to fail (keeps the old copy)."""
import json, pathlib, urllib.request
p = pathlib.Path(__file__).resolve().parent.parent / "config" / "arn.json"
try:
    with urllib.request.urlopen("https://fundyourfreedom.in/fyf-ui/compliance.json", timeout=10) as r:
        d = json.load(r)
    cur = json.loads(p.read_text(encoding="utf-8"))
    for k in ("arn_valid_till_en", "arn_valid_till_hi"):
        if d.get(k): cur[k] = d[k]
    p.write_text(json.dumps(cur, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("arn.json:", cur["arn_valid_till_en"])
except Exception as e:
    print("sync_arn skipped:", e)
