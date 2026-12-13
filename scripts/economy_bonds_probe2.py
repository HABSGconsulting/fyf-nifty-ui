#!/usr/bin/env python3
"""RBI NSDP page: which tables carry G-sec yields, and what the linked workbooks hold."""
import io, re, requests
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) FYF-data-check"}
s = requests.Session(); s.headers.update(UA)
h = s.get("https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4", timeout=40).text
txt = re.sub(r"<[^>]+>", " ", h); txt = re.sub(r"\s+", " ", txt)
for m in list(re.finditer(r"(?i)(10[- ]?year|G-?Sec|yield|Treasury Bill|91[- ]day)", txt))[:12]:
    print("TXT:", txt[max(0, m.start() - 80):m.end() + 160])
links = sorted(set(re.findall(r"https://rbidocs\.rbi\.org\.in/[^\"'\s<>]+\.(?:XLSX|xlsx|xls|pdf|PDF)", h)))
print("links:", len(links))
for l in links[:15]:
    print("  ", l)
try:
    import openpyxl
except Exception:
    print("openpyxl missing"); raise SystemExit
for l in [x for x in links if x.lower().endswith("xlsx")][:3]:
    r = s.get(l, timeout=60)
    print("XLSX", l[-60:], r.status_code, len(r.content))
    try:
        wb = openpyxl.load_workbook(io.BytesIO(r.content), data_only=True)
    except Exception as e:
        print("   open failed", type(e).__name__); continue
    for ws in wb.worksheets[:4]:
        print("   sheet", ws.title, ws.max_row, "x", ws.max_column)
        for row in ws.iter_rows(values_only=True):
            line = " | ".join(str(c) for c in row if c is not None)
            if re.search(r"(?i)10[- ]?year|g-?sec|yield|364|182|91[- ]day|treasury", line):
                print("      ", line[:260])
