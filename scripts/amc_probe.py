"""Read-only probe of the published fortnightly debt portfolio files. Prints only; stores nothing."""
import io, re, sys
import requests, pandas as pd

BASE = "https://mf.nipponindiaim.com/InvestorServices/FactsheetsDocuments/NIMF-FORTNIGHTLY-PORTFOLIO-{d}.xls"
H = {"User-Agent": "Mozilla/5.0 (compatible; fyf-probe/1.0)"}
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 38)

for d in ("30-Nov-26", "15-Nov-26", "31-Oct-26", "15-Dec-26"):
    url = BASE.format(d=d)
    print("\n=====", d, url)
    try:
        r = requests.get(url, headers=H, timeout=60)
    except Exception as e:
        print("ERROR", type(e).__name__, str(e)[:200]); continue
    print("HTTP", r.status_code, r.headers.get("content-type"), "bytes", len(r.content), "magic", r.content[:8].hex())
    if r.status_code != 200 or d == "15-Dec-26":
        print("(not parsed)", r.text[:150].replace("\n", " ") if r.status_code != 200 else ""); continue
    if d != "30-Nov-26":
        continue
    try:
        xl = pd.ExcelFile(io.BytesIO(r.content))
    except Exception as e:
        print("cannot open as Excel:", type(e).__name__, str(e)[:200]); continue
    print("sheets:", len(xl.sheet_names))
    print(xl.sheet_names)
    for sn in xl.sheet_names[:3]:
        df = xl.parse(sn, header=None)
        print(f"\n--- sheet {sn!r} shape {df.shape}")
        print(df.head(14).to_string())
        print("...")
        print(df.tail(5).to_string())
