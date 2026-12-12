import os
import json
import logging
from datetime import datetime, date, timedelta

import requests

PIPELINE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(PIPELINE_DIR)
CONFIG_PATH = os.environ.get("FYF_INDEX_CONFIG") or os.path.join(REPO_ROOT, "config", "index_config.json")
VALUATION_PATH = os.environ.get("FYF_VALUATION_ARCHIVE") or os.path.join(REPO_ROOT, "data", "valuation_archive.json")

# Clean consolidated earnings baseline starts 2021-04-01 (NSE shifted standalone -> consolidated on 2021-03-31)
CONSOLIDATED_START = "2021-04-01"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("fetch_valuation")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://niftyindices.com/reports/historical-data",
    "Origin": "https://niftyindices.com",
}


def load_config() -> dict:
    if os.path.isfile(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {"display_name": "NIFTY 50"}


def _parse_nse_date(s: str):
    for fmt in ("%d %b %Y", "%d-%b-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(s.strip(), fmt).strftime("%Y-%m-%d")
        except Exception:
            continue
    return None


def _fetch_nse_indices_chunk(index_name: str, start_dt: date, end_dt: date) -> list:
    # Form that works for other open-source clients: host WITHOUT "www", an "indexName" key,
    # and the inner cinfo written as a single-quoted string.
    url = "https://niftyindices.com/Backpage.aspx/getpepbHistoricaldataDBtoString"
    payload = {
        "cinfo": "{'name':'%s','startDate':'%s','endDate':'%s','indexName':'%s'}" % (
            index_name, start_dt.strftime("%d-%b-%Y"), end_dt.strftime("%d-%b-%Y"), index_name)
    }
    sess = requests.Session()
    try:                                   # warm-up visit: the site sets cookies it expects on the data call
        sess.get("https://niftyindices.com/reports/historical-data", headers={"User-Agent": HEADERS["User-Agent"]}, timeout=20)
    except Exception:
        pass
    resp = sess.post(url, json=payload, headers=HEADERS, timeout=30)
    if resp.status_code != 200 or not resp.text.lstrip().startswith("{"):
        raise RuntimeError(f"HTTP {resp.status_code}, body starts: {resp.text[:120]!r}")
    raw = resp.json()
    d_str = raw.get("d")
    if not d_str:
        return []
    rows = json.loads(d_str)
    out = []
    for r in rows:
        dt = _parse_nse_date(str(r.get("DATE") or r.get("Date") or ""))
        if not dt:
            continue
        try:
            pe = float(r.get("pe") or r.get("P/E") or 0)
            pb = float(r.get("pb") or r.get("P/B") or 0)
            dy = float(r.get("divYield") or r.get("Div Yield") or 0)
            if pe > 0:
                out.append([dt, round(pe, 2), round(pb, 2), round(dy, 2)])
        except Exception:
            continue
    return out


def main():
    cfg = load_config()
    index_name = cfg.get("display_name", "NIFTY 50")

    existing = {}
    if os.path.isfile(VALUATION_PATH):
        try:
            arr = json.loads(open(VALUATION_PATH, encoding="utf-8").read())
            for row in arr:
                if isinstance(row, list) and len(row) >= 4 and row[0] >= CONSOLIDATED_START:
                    existing[row[0]] = row
        except Exception as exc:
            log.warning("Could not read existing valuation archive: %s", exc)

    if existing:
        last_dt = datetime.strptime(max(existing.keys()), "%Y-%m-%d").date()
        start_dt = last_dt + timedelta(days=1)
    else:
        start_dt = datetime.strptime(CONSOLIDATED_START, "%Y-%m-%d").date()

    end_dt = date.today()
    if start_dt > end_dt:
        log.info("Valuation archive already up to date (%d rows).", len(existing))
        return

    # Fetch in 1-year chunks to keep NSE Indices requests small
    cur = start_dt
    fetched = 0
    while cur <= end_dt:
        chunk_end = min(end_dt, cur + timedelta(days=364))
        try:
            rows = _fetch_nse_indices_chunk(index_name, cur, chunk_end)
            for row in rows:
                if row[0] >= CONSOLIDATED_START:
                    existing[row[0]] = row
                    fetched += 1
            log.info("[NSE Indices] %s -> %s: %d rows", cur, chunk_end, len(rows))
        except Exception as exc:
            log.warning("[NSE Indices] Chunk %s -> %s skipped (%s)", cur, chunk_end, exc)
            break
        cur = chunk_end + timedelta(days=1)

    if not existing:
        log.warning("No valuation rows available yet; continuing without valuation_archive.json.")
        return

    clean = [existing[k] for k in sorted(existing.keys())]
    os.makedirs(os.path.dirname(VALUATION_PATH), exist_ok=True)
    with open(VALUATION_PATH, "w", encoding="utf-8") as f:
        json.dump(clean, f, separators=(",", ":"))
    log.info("Wrote %s (%d rows, +%d new; %s -> %s)",
             VALUATION_PATH, len(clean), fetched, clean[0][0], clean[-1][0])


if __name__ == "__main__":
    main()
