#!/usr/bin/env python3
"""
futures_fetch.py — Daily NSE F&O Bhavcopy fetcher for NIFTY Index Futures.
Supports UDiFF format (primary) and legacy format (backfill/fallback), enforces
schema-drift validation, preserves last-known-good outputs on failure, and is idempotent.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import time
import urllib.error
import urllib.request
import zipfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from futures_metrics import compute_all_series, load_repo_history, write_outputs
from futures_validate import (
    SchemaDriftError,
    check_repo_staleness,
    check_schema_legacy,
    check_schema_udiff,
    is_trading_day,
    load_holidays,
    validate_daily_rows,
)

RAW_FIELDNAMES = [
    "trade_date", "expiry_date", "rank", "settle_price", "close_price",
    "open_interest", "volume", "lot_size", "spot_close", "spot_source",
    "source_file", "source_sha1", "ingested_at_utc",
]

UDIFF_URL_TPL = "https://nsearchives.nseindia.com/content/fo/BhavCopy_NSE_FO_0_0_0_{ymd}_F_0000.csv.zip"
LEGACY_URL_TPL = "https://nsearchives.nseindia.com/content/historical/DERIVATIVES/{yyyy}/{MON}/fo{dd}{MON}{yyyy}bhav.csv.zip"
LEGACY_URL_ALT_TPL = "https://archives.nseindia.com/content/historical/DERIVATIVES/{yyyy}/{MON}/fo{dd}{MON}{yyyy}bhav.csv.zip"
MONTH_UPPER = ("", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")


def _parse_date_flexible(raw: str) -> date:
    s = str(raw or "").strip()
    for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d-%B-%Y", "%Y%m%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognised date format: {raw!r}")


def parse_udiff_csv(csv_text: str, trade_date: date, source_file: str, sha1: str, spot_override: float | None = None, spot_source: str = "NSE Bhavcopy Underlying") -> tuple[list[dict], float | None]:
    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        raise SchemaDriftError("Empty UDiFF CSV file")
    check_schema_udiff(reader.fieldnames)

    rows = []
    underlying_seen = None
    now_utc = datetime.now(timezone.utc).isoformat(timespec="seconds")

    for r in reader:
        inst = (r.get("FinInstrmTp") or "").strip().upper()
        sym = (r.get("TckrSymb") or "").strip().upper()
        if inst != "IDF" or sym != "NIFTY":
            continue
        exp_d = _parse_date_flexible(r["XpryDt"])
        und = float(r["UndrlygPric"]) if (r.get("UndrlygPric") or "").strip() else None
        if und is not None:
            underlying_seen = und
        spot_val = spot_override if spot_override is not None else (und or 0.0)
        rows.append({
            "trade_date": trade_date.isoformat(),
            "expiry_date": exp_d.isoformat(),
            "rank": 0,
            "settle_price": f"{float(r['SttlmPric']):.2f}",
            "close_price": f"{float(r['ClsPric']):.2f}",
            "open_interest": int(float(r["OpnIntrst"])),
            "volume": int(float(r["TtlTradgVol"])),
            "lot_size": int(float(r["NewBrdLotQty"])),
            "spot_close": f"{float(spot_val):.2f}",
            "spot_source": spot_source,
            "source_file": source_file,
            "source_sha1": sha1,
            "ingested_at_utc": now_utc,
        })

    rows.sort(key=lambda x: x["expiry_date"])
    for idx, row in enumerate(rows, start=1):
        row["rank"] = idx
    return rows, underlying_seen


def parse_legacy_csv(csv_text: str, trade_date: date, source_file: str, sha1: str, spot_override: float, spot_source: str = "Existing Nifty Archive", default_lot_size: int = 0) -> tuple[list[dict], None]:  # lot 0 = unknown (legacy files have no lot column)
    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        raise SchemaDriftError("Empty legacy CSV file")
    check_schema_legacy(reader.fieldnames)

    rows = []
    now_utc = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for r in reader:
        inst = (r.get("INSTRUMENT") or "").strip().upper()
        sym = (r.get("SYMBOL") or "").strip().upper()
        if inst != "FUTIDX" or sym != "NIFTY":
            continue
        exp_d = _parse_date_flexible(r["EXPIRY_DT"])
        rows.append({
            "trade_date": trade_date.isoformat(),
            "expiry_date": exp_d.isoformat(),
            "rank": 0,
            "settle_price": f"{float(r['SETTLE_PR']):.2f}",
            "close_price": f"{float(r['CLOSE']):.2f}",
            "open_interest": int(float(r["OPEN_INT"])),
            "volume": int(float(r["CONTRACTS"])),
            "lot_size": int(default_lot_size),
            "spot_close": f"{float(spot_override):.2f}",
            "spot_source": spot_source,
            "source_file": source_file,
            "source_sha1": sha1,
            "ingested_at_utc": now_utc,
        })

    rows.sort(key=lambda x: x["expiry_date"])
    for idx, row in enumerate(rows, start=1):
        row["rank"] = idx
    return rows, None


_BROWSER_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/zip,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate",
    "Referer": "https://www.nseindia.com/all-reports-derivatives",
    "Connection": "keep-alive",
}

_HTTP_SESSION = None


def _get_http_session():
    global _HTTP_SESSION
    if _HTTP_SESSION is not None:
        return _HTTP_SESSION
    try:
        import requests
        s = requests.Session()
        s.headers.update(_BROWSER_HEADERS)
        try:
            s.get("https://www.nseindia.com/", timeout=15)
        except Exception:
            pass
        _HTTP_SESSION = ("requests", s)
    except ImportError:
        import http.cookiejar
        cj = http.cookiejar.CookieJar()
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
        opener.addheaders = list(_BROWSER_HEADERS.items())
        try:
            opener.open("https://www.nseindia.com/", timeout=15).read()
        except Exception:
            pass
        _HTTP_SESSION = ("urllib", opener)
    return _HTTP_SESSION


def download_zip_bytes(url: str, user_agent: str = "", max_retries: int = 3) -> bytes:
    """Downloads NSE archive zip using a persistent browser-header session (avoids Akamai WinError 10054 resets)."""
    kind, client = _get_http_session()
    last_err: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            if kind == "requests":
                resp = client.get(url, timeout=30)
                if resp.status_code == 404:
                    raise urllib.error.HTTPError(url, 404, "Not Found", resp.headers, None)
                if resp.status_code in (401, 403):
                    # Refresh NSE session cookies once on WAF challenge
                    try:
                        client.get("https://www.nseindia.com/", timeout=15)
                    except Exception:
                        pass
                    raise RuntimeError(f"HTTP {resp.status_code} from NSE")
                resp.raise_for_status()
                return resp.content
            else:
                with client.open(url, timeout=30) as resp:
                    return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                raise
            last_err = exc
            time.sleep(min(15, 2 ** attempt))
        except Exception as exc:
            last_err = exc
            time.sleep(min(15, 2 ** attempt))
    raise RuntimeError(f"Failed to download {url}: {last_err}")


def extract_first_csv(zip_bytes: bytes) -> tuple[str, str]:
    if zip_bytes[:2] != b"PK":
        head = zip_bytes[:80].decode("utf-8", errors="replace").replace("\n", " ")
        raise RuntimeError(f"NSE response is not a zip file (WAF/HTML page?): {head!r}")
    with zipfile.ZipFile(io.BytesIO(zip_bytes), "r") as zf:
        csv_names = [n for n in zf.namelist() if n.lower().endswith(".csv")]
        if not csv_names:
            raise SchemaDriftError("No CSV inside NSE zip archive")
        name = csv_names[0]
        return name, zf.read(name).decode("utf-8-sig", errors="replace")


def load_raw_csv(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def upsert_raw_rows(path: Path, existing: list[dict], new_rows: list[dict]) -> list[dict]:
    """Idempotent upsert keyed by (trade_date, expiry_date)."""
    by_key = {(r["trade_date"], r["expiry_date"]): r for r in existing}
    for r in new_rows:
        by_key[(r["trade_date"], r["expiry_date"])] = r
    merged = sorted(by_key.values(), key=lambda r: (r["trade_date"], r["expiry_date"]))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=RAW_FIELDNAMES)
        w.writeheader()
        for row in merged:
            w.writerow({k: row.get(k, "") for k in RAW_FIELDNAMES})
    return merged


def load_spot_archive(spot_csv: Path | None) -> dict[str, float]:
    out: dict[str, float] = {}
    if not spot_csv or not spot_csv.is_file():
        return out
    with spot_csv.open("r", encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            d_raw = (r.get("date") or r.get("trade_date") or r.get("Date") or "").strip()
            c_raw = (r.get("close") or r.get("spot_close") or r.get("Close") or "").strip()
            if d_raw and c_raw:
                try:
                    out[_parse_date_flexible(d_raw).isoformat()] = float(c_raw.replace(",", ""))
                except Exception:
                    continue
    return out


def mark_latest_stale(out_dir: Path, status_path: Path, reason: str) -> None:
    """Preserves last-known-good latest.json while activating the stale banner."""
    out_dir.mkdir(parents=True, exist_ok=True)  # first-ever run may fail before the folder exists
    latest_fp = out_dir / "latest.json"
    if latest_fp.is_file():
        data = json.loads(latest_fp.read_text(encoding="utf-8"))
        data["stale"] = True
        td_h = data.get("trade_date_human") or data.get("trade_date", "")
        data.setdefault("wording", {})["stale_banner"] = (
            f"Futures data not updated since {td_h}. NSE’s end-of-day file had not been published or could not be read; showing the last verified values."
        )
        latest_fp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    st = json.loads(status_path.read_text(encoding="utf-8")) if status_path.is_file() else {}
    st["consecutive_failures"] = int(st.get("consecutive_failures", 0)) + 1
    st["last_error"] = reason
    st["last_attempt_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    status_path.write_text(json.dumps(st, indent=2) + "\n", encoding="utf-8", newline="\n")


def ingest_single_date(
    td: date,
    root: Path,
    spot_map: dict[str, float],
    local_zip: Path | None = None,
    force: bool = False,
    final_attempt: bool = True,
) -> bool:
    settings = json.loads((root / "config/futures_settings.json").read_text(encoding="utf-8"))
    holidays = load_holidays(root / "config/nse_holidays.csv")
    repo_rows = load_repo_history(root / "config/repo_rate_history.csv")
    out_dir = root / "data/futures"
    raw_fp = out_dir / "raw_nifty_futures.csv"
    status_fp = out_dir / "status.json"

    if not is_trading_day(td, holidays) and not local_zip:
        print(f"[HOLIDAY/WEEKEND] {td} is not an NSE trading day. Exiting cleanly.", flush=True)
        return False

    existing = load_raw_csv(raw_fp)
    if not force and any(r["trade_date"] == td.isoformat() for r in existing):
        print(f"[ALREADY INGESTED] {td} already exists in {raw_fp.name}. Exiting cleanly.", flush=True)
        return False

    # Staleness is measured from the last time the table was checked against RBI, not from the
    # last rate change (the repo rate can stay unchanged for over a year).
    verified_raw = str(settings.get("repo_verified_as_of") or "").strip()
    verified = date.fromisoformat(verified_raw) if verified_raw else repo_rows[-1]["effective_date"]
    repo_warn = check_repo_staleness(verified, td, int(settings.get("repo_staleness_days", 100)))
    if repo_warn:
        print(f"[ALERT] {repo_warn}", flush=True)

    try:
        if local_zip:
            zbytes = local_zip.read_bytes()
            src_name = local_zip.name
        else:
            url = UDIFF_URL_TPL.format(ymd=td.strftime("%Y%m%d"))
            try:
                zbytes = download_zip_bytes(url, settings["user_agent"])
            except urllib.error.HTTPError as he:
                if he.code == 404 and not final_attempt:
                    print(f"[NOT PUBLISHED YET] {td}: NSE file returned 404; a later run will retry.", flush=True)
                    return False
                raise
            src_name = url.rsplit("/", 1)[-1]

        sha1 = hashlib.sha1(zbytes).hexdigest()
        _, csv_text = extract_first_csv(zbytes)
        spot_ovr = spot_map.get(td.isoformat())
        spot_src = "Existing Nifty Archive" if spot_ovr is not None else "NSE Bhavcopy Underlying"
        day_rows, und_price = parse_udiff_csv(csv_text, td, src_name, sha1, spot_override=spot_ovr, spot_source=spot_src)

        prev_rows = [r for r in existing if r["trade_date"] < td.isoformat()]
        prev_spot = float(prev_rows[-1]["spot_close"]) if prev_rows else None
        prev_lot = int(float(prev_rows[-1]["lot_size"])) if prev_rows else None

        errs, warns = validate_daily_rows(
            td, day_rows, holidays, settings,
            prev_spot=prev_spot, prev_lot_size=prev_lot, file_underlying_price=und_price,
        )
        for w in warns:
            print(f"[WARN] {w}", flush=True)
        if errs:
            raise ValueError("; ".join(errs))

        merged = upsert_raw_rows(raw_fp, existing, day_rows)
        derived, latest, history, lifecycle = compute_all_series(merged, repo_rows, settings, stale=False)
        write_outputs(out_dir, derived, latest, history, lifecycle)

        status_fp.write_text(json.dumps({
            "consecutive_failures": 0,
            "last_success_date": td.isoformat(),
            "last_error": "",
            "repo_staleness_warning": repo_warn or "",
            "last_attempt_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"[OK] Ingested {td} ({len(day_rows)} contracts). Headline: {latest['headline_month']} {latest['headline_ann_basis']}% p.a.", flush=True)
        return True
    except Exception as exc:
        print(f"[FAIL] {td}: {exc}", file=sys.stderr, flush=True)
        mark_latest_stale(out_dir, status_fp, str(exc))
        raise


def trading_days_between(start_excl: date, end_incl: date, holidays: set[date]) -> list[date]:
    out, cur = [], start_excl + timedelta(days=1)
    while cur <= end_incl:
        if is_trading_day(cur, holidays):
            out.append(cur)
        cur += timedelta(days=1)
    return out


def _load_ledger(fp: Path) -> dict:
    if fp.is_file():
        try:
            return json.loads(fp.read_text(encoding="utf-8")).get("dates", {})
        except Exception:
            return {}
    return {}


def ingest_missing(
    until: date,
    root: Path,
    spot_map: dict[str, float] | None = None,
    final_attempt: bool = False,
    max_days: int | None = None,
) -> dict:
    """Self-healing catch-up: fetch every trading day after the last stored date, up to `until`.

    - State is read from the data itself (last stored trade_date), so a skipped run needs no special handling.
    - A past day whose file returns 404 is recorded in data/futures/missing_dates.json (probable unlisted holiday)
      and is not retried; it is surfaced by data_health.py. Today's 404 is quiet unless `final_attempt`.
    - At most `max_days` days are fetched per run (oldest first); a bigger gap is left for the backfill workflow.
    """
    spot_map = spot_map or {}
    settings = json.loads((root / "config/futures_settings.json").read_text(encoding="utf-8"))
    holidays = load_holidays(root / "config/nse_holidays.csv")
    out_dir = root / "data/futures"
    ledger_fp = out_dir / "missing_dates.json"
    cap = int(max_days if max_days is not None else settings.get("max_catchup_days", 30))

    existing = load_raw_csv(out_dir / "raw_nifty_futures.csv")
    summary = {"ingested": [], "missing": [], "not_yet": [], "deferred": 0, "from": None}
    if existing:
        last = max(date.fromisoformat(r["trade_date"]) for r in existing)
        todo = trading_days_between(last, until, holidays)
        summary["from"] = last.isoformat()
    else:
        print("[NOTE] No stored history: ingesting today only. Run the backfill workflow for history.", flush=True)
        todo = [until] if is_trading_day(until, holidays) else []

    ledger = _load_ledger(ledger_fp)
    todo = [d for d in todo if d.isoformat() not in ledger]
    if len(todo) > cap:
        summary["deferred"] = len(todo) - cap
        print(f"[GAP TOO LARGE] {len(todo)} missing trading days; fetching the oldest {cap} now. "
              "Run the backfill workflow for the rest.", flush=True)
        todo = todo[:cap]

    min_interval = 1.0 / max(0.5, float(settings.get("rate_limit_rps", 3.0)))
    for td in todo:
        t0 = time.monotonic()
        is_today = td == until
        ok = ingest_single_date(td, root, spot_map, final_attempt=(final_attempt and is_today))
        if ok:
            summary["ingested"].append(td.isoformat())
        elif is_today:
            summary["not_yet"].append(td.isoformat())
        else:
            ledger[td.isoformat()] = f"no NSE file when checked on {until.isoformat()} (unlisted holiday?)"
            summary["missing"].append(td.isoformat())
            print(f"[MISSING] {td}: no NSE file; recorded in missing_dates.json and not retried.", flush=True)
        if len(todo) > 1:
            el = time.monotonic() - t0
            if el < min_interval:
                time.sleep(min_interval - el)

    if summary["missing"]:
        out_dir.mkdir(parents=True, exist_ok=True)
        ledger_fp.write_text(json.dumps({"dates": ledger}, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"[CATCH-UP] ingested={len(summary['ingested'])} missing={len(summary['missing'])} "
          f"not_yet={len(summary['not_yet'])} deferred={summary['deferred']}", flush=True)
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description="Daily NSE F&O Bhavcopy fetcher for NIFTY Futures Term Structure")
    ap.add_argument("--date", default="", help="Fetch just this trade date. Without --date the script catches up every missing trading day since the last stored one.")
    ap.add_argument("--spot-csv", default="", help="Optional path to existing Nifty spot CSV archive")
    ap.add_argument("--local-zip", default="", help="Optional local NSE bhavcopy zip for offline testing")
    ap.add_argument("--force", action="store_true", help="Re-ingest even if date already present")
    ap.add_argument("--max-days", type=int, default=None, help="Cap on missing days fetched per run (default: settings max_catchup_days)")
    ap.add_argument("--final-attempt", action="store_true",
                    help="Treat a 404 as a failure (stale banner + non-zero exit). Without it a 404 only logs and exits 0, "
                         "so early scheduled runs do not raise alarms before NSE publishes the file.")
    args = ap.parse_args()

    spot_map = load_spot_archive(Path(args.spot_csv)) if args.spot_csv else {}
    local_zip = Path(args.local_zip) if args.local_zip else None
    if args.date or local_zip or args.force:
        td = date.fromisoformat(args.date) if args.date else datetime.now(IST).date()
        ingest_single_date(td, ROOT_DIR, spot_map, local_zip=local_zip, force=args.force, final_attempt=True)
    else:
        ingest_missing(datetime.now(IST).date(), ROOT_DIR, spot_map, final_attempt=args.final_attempt, max_days=args.max_days)


if __name__ == "__main__":
    main()
