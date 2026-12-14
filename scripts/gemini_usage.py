#!/usr/bin/env python3
"""Tiny shared ledger of Gemini calls: one CSV row per call (date, script, role, model, key slot, tokens).
Never stores a key or a prompt. Copy this file into any repo to see which script spends how much.
Usage in code: from gemini_usage import log; log("mpc_capture", "reader", model, response_json, slot="free1")"""
import csv, os
from datetime import datetime, timezone

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "usage", "gemini_usage.csv")
FIELDS = ["at_utc", "script", "role", "model", "key_slot", "prompt_tokens", "output_tokens", "ok"]


def log(script, role, model, response=None, slot="", ok=True, path=PATH):
    um = (response or {}).get("usageMetadata") or {}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    new = not os.path.isfile(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(FIELDS)
        w.writerow([datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), script, role, model or "", slot,
                    um.get("promptTokenCount", ""), um.get("candidatesTokenCount", ""), int(bool(ok))])


def summary(path=PATH):
    """{(script, month): [calls, prompt_tokens, output_tokens]}"""
    out = {}
    if not os.path.isfile(path):
        return out
    for r in csv.DictReader(open(path, encoding="utf-8")):
        k = (r["script"], r["at_utc"][:7])
        v = out.setdefault(k, [0, 0, 0])
        v[0] += 1; v[1] += int(r["prompt_tokens"] or 0); v[2] += int(r["output_tokens"] or 0)
    return out


if __name__ == "__main__":
    for (s, m), (n, a, b) in sorted(summary().items()):
        print(f"{m}  {s:24} calls={n:4} prompt_tokens={a:8} output_tokens={b:8}")
