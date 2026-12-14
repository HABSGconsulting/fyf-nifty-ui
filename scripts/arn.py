"""ARN validity date for generated documents (reports, booklets, guides).
Single source of truth: https://fundyourfreedom.in/fyf-ui/compliance.json (fyf-main data/compliance.yaml).
config/arn.json is a local copy kept fresh by scripts/sync_arn.py; used when the live file cannot be reached."""
import json, pathlib, urllib.request

_LOCAL = pathlib.Path(__file__).resolve().parent.parent / "config" / "arn.json"
LIVE = "https://fundyourfreedom.in/fyf-ui/compliance.json"


def _load():
    try:
        with urllib.request.urlopen(LIVE, timeout=6) as r:
            d = json.load(r)
            if d.get("arn_valid_till_en"):
                return d
    except Exception:
        pass
    return json.loads(_LOCAL.read_text(encoding="utf-8"))


_D = _load()
VALID_EN = _D["arn_valid_till_en"]
VALID_HI = _D["arn_valid_till_hi"]
