"""Read-only probe: where can FII/DII daily cash-market flows be fetched without a login? Prints status and the start of each answer."""
import requests

H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"}
s = requests.Session(); s.headers.update(H)
try:
    r = s.get("https://www.nseindia.com/reports/fii-dii", timeout=30); print("nse page", r.status_code, len(r.text))
except Exception as e:
    print("nse page error", type(e).__name__)
for name, u, extra in [
    ("nse fiidii api", "https://www.nseindia.com/api/fiidiiTradeReact", {"Referer": "https://www.nseindia.com/reports/fii-dii", "Accept": "application/json"}),
    ("nsdl fpi latest", "https://www.fpi.nsdl.co.in/web/Reports/Latest.aspx", {}),
    ("nsdl fpi daily", "https://www.fpi.nsdl.co.in/web/Reports/ReportDetail.aspx?RptDate=11-Dec-2026&RptType=1", {}),
    ("sebi fpi", "https://www.sebi.gov.in/sebiweb/other/OtherAction.do?doFpi=yes&type=1", {}),
    ("niftyindices", "https://www.niftyindices.com/", {}),
]:
    try:
        r = s.get(u, headers=extra, timeout=40)
        print(f"{name}: {r.status_code} {r.headers.get('content-type','')[:40]} len={len(r.text)} | {r.text[:300].replace(chr(10),' ')}")
    except Exception as e:
        print(f"{name}: error {type(e).__name__}")
