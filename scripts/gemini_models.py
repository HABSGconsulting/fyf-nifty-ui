#!/usr/bin/env python3
"""Pick Gemini models by role from config/gemini_models.json.

    from scripts.gemini_models import models_for
    for model in models_for("extractor"): ...        # ordered: try the first, fall back to the next

Rules: use_paid_key=false (or a role whose key_policy is "free") uses the free list; otherwise the paid list.
A role may carry its own "models": {"free": [...], "paid": [...]} to override the defaults.
If "capabilities" says a model lacks a feature the role needs, that model is skipped; models with no entry are kept.
check_models(api_key) lists what the API really offers, so a wrong model name is caught at start, not mid-run."""
import json, os, sys

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "gemini_models.json")


def load(path=PATH):
    return json.load(open(path, encoding="utf-8"))


def tier_for(role, cfg):
    r = cfg["roles"][role]
    if r.get("paid_only_reason"):                       # e.g. Search grounding: only the paid tier has it
        return "paid"
    return "paid" if cfg.get("use_paid_key") and r.get("key_policy") == "paid" else "free"


def models_for(role, cfg=None, use_paid=None):
    cfg = cfg or load()
    if role not in cfg["roles"]:
        raise KeyError(f"unknown role: {role}")
    r = cfg["roles"][role]
    tier = tier_for(role, {**cfg, "use_paid_key": cfg.get("use_paid_key") if use_paid is None else use_paid})
    names = list((r.get("models") or {}).get(tier) or cfg["default_models"][tier])
    need = set(r.get("needs") or [])
    caps = cfg.get("capabilities") or {}
    return [m for m in names if m not in caps or need <= set(caps[m])]


def check_models(api_key, cfg=None):
    """Return the configured model names the API does not list. Needs network; never prints the key."""
    import requests
    cfg = cfg or load()
    r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", params={"key": api_key, "pageSize": 200}, timeout=30)
    if r.status_code != 200:
        return None
    have = {m["name"].split("/")[-1] for m in r.json().get("models", [])}
    wanted = set(cfg["default_models"]["paid"]) | set(cfg["default_models"]["free"])
    return sorted(wanted - have)


if __name__ == "__main__":
    c = load()
    for role in c["roles"]:
        print(f"{role:11} {tier_for(role, c):5} thinking={c['roles'][role]['thinking']:5} {models_for(role, c)}")
