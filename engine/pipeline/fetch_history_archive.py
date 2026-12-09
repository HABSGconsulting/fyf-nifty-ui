import os
import io
import json
import logging
import argparse
from datetime import datetime, date, timedelta

import requests
import yfinance as yf
import pandas as pd

PIPELINE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(PIPELINE_DIR)
CONFIG_PATH = os.environ.get("FYF_INDEX_CONFIG") or os.path.join(REPO_ROOT, "config", "index_config.json")
ARCHIVE_PATH = os.environ.get("FYF_HISTORY_ARCHIVE") or os.path.join(REPO_ROOT, "data", "history_archive.json")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("fetch_history_archive")


def load_config() -> dict:
    if os.path.isfile(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {"ticker": "^NSEI", "stooq_symbol": "^nif", "history_start": "2007-09-17"}


def fetch_yfinance(ticker_sym: str, start_str: str, end_str: str) -> list:
    log.info("[yfinance] Fetching long history %s: %s -> %s", ticker_sym, start_str, end_str)
    df = yf.Ticker(ticker_sym).history(start=start_str, end=end_str, interval="1d", auto_adjust=True)
    if df is None or df.empty:
        return []
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    closes = df["Close"].dropna()
    rows = []
    for idx, val in closes.items():
        d_str = pd.Timestamp(idx).strftime("%Y-%m-%d")
        rows.append([d_str, round(float(val), 2)])
    return rows


def fetch_stooq(stooq_sym: str, start_str: str, end_str: str) -> list:
    if not stooq_sym:
        return []
    d1 = start_str.replace("-", "")
    d2 = end_str.replace("-", "")
    sym_enc = requests.utils.quote(stooq_sym, safe="")
    url = f"https://stooq.com/q/d/l/?s={sym_enc}&d1={d1}&d2={d2}&i=d"
    log.info("[stooq] Fetching long history %s: %s -> %s", stooq_sym, start_str, end_str)
    resp = requests.get(
        url,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"},
    )
    resp.raise_for_status()
    df = pd.read_csv(io.StringIO(resp.text))
    if df is None or df.empty or "Date" not in df.columns or "Close" not in df.columns:
        return []
    df = df.dropna(subset=["Date", "Close"]).sort_values("Date")
    return [[str(r["Date"])[:10], round(float(r["Close"]), 2)] for _, r in df.iterrows()]


def main():
    parser = argparse.ArgumentParser(description="Fetch one-time 2007-present compact daily close archive.")
    parser.add_argument("--force", action="store_true", help="Re-fetch even if archive already exists")
    args = parser.parse_args()

    if not args.force and os.path.isfile(ARCHIVE_PATH):
        try:
            existing = json.loads(open(ARCHIVE_PATH, encoding="utf-8").read())
            if isinstance(existing, list) and len(existing) >= 1000:
                log.info("Archive already exists with %d sessions (%s -> %s). Skipping.",
                         len(existing), existing[0][0], existing[-1][0])
                return
        except Exception:
            pass

    cfg = load_config()
    start_str = cfg.get("history_start", "2007-09-17")
    end_str = (date.today() + timedelta(days=1)).strftime("%Y-%m-%d")

    rows = []
    try:
        rows = fetch_yfinance(cfg.get("ticker", "^NSEI"), start_str, end_str)
    except Exception as exc:
        log.warning("[yfinance] Long history fetch failed (%s); trying Stooq", exc)

    if len(rows) < 500:
        try:
            rows_stooq = fetch_stooq(cfg.get("stooq_symbol", "^nif"), start_str, end_str)
            if len(rows_stooq) > len(rows):
                rows = rows_stooq
        except Exception as exc:
            log.warning("[stooq] Long history fallback failed: %s", exc)

    if not rows:
        log.error("Could not fetch long history archive from any source.")
        return

    # Deduplicate & sort chronologically
    dedup = {}
    for d_str, c_val in rows:
        if c_val and c_val > 0:
            dedup[d_str] = c_val
    clean_rows = [[k, dedup[k]] for k in sorted(dedup.keys())]

    os.makedirs(os.path.dirname(ARCHIVE_PATH), exist_ok=True)
    with open(ARCHIVE_PATH, "w", encoding="utf-8") as f:
        json.dump(clean_rows, f, separators=(",", ":"))

    log.info("Wrote %s (%d sessions: %s -> %s, %.1f KB)",
             ARCHIVE_PATH, len(clean_rows), clean_rows[0][0], clean_rows[-1][0],
             os.path.getsize(ARCHIVE_PATH) / 1024.0)


if __name__ == "__main__":
    main()
