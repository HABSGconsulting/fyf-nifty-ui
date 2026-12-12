#!/usr/bin/env python3
"""
futures_backfill.py — Resumable historical backfill (default 3 years / ~750 trading days)
for NIFTY Index Futures using NSE UDiFF and legacy F&O bhavcopies, throttled to <= 3 req/s.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
from datetime import date, timedelta
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from futures_fetch import (
    LEGACY_URL_TPL,
    MONTH_UPPER,
    UDIFF_URL_TPL,
    download_zip_bytes,
    extract_first_csv,
    load_raw_csv,
    load_spot_archive,
    parse_legacy_csv,
    parse_udiff_csv,
    upsert_raw_rows,
)
from futures_metrics import compute_all_series, load_repo_history, write_outputs
from futures_validate import is_trading_day, load_holidays, validate_daily_rows

# Approximate UDiFF cutover date (falls back automatically between UDiFF and legacy)
UDIFF_CUTOVER = date(2024, 7, 8)


def backfill_range(start_date: date, end_date: date, spot_csv: Path | None = None, force: bool = False) -> None:
    settings = json.loads((ROOT_DIR / "config/futures_settings.json").read_text(encoding="utf-8"))
    holidays = load_holidays(ROOT_DIR / "config/nse_holidays.csv")
    repo_rows = load_repo_history(ROOT_DIR / "config/repo_rate_history.csv")
    out_dir = ROOT_DIR / "data/futures"
    raw_fp = out_dir / "raw_nifty_futures.csv"

    min_interval = 1.0 / max(0.5, float(settings.get("rate_limit_rps", 3.0)))
    spot_map = load_spot_archive(spot_csv)
    existing = load_raw_csv(raw_fp)
    done_dates = {r["trade_date"] for r in existing}

    cur = start_date
    ingested, skipped, failed = 0, 0, 0
    while cur <= end_date:
        if not is_trading_day(cur, holidays):
            cur += timedelta(days=1)
            continue
        iso = cur.isoformat()
        if not force and iso in done_dates:
            skipped += 1
            cur += timedelta(days=1)
            continue

        t0 = time.monotonic()
        try:
            use_udiff = cur >= UDIFF_CUTOVER
            zbytes, src_name, used_format = None, "", ""
            urls = (
                [("udiff", UDIFF_URL_TPL.format(ymd=cur.strftime("%Y%m%d"))),
                 ("legacy", LEGACY_URL_TPL.format(yyyy=cur.year, MON=MONTH_UPPER[cur.month], dd=f"{cur.day:02d}"))]
                if use_udiff else
                [("legacy", LEGACY_URL_TPL.format(yyyy=cur.year, MON=MONTH_UPPER[cur.month], dd=f"{cur.day:02d}")),
                 ("udiff", UDIFF_URL_TPL.format(ymd=cur.strftime("%Y%m%d")))]
            )
            for fmt, url in urls:
                try:
                    zbytes = download_zip_bytes(url, settings["user_agent"], max_retries=2)
                    src_name = url.rsplit("/", 1)[-1]
                    used_format = fmt
                    break
                except urllib.error.HTTPError as he:
                    if he.code == 404:
                        continue
                    raise

            if zbytes is None:
                print(f"[MISS 404] {iso} (possible unscheduled holiday)", flush=True)
                cur += timedelta(days=1)
                continue

            sha1 = hashlib.sha1(zbytes).hexdigest()
            _, csv_text = extract_first_csv(zbytes)
            spot_ovr = spot_map.get(iso)

            if used_format == "udiff":
                day_rows, und_price = parse_udiff_csv(
                    csv_text, cur, src_name, sha1,
                    spot_override=spot_ovr,
                    spot_source="Existing Nifty Archive" if spot_ovr else "NSE Bhavcopy Underlying",
                )
            else:
                if spot_ovr is None:
                    raise ValueError(f"Legacy file for {iso} requires --spot-csv for spot_close")
                day_rows, und_price = parse_legacy_csv(csv_text, cur, src_name, sha1, spot_override=spot_ovr)

            errs, warns = validate_daily_rows(cur, day_rows, holidays, settings, file_underlying_price=und_price)
            for w in warns:
                print(f"  [WARN] {w}", flush=True)
            if errs:
                raise ValueError("; ".join(errs))

            existing = upsert_raw_rows(raw_fp, existing, day_rows)
            done_dates.add(iso)
            ingested += 1
            if ingested % 25 == 0:
                print(f"[PROGRESS] {iso} | ingested={ingested} skipped={skipped} failed={failed}", flush=True)
        except Exception as exc:
            failed += 1
            print(f"[WARN] {iso} failed: {exc}", flush=True)

        elapsed = time.monotonic() - t0
        if elapsed < min_interval:
            time.sleep(min_interval - elapsed)
        cur += timedelta(days=1)

    if existing:
        derived, latest, history, lifecycle = compute_all_series(existing, repo_rows, settings, stale=False)
        write_outputs(out_dir, derived, latest, history, lifecycle)
    print(f"[BACKFILL COMPLETE] ingested={ingested}, skipped={skipped}, failed={failed}, total_rows={len(existing)}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Backfill 3 years of NIFTY Index Futures EOD data")
    ap.add_argument("--start", required=True, help="Start date YYYY-MM-DD (e.g. 2023-12-11)")
    ap.add_argument("--end", required=True, help="End date YYYY-MM-DD (e.g. 2026-12-10)")
    ap.add_argument("--spot-csv", default="", help="Path to existing Nifty spot CSV archive")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    backfill_range(
        date.fromisoformat(args.start),
        date.fromisoformat(args.end),
        spot_csv=Path(args.spot_csv) if args.spot_csv else None,
        force=args.force,
    )


if __name__ == "__main__":
    main()
