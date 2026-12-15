"""Read-only probe 2: structure of one fortnightly portfolio workbook. Prints only; stores nothing."""
import io, re, warnings
import requests, pandas as pd
warnings.filterwarnings("ignore")
URL = "https://mf.nipponindiaim.com/InvestorServices/FactsheetsDocuments/NIMF-FORTNIGHTLY-PORTFOLIO-30-Nov-26.xls"
r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; fyf-probe/1.0)"}, timeout=90)
xl = pd.ExcelFile(io.BytesIO(r.content))
idx = xl.parse("Index", header=None)
print("== INDEX (code | scheme name | category sentence)")
for _, row in idx.iterrows():
    code, txt = row[0], str(row[1]).replace("\n", " ")
    name = txt.split("(")[0].strip(); rest = txt[len(name):][:150]
    print(f"{code} | {name} | {rest}")

def cells(df, i):
    return " ; ".join(f"[{j}] {str(v)[:46]}" for j, v in enumerate(df.iloc[i]) if str(v) != "nan")

for sn in ("LF", "CP", "IP", "GL"):
    df = xl.parse(sn, header=None)
    print(f"\n=== sheet {sn} shape {df.shape}")
    for i in range(0, 9): print(f"r{i}:", cells(df, i))
    print("... footer (last 24 rows with content)")
    shown = 0
    for i in range(len(df) - 1, -1, -1):
        c = cells(df, i)
        if c: print(f"r{i}:", c[:330]); shown += 1
        if shown >= 24: break

# any sheet mentioning duration / yield terms anywhere?
print("\n== rows mentioning duration/yield/maturity terms (first sheets)")
for sn in ("LF", "IP", "GL"):
    df = xl.parse(sn, header=None)
    for i in range(len(df)):
        t = " ".join(str(v) for v in df.iloc[i] if str(v) != "nan")
        if re.search(r"macaulay|modified|average maturity|yield|YTM|duration", t, re.I) and len(t) < 300:
            print(sn, i, t[:200])
