#!/usr/bin/env python3
"""Read-only explorer, round 2: prints the text of MoSPI API manuals, the latest AMFI monthly PDF, and RBI table rows."""
import io, re, sys
import requests

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
S = requests.Session(); S.headers.update({"User-Agent": UA, "Accept": "*/*"})


def get(url, **kw):
    try:
        return S.get(url, timeout=40, **kw)
    except Exception as e:
        print(f"  ERR {type(e).__name__}: {str(e)[:120]}"); return None


def pdf_text(content, pages=3):
    from pypdf import PdfReader
    r = PdfReader(io.BytesIO(content))
    return f"[{len(r.pages)} pages]\n" + "\n".join((r.pages[i].extract_text() or "") for i in range(min(pages, len(r.pages))))


def sec(t): print("\n" + "=" * 8, t)


def mospi_manuals():
    sec("MoSPI API manuals")
    for name in ("CPI", "WPI", "IIP", "NAS", "ASI"):
        for host in ("https://api.mospi.gov.in", "https://esankhyiki.mospi.gov.in"):
            u = f"{host}/API/{name}%20API%20User%20Manual.pdf"
            r = get(u)
            print("--", u, "->", r.status_code if r else None, r.headers.get("content-type", "") if r else "")
            if r and r.status_code == 200 and "pdf" in r.headers.get("content-type", "").lower():
                try:
                    print(pdf_text(r.content, 6)[:5000])
                except Exception as e:
                    print("  pdf parse failed", e)
                break
    for u in ("https://api.mospi.gov.in/api/getCPIIndex?Series=Current_series_2012&Year=2026&Format=JSON",
              "https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&series=Current&year=2026&month_code=9",
              "https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2024&series=Current&year=2026"):
        r = get(u); print("--", u, "->", r.status_code if r else None); 
        if r: print("  ", r.text[:600])


def amfi():
    sec("AMFI monthly PDF")
    for ym in ("nov2026", "oct2026", "sep2026"):
        u = f"https://portal.amfiindia.com/spages/am{ym}repo.pdf"
        r = get(u)
        print("--", u, "->", r.status_code if r else None, len(r.content) if r else 0)
        if r and r.status_code == 200 and r.content[:4] == b"%PDF":
            print(pdf_text(r.content, 3)[:6000]); break


def rbi():
    sec("RBI tables")
    for name, u in (("MMO", "https://www.rbi.org.in/Scripts/BS_ViewMMO.aspx"), ("WSS", "https://www.rbi.org.in/Scripts/WSSView.aspx")):
        r = get(u)
        if not r: continue
        print("--", name, r.status_code)
        for i, t in enumerate(re.findall(r"(?is)<table.*?</table>", r.text)[:6]):
            rows = re.findall(r"(?is)<tr.*?</tr>", t)
            print(f"  table {i}: {len(rows)} rows")
            for row in rows[:14]:
                cells = [re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", c)).strip() for c in re.findall(r"(?is)<t[dh].*?</t[dh]>", row)]
                print("   |", " | ".join(cells)[:230])
        links = sorted(set(re.findall(r'href="([^"]+(?:WSS|wss|xlsx?|pdf)[^"]*)"', r.text)))[:12]
        print("  related links:", links)


def ccil_fbil():
    sec("CCIL / FBIL")
    r = get("https://www.ccilindia.com/")
    if r:
        links = [(a, b.strip()) for a, b in re.findall(r'href="([^"]+)"[^>]*>([^<]{0,70})<', r.text) if "combo" not in a]
        print("CCIL links w/ text matching rate|yield|sec:", [(a, b) for a, b in links if re.search(r"yield|sec|rate|curve|bond|price", b, re.I)][:30])
    r = get("https://www.fbil.org.in/")
    if r:
        for s in re.findall(r'<script[^>]+src="([^"]+)"', r.text):
            if s.startswith("http"): continue
            x = get("https://www.fbil.org.in/" + s.lstrip("/"))
            if x:
                found = sorted(set(re.findall(r'["\']([^"\']*(?:wasdm|/api/|getRate|Reference)[^"\']{0,80})["\']', x.text)))[:25]
                print("  ", s, len(x.text), found)


def main():
    for fn in (mospi_manuals, amfi, rbi, ccil_fbil):
        try: fn()
        except Exception as e: print("step failed:", fn.__name__, type(e).__name__, e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
