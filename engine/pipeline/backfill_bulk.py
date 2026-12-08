import os
import io
import json
import sys
import logging
import argparse
from datetime import datetime, date, timedelta
from typing import Optional

import requests
import yfinance as yf
import pandas as pd

SNAPSHOT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data", "snapshots"
)
os.makedirs(SNAPSHOT_DIR, exist_ok=True)

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_SHORT = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("backfill_bulk")


def _fetch_from_yfinance(start: date, end: date) -> pd.DataFrame:
    end_exclusive = end + timedelta(days=1)
    ticker = yf.Ticker("^NSEI")
    df = ticker.history(
        start=start.strftime("%Y-%m-%d"),
        end=end_exclusive.strftime("%Y-%m-%d"),
        interval="1d",
        auto_adjust=True,
    )
    if df is None or df.empty:
        return pd.DataFrame()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index = pd.to_datetime(df.index).normalize().date
    cols = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in df.columns]
    out = df[cols].copy()
    if "Volume" not in out.columns:
        out["Volume"] = 0
    return out


def _fetch_from_stooq(start: date, end: date) -> pd.DataFrame:
    url = f"https://stooq.com/q/d/l/?s=%5Enif&d1={start.strftime('%Y%m%d')}&d2={end.strftime('%Y%m%d')}&i=d"
    log.info("[stooq] Fetching ^NIF bulk CSV: %s to %s", start, end)
    resp = requests.get(
        url,
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"},
    )
    resp.raise_for_status()
    df = pd.read_csv(io.StringIO(resp.text))
    if df is None or df.empty or "Date" not in df.columns or "Close" not in df.columns:
        return pd.DataFrame()
    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df = df[(df["Date"] >= start) & (df["Date"] <= end)].sort_values("Date")
    df = df.set_index("Date")
    for col in ["Open", "High", "Low", "Close"]:
        if col not in df.columns:
            df[col] = df["Close"]
    if "Volume" not in df.columns:
        df["Volume"] = 0
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce").fillna(0).astype("int64")
    return df[["Open", "High", "Low", "Close", "Volume"]]


def fetch_bulk(start: date, end: date) -> tuple[pd.DataFrame, str]:
    try:
        log.info("[yfinance] Fetching ^NSEI bulk: %s to %s", start, end)
        df = _fetch_from_yfinance(start, end)
        if not df.empty:
            log.info("[yfinance] Got %d trading days", len(df))
            return df, "yfinance_bulk"
        log.warning("[yfinance] Returned empty dataframe for %s to %s", start, end)
    except Exception as exc:
        log.warning("[yfinance] Bulk fetch failed (%s); falling back to Stooq", exc)

    df_stooq = _fetch_from_stooq(start, end)
    if not df_stooq.empty:
        log.info("[stooq] Got %d trading days", len(df_stooq))
        return df_stooq, "stooq_bulk"

    log.error("No bulk data returned for ^NSEI (%s to %s) from yfinance or Stooq", start, end)
    return pd.DataFrame(), "none"


def write_snapshot(
    target_date: date,
    row: pd.Series,
    prev_close: Optional[float],
    source_tag: str,
    dry_run: bool = False,
) -> str:
    date_str = target_date.strftime("%Y-%m-%d")
    weekday_idx = target_date.weekday()
    close = round(float(row["Close"]), 2)
    open_ = round(float(row["Open"]), 2)
    high = round(float(row["High"]), 2)
    low = round(float(row["Low"]), 2)
    volume = int(float(row["Volume"])) if pd.notna(row["Volume"]) else 0

    if prev_close is None:
        direction = "flat"
        pct_change = 0.0
    elif close > prev_close:
        direction = "gain"
        pct_change = round((close - prev_close) / prev_close * 100, 2)
    elif close < prev_close:
        direction = "loss"
        pct_change = round((close - prev_close) / prev_close * 100, 2)
    else:
        direction = "flat"
        pct_change = 0.0

    intraday_range_pts = round(high - low, 2)
    intraday_range_pct = round(
        (intraday_range_pts / prev_close * 100) if prev_close else 0.0, 2
    )

    snapshot = {
        "date": date_str,
        "type": "trading",
        "weekday": DAY_NAMES[weekday_idx],
        "weekday_short": DAY_SHORT[weekday_idx],
        "weekday_index": weekday_idx,
        "open": open_,
        "high": high,
        "low": low,
        "close": close,
        "prev_close": prev_close,
        "volume": volume,
        "pct_change": pct_change,
        "direction": direction,
        "intraday_range_pts": intraday_range_pts,
        "intraday_range_pct": intraday_range_pct,
        "bar_base": round(min(close, prev_close), 2) if prev_close else close,
        "bar_top": round(max(close, prev_close), 2) if prev_close else close,
        "sma_20": None,
        "sma_50": None,
        "sma_200": None,
        "above_sma_200": None,
        "rsi_14": None,
        "significant_move": abs(pct_change) > 1.0,
        "_source": source_tag,
        "_fetched_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S+05:30"),
    }

    path = os.path.join(SNAPSHOT_DIR, f"{date_str}.json")
    if dry_run:
        log.info("[DRY RUN] Would write: %s (close=%.2f, %s)", path, close, direction)
        return path

    with open(path, "w", encoding="utf-8") as f:
        json.dump(snapshot, f, indent=2, ensure_ascii=False)

    log.info("Snapshot written: %s (close=%.2f, %s)", path, close, direction)
    return path


def main():
    parser = argparse.ArgumentParser(
        description="Bulk-backfill NIFTY 50 snapshots with yfinance + Stooq fallback."
    )
    parser.add_argument("--start", required=True, help="Start date YYYY-MM-DD (inclusive)")
    parser.add_argument("--end", required=True, help="End date YYYY-MM-DD (inclusive)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    start = datetime.strptime(args.start, "%Y-%m-%d").date()
    end = datetime.strptime(args.end, "%Y-%m-%d").date()
    if start > end:
        log.info("Start date %s is after end date %s; nothing to backfill.", start, end)
        return

    df, source_tag = fetch_bulk(start, end)
    if df.empty:
        log.warning("Bulk backfill skipped (no rows returned for %s to %s).", start, end)
        return

    written = 0
    skipped = 0
    prev_close: Optional[float] = None

    existing_snaps = sorted(f for f in os.listdir(SNAPSHOT_DIR) if f.endswith(".json"))
    prior = [f for f in existing_snaps if f[:-5] < start.strftime("%Y-%m-%d")]
    if prior:
        try:
            with open(os.path.join(SNAPSHOT_DIR, prior[-1]), encoding="utf-8") as pf:
                prev_close = json.load(pf).get("close")
        except Exception:
            prev_close = None

    for target_date, row in df.iterrows():
        snap_path = os.path.join(SNAPSHOT_DIR, f"{target_date.strftime('%Y-%m-%d')}.json")
        if os.path.exists(snap_path):
            log.info("Already exists, skipping: %s", snap_path)
            with open(snap_path, encoding="utf-8") as f:
                prev_close = json.load(f).get("close")
            skipped += 1
            continue

        write_snapshot(target_date, row, prev_close, source_tag=source_tag, dry_run=args.dry_run)
        prev_close = round(float(row["Close"]), 2)
        written += 1

    log.info("Done. Written: %d  Skipped (already existed): %d", written, skipped)


if __name__ == "__main__":
    main()
