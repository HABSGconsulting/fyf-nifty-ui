"""GENERATED into other repos by fyf-main scripts/sync-compliance.mjs. Edit in fyf-main only.

The Python twin of compliance-guard.mjs: checks text against compliance.json for banned phrases, fund-house names,
home-made copies of the fixed blocks, and nuktas. Needs nothing outside the repo it sits in.
"""
import re

NUKTA = re.compile("[\u0915\u0916\u0917\u091c\u092b\u092f]\u093c|[\u0958-\u095b\u095e\u095f]")
_OWN = [
    ("standard_warning_en", re.compile(r"mutual funds? (?:investments? )?(?:are|is) subject to market risks?[^\"'`<\n]{0,90}", re.I)),
    ("standard_warning_hi", re.compile(r"म्यूचुअल फ़?ंड निवेश बाज़?ार[^\"'`<\n।]{0,120}।?")),
    ("past_performance_en", re.compile(r"past (?:performance|return)[^\"'`<\n.]{0,60}(?:sustain|indicat|guarantee)[^\"'`<\n]{0,110}", re.I)),
    ("past_performance_hi", re.compile(r"पिछला प्रदर्शन[^\"'`<\n।]{0,140}।?")),
]


def find_banned(c, text, editorial=False, amc=True):
    """Banned phrases in text. editorial adds the news and article rules, amc the fund-house names."""
    rules = c["banned_rules"]
    for a in rules["allow"]:
        text = re.sub(re.escape(a), " ", text, flags=re.I)
    pats = [(p, g["id"], re.I) for g in rules["groups"] if editorial or g["scope"] != "editorial" for p in g["en"] + g["hi"]]
    if amc:
        names = rules["amc_names"]
        suffix = "|".join(map(re.escape, names["suffixes"]))
        pats += [(rf"\b{re.escape(n)}\b", "amc_names", 0) for n in names["direct"]]
        pats += [(rf"\b{re.escape(n)}\b(?:\s+[A-Z0-9&][\w&-]*){{0,4}}?\s+(?:{suffix})\b", "amc_names", 0) for n in names["with_suffix"]]
    return [f"{group}: {m[0]} | {' '.join(text[max(0, m.start() - 50):m.end() + 40].split())}" for p, group, flags in pats for m in re.finditer(p, text, flags)]


def find_own_copies(c, text):
    """Every place where text starts one of the fixed warnings but does not continue with the master's words."""
    return [f"{key}: {m[0][:160]}" for key, rx in _OWN for m in rx.finditer(text) if not m[0].startswith(c[key])]


def find_nukta(text):
    return [text[max(0, m.start() - 12):m.end() + 12].replace("\n", " ") for m in NUKTA.finditer(text)]
