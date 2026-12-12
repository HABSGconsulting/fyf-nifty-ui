import snapshot_rules
import os
import io
import json
import logging
import argparse
from datetime import datetime, date, timedelta
from typing import Optional

import requests
import yfinance as yf
import pandas as pd

PIPELINE_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(PIPELINE_DIR)
CONFIG_PATH = os.environ.get("FYF_INDEX_CONFIG") or os.path.join(REPO_ROOT, "config", "index_config.json")
SNAPSHOT_DIR = os.environ.get("FYF_SNAPSHOT_DIR") or os.path.join(REPO_ROOT, "data", "snapshots")
os.makedirs(SNAPSHOT_DIR, exist_ok=True)

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_SHORT = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
log = logging.getLogger("backfill_bulk")


def load_config() -> dict:
    if os.path.isfile(CONFIG_PATH):
        with open(CONFIG_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {"ticker": "^NSEI", "stooq_symbol": "^nif", "display_name": "NIFTY 50"}


def _fetch_from_yfinance(ticker_sym: str, start: date, end: date) -> pd.DataFrame:
    end_exclusive = end + timedelta(days=1)
    ticker = yf.Ticker(ticker_sym)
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


def _fetch_from_stooq(stooq_sym: str, start: date, end: date) -> pd.DataFrame:
    if not stooq_sym:
        return pd.DataFrame()
    sym_enc = requests.utils.quote(stooq_sym, safe="")
    url = f"https://stooq.com/q/d/l/?s={sym_enc}&d1={start.strftime('%Y%m%d')}&d2={end.strftime('%Y%m%d')}&i=d"
    log.info("[stooq] Fetching %s bulk CSV: %s to %s", stooq_sym, start, end)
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


def fetch_bulk(cfg: dict, start: date, end: date) -> tuple[pd.DataFrame, str]:
    ticker_sym = cfg.get("ticker", "^NSEI")
    stooq_sym = cfg.get("stooq_symbol", "^nif")
    try:
        log.info("[yfinance] Fetching %s bulk: %s to %s", ticker_sym, start, end)
        df = _fetch_from_yfinance(ticker_sym, start, end)
        if not df.empty:
            log.info("[yfinance] Got %d trading days", len(df))
            return df, "yfinance_bulk"
        log.warning("[yfinance] Returned empty dataframe for %s (%s to %s)", ticker_sym, start, end)
    except Exception as exc:
        log.warning("[yfinance] Bulk fetch failed (%s); falling back to Stooq", exc)

    df_stooq = _fetch_from_stooq(stooq_sym, start, end)
    if not df_stooq.empty:
        log.info("[stooq] Got %d trading days", len(df_stooq))
        return df_stooq, "stooq_bulk"

    log.error("No bulk data returned for %s (%s to %s)", ticker_sym, start, end)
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
        "_final": True,
        "_fetched_at": snapshot_rules.stamp(),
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
    parser = argparse.ArgumentParser(description="Modular bulk-backfill for index snapshots.")
    parser.add_argument("--start", required=True, help="Start date YYYY-MM-DD (inclusive)")
    parser.add_argument("--end", required=True, help="End date YYYY-MM-DD (inclusive)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    cfg = load_config()
    start = datetime.strptime(args.start, "%Y-%m-%d").date()
    end = datetime.strptime(args.end, "%Y-%m-%d").date()
    if start > end:
        log.info("Start date %s is after end date %s; nothing to backfill.", start, end)
        return

    df, source_tag = fetch_bulk(cfg, start, end)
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

    refreshed = 0
    for target_date, row in df.iterrows():
        d = target_date.date() if hasattr(target_date, "date") else target_date
        snap_path = os.path.join(SNAPSHOT_DIR, f"{target_date.strftime('%Y-%m-%d')}.json")
        existing = None
        if os.path.exists(snap_path):
            with open(snap_path, encoding="utf-8") as f:
                existing = json.load(f)
        if not snapshot_rules.needs_write(existing, d):
            if existing:
                prev_close = existing.get("close")
                skipped += 1
            else:
                log.info("Not storing %s: the session is not finished yet (partial bar).", d)
            continue
        write_snapshot(target_date, row, prev_close, source_tag=source_tag, dry_run=args.dry_run)
        if existing:
            refreshed += 1
            if abs(float(existing.get("close") or 0) - float(row["Close"])) > 0.01:
                log.warning("Corrected %s: close %.2f -> %.2f", d, existing.get("close"), float(row["Close"]))
        prev_close = round(float(row["Close"]), 2)
        written += 1

    log.info("Done. Written: %d (of which refreshed: %d)  Skipped: %d", written, refreshed, skipped)


if __name__ == "__main__":
    main()
