#!/usr/bin/env python3
"""Print the rows of the RBI NSDP table that holds the FBIL 10-year par yield, with its header."""
import re, requests
s = requests.Session(); s.headers.update({"User-Agent": "Mozilla/5.0 FYF-data-check"})
h = s.get("https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx?param=4", timeout=40).text
tables = re.findall(r"(?is)<table.*?</table>", h)
print("tables:", len(tables))
for i, t in enumerate(tables):
    if "10-Year G-Sec Par Yield" in t:
        for tr in re.findall(r"(?is)<tr.*?</tr>", t):
            cells = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)).replace("&nbsp;", " ").strip() for c in re.findall(r"(?is)<t[dh].*?</t[dh]>", tr)]
            cells = [c for c in cells if c != ""]
            if cells:
                print("ROW", cells)
        break
