#!/usr/bin/env python3
import argparse, json, re, sys
from pathlib import Path

DEV_BOUND_L = r"(?<![\u0900-\u097F])"
DEV_BOUND_R = r"(?![\u0900-\u097F])"
MODULE_DIR = Path(__file__).resolve().parent
DEFAULT_REGISTER_PATH = MODULE_DIR / "hindi_register.json"

def load_register(register_path=None):
    p = Path(register_path) if register_path else DEFAULT_REGISTER_PATH
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)

def build_rules(register):
    keep_set = set(register.get("keep_as_is", []))
    multi_keep = sorted([w for w in keep_set if " " in w], key=len, reverse=True)
    rules = []
    for section in ("urdu_to_hindi", "stiff_academic"):
        mapping = register.get(section, {})
        if not isinstance(mapping, dict):
            continue
        for bad_word, good_word in mapping.items():
            clean_bad = str(bad_word).strip("* ").strip()
            if not clean_bad or clean_bad == str(good_word).strip():
                continue
            if not re.search(r"[\u0900-\u097F]", clean_bad) or clean_bad in keep_set:
                continue
            rules.append({"term": clean_bad, "suggestion": str(good_word).strip(), "category": section})
    return rules, multi_keep

def vet_text(text, register=None):
    reg = register if register is not None else load_register()
    rules, multi_keep = build_rules(reg)
    lines = text.splitlines()
    out_lines = []
    in_fm = False
    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if idx == 1 and s == "---":
            in_fm = True; out_lines.append(""); continue
        if in_fm:
            if s == "---": in_fm = False
            out_lines.append(""); continue
        c = re.sub(r"\(https?://[^)]+\)", "", line)
        c = re.sub(r"\(/[^)]+\)", "", c)
        # Mask approved multi-word keep_as_is phrases so their component words are not false-flagged
        for phrase in multi_keep:
            c = c.replace(phrase, " ")
        out_lines.append(c)
    findings = []
    for line_no, line in enumerate(out_lines, 1):
        if not line.strip(): continue
        for r in rules:
            if re.search(DEV_BOUND_L + re.escape(r["term"]) + DEV_BOUND_R, line):
                findings.append({"line": line_no, "term": r["term"], "suggestion": r["suggestion"], "category": r["category"]})
    return findings

def vet_file(filepath, register=None):
    return vet_text(Path(filepath).read_text(encoding="utf-8"), register=register)

def vet_directory(root_dir, register=None, suffix=".hi.md"):
    reg = register if register is not None else load_register()
    res = {}
    for p in sorted(Path(root_dir).rglob(f"*{suffix}")):
        issues = vet_file(p, register=reg)
        if issues: res[str(p)] = issues
    return res

def lookup_finance_term(term_en, register=None):
    reg = register if register is not None else load_register()
    terms = reg.get("finance_terms_hi", {})
    return terms.get(term_en) or next((v for k, v in terms.items() if k.lower() == term_en.lower()), None)

def lookup_context_rule(term_en, register=None):
    reg = register if register is not None else load_register()
    rules = reg.get("context_choice_rules", {})
    return rules.get(term_en) or next((v for k, v in rules.items() if k.lower() == term_en.lower()), None)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pure Hindi Vetting CLI")
    parser.add_argument("target", nargs="?", default=".")
    parser.add_argument("--register", default=str(DEFAULT_REGISTER_PATH))
    parser.add_argument("--suffix", default=".hi.md")
    args = parser.parse_args()
    reg = load_register(args.register)
    t = Path(args.target)
    total = 0
    if t.is_file():
        issues = vet_file(t, reg)
        total = len(issues)
        for it in issues:
            print(f"{t}:{it['line']} [{it['category']}] '{it['term']}' -> '{it['suggestion']}'")
    elif t.is_dir():
        for fp, issues in vet_directory(t, reg, suffix=args.suffix).items():
            total += len(issues)
            for it in issues:
                print(f"{fp}:{it['line']} [{it['category']}] '{it['term']}' -> '{it['suggestion']}'")
    if total:
        print(f"FAILED: {total} issue(s)")
        sys.exit(1)
    print("PASSED: 0 flagged terms")
