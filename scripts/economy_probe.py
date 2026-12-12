#!/usr/bin/env python3
"""Report which candidate official data sources a GitHub Actions runner can actually reach.

Run it from the 'Economy feed probe' workflow. It changes nothing; it prints (and writes to the job summary)
HTTP status, content type, size and the first characters of each candidate, so the next step is chosen from facts.
"""
import os, sys, time

CANDIDATES = [
    ("MoSPI home", "https://www.mospi.gov.in/"),
    ("MoSPI CPI portal", "https://cpi.mospi.gov.in/"),
    ("DPIIT / OEA (WPI)", "https://eaindustry.nic.in/"),
    ("RBI home", "https://www.rbi.org.in/"),
    ("RBI DBIE data portal", "https://data.rbi.org.in/"),
    ("RBI press releases", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx"),
    ("PIB (GST, GDP releases)", "https://pib.gov.in/"),
    ("AMFI home", "https://www.amfiindia.com/"),
    ("AMFI monthly data page", "https://www.amfiindia.com/research-information/amfi-monthly"),
    ("CCIL", "https://www.ccilindia.com/"),
    ("FBIL", "https://www.fbil.org.in/"),
    ("NSDL", "https://nsdl.co.in/"),
    ("CDSL", "https://www.cdslindia.com/"),
    ("FRED: India CPI (OECD)", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=INDCPIALLMINMEI"),
    ("FRED: India 10Y yield (OECD)", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=INDIRLTLT01STM"),
    ("World Bank: India GDP growth", "https://api.worldbank.org/v2/country/IND/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=5"),
    ("World Bank: India CPI inflation", "https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL.ZG?format=json&per_page=5"),
    ("data.gov.in", "https://data.gov.in/"),
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def probe(session, name, url):
    t = time.time()
    try:
        r = session.get(url, timeout=25)
        body = r.text[:90].replace("\n", " ").replace("|", "/")
        return (name, url, r.status_code, r.headers.get("content-type", "")[:40], len(r.content), round(time.time() - t, 1), body)
    except Exception as e:
        return (name, url, "ERR", type(e).__name__, 0, round(time.time() - t, 1), str(e)[:90].replace("|", "/"))


def main():
    import requests
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept": "*/*", "Accept-Language": "en-US,en;q=0.9"})
    rows = [probe(s, n, u) for n, u in CANDIDATES]
    lines = ["| Source | Status | Type | Bytes | Secs | Starts with |", "|---|---|---|---|---|---|"]
    for n, u, st, ct, ln, sec, body in rows:
        lines.append(f"| {n} | {st} | {ct} | {ln} | {sec} | `{body}` |")
    out = "\n".join(lines)
    print(out)
    summ = os.environ.get("GITHUB_STEP_SUMMARY")
    if summ:
        open(summ, "a", encoding="utf-8").write("### Economy feed probe\n" + out + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
