#!/usr/bin/env python3
"""Unit tests for NIFTY Futures Term Structure (Spec v1 — Section 11 Fixture & Edge Cases)."""
from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from datetime import date
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import futures_fetch
from futures_fetch import ingest_missing, ingest_single_date, parse_legacy_csv, parse_udiff_csv, upsert_raw_rows
from futures_metrics import compute_all_series
from futures_validate import (
    SchemaDriftError,
    check_repo_staleness,
    expected_monthly_expiry,
    find_banned_words,
    is_trading_day,
    load_holidays,
    validate_daily_rows,
)


def fixture_10_dec_2026_rows() -> list[dict]:
    return [
        {
            "trade_date": "2026-12-10", "expiry_date": "2026-12-29", "rank": 1,
            "settle_price": "25823.50", "close_price": "25823.50", "open_interest": 12000000,
            "volume": 150000, "lot_size": 65, "spot_close": "25719.45",
            "spot_source": "NSE Index Close", "source_file": "fixture", "source_sha1": "abc", "ingested_at_utc": "2026-12-10T13:30:00Z",
        },
        {
            "trade_date": "2026-12-10", "expiry_date": "2027-01-25", "rank": 2,
            "settle_price": "25998.10", "close_price": "25998.10", "open_interest": 2500000,
            "volume": 32000, "lot_size": 65, "spot_close": "25719.45",
            "spot_source": "NSE Index Close", "source_file": "fixture", "source_sha1": "abc", "ingested_at_utc": "2026-12-10T13:30:00Z",
        },
        {
            "trade_date": "2026-12-10", "expiry_date": "2027-02-23", "rank": 3,
            "settle_price": "26149.70", "close_price": "26149.70", "open_interest": 650000,
            "volume": 8500, "lot_size": 65, "spot_close": "25719.45",
            "spot_source": "NSE Index Close", "source_file": "fixture", "source_sha1": "abc", "ingested_at_utc": "2026-12-10T13:30:00Z",
        },
    ]


class TestFuturesModule(unittest.TestCase):
    def setUp(self):
        # Hermetic: the fixture must not move when production config changes.
        real = json.loads((ROOT / "config/futures_settings.json").read_text(encoding="utf-8"))
        self.settings = dict(real, default_dividend_yield_pct=1.0)
        self.holidays = {date(2026, 12, 25), date(2027, 1, 26)}
        self.repo_rows = [{"effective_date": date(2026, 12, 4), "repo_rate_pct": 6.00, "source": "t", "status": "t"}]

    def test_section_11_fixture_exact_numbers(self):
        rows = fixture_10_dec_2026_rows()
        _, latest, _, _ = compute_all_series(rows, self.repo_rows, self.settings)
        c_dec, c_jan, c_feb = latest["contracts"]

        # Dec: DTE 19, +104.05, 0.405%, 7.77%, +1.77 pp, FV 25786.39, +37.11, 16.79 lakh
        self.assertEqual(c_dec["dte"], 19)
        self.assertAlmostEqual(c_dec["basis_pts"], 104.05, places=2)
        self.assertAlmostEqual(c_dec["basis_pct"], 0.405, places=3)
        self.assertAlmostEqual(c_dec["ann_basis_pct"], 7.77, places=2)
        self.assertAlmostEqual(c_dec["excess_over_repo_pp"], 1.77, places=2)
        self.assertAlmostEqual(c_dec["fair_value"], 25786.39, places=2)
        self.assertAlmostEqual(c_dec["premium_over_fair_pts"], 37.11, places=2)
        self.assertAlmostEqual(c_dec["contract_value_lakh"], 16.79, places=2)

        # Jan: DTE 46, +278.65, 1.083%, 8.60%, +2.60 pp, FV 25881.52, +116.58, 16.90 lakh
        self.assertEqual(c_jan["dte"], 46)
        self.assertAlmostEqual(c_jan["basis_pts"], 278.65, places=2)
        self.assertAlmostEqual(c_jan["basis_pct"], 1.083, places=3)
        self.assertAlmostEqual(c_jan["ann_basis_pct"], 8.60, places=2)
        self.assertAlmostEqual(c_jan["excess_over_repo_pp"], 2.60, places=2)
        self.assertAlmostEqual(c_jan["fair_value"], 25881.52, places=2)
        self.assertAlmostEqual(c_jan["premium_over_fair_pts"], 116.58, places=2)
        self.assertAlmostEqual(c_jan["contract_value_lakh"], 16.90, places=2)

        # Feb: DTE 75, +430.25, 1.673%, 8.14%, +2.14 pp, FV 25983.69, +166.01, 17.00 lakh
        self.assertEqual(c_feb["dte"], 75)
        self.assertAlmostEqual(c_feb["basis_pts"], 430.25, places=2)
        self.assertAlmostEqual(c_feb["basis_pct"], 1.673, places=3)
        self.assertAlmostEqual(c_feb["ann_basis_pct"], 8.14, places=2)
        self.assertAlmostEqual(c_feb["excess_over_repo_pp"], 2.14, places=2)
        self.assertAlmostEqual(c_feb["fair_value"], 25983.69, places=2)
        self.assertAlmostEqual(c_feb["premium_over_fair_pts"], 166.01, places=2)
        self.assertAlmostEqual(c_feb["contract_value_lakh"], 17.00, places=2)

        # Calendar spreads: Jan-Dec (174.60, 0.676%, 27d, 9.14%) & Feb-Jan (151.60, 0.583%, 29d, 7.34%)
        sp1, sp2 = latest["calendar_spreads"]
        self.assertEqual(sp1["days_between"], 27)
        self.assertAlmostEqual(sp1["spread_pts"], 174.60, places=2)
        self.assertAlmostEqual(sp1["spread_pct"], 0.676, places=3)
        self.assertAlmostEqual(sp1["ann_spread_pct"], 9.14, places=2)

        self.assertEqual(sp2["days_between"], 29)
        self.assertAlmostEqual(sp2["spread_pts"], 151.60, places=2)
        self.assertAlmostEqual(sp2["spread_pct"], 0.583, places=3)
        self.assertAlmostEqual(sp2["ann_spread_pct"], 7.34, places=2)

        # Headline & State & Compliance check
        self.assertEqual(latest["headline_rank"], 1)
        self.assertEqual(latest["state_label"], "Premium")
        self.assertEqual(find_banned_words(json.dumps(latest["wording"])), [])

    def test_jan_2027_holiday_expiry_shift(self):
        self.assertFalse(is_trading_day(date(2027, 1, 26), self.holidays))
        self.assertEqual(expected_monthly_expiry(2027, 1, self.holidays), date(2027, 1, 25))
        self.assertEqual(expected_monthly_expiry(2026, 12, self.holidays), date(2026, 12, 29))

    def test_dte_below_7_rolls_headline_to_rank_2(self):
        rows = fixture_10_dec_2026_rows()
        for r in rows:
            r["trade_date"] = "2026-12-24"  # Dec DTE = 5 (< 7)
        _, latest, _, _ = compute_all_series(rows, self.repo_rows, self.settings)
        self.assertIsNone(latest["contracts"][0]["ann_basis_pct"])
        self.assertEqual(latest["headline_rank"], 2)
        self.assertEqual(latest["rollover_pct"], 17.2)  # 2.5M / (12M + 2.5M)

    def test_discount_day_state_and_wording(self):
        rows = fixture_10_dec_2026_rows()
        rows[0]["settle_price"] = "25660.00"  # -59.45 pts below spot
        _, latest, _, _ = compute_all_series(rows, self.repo_rows, self.settings)
        self.assertEqual(latest["state_label"], "Discount")
        self.assertEqual(latest["discount_days_1y"], 1)
        self.assertIn("below the index", latest["wording"]["live_sentence"])  # wording contract
        self.assertEqual(find_banned_words(json.dumps(latest["wording"])), [])

    def test_missing_third_contract_fails_validation(self):
        rows = fixture_10_dec_2026_rows()[:2]
        errs, _ = validate_daily_rows(date(2026, 12, 10), rows, self.holidays, self.settings)
        self.assertEqual(len(errs), 1)  # blocks the write

    def test_schema_drift_renamed_column_fails_loudly(self):
        bad_csv = "FinInstrmTp,TckrSymb,XpryDt,SETTLEMENT_RENAMED,ClsPric,OpnIntrst,TtlTradgVol,NewBrdLotQty\n"
        with self.assertRaises(SchemaDriftError):
            parse_udiff_csv(bad_csv, date(2026, 12, 10), "bad.zip", "000")

    def test_idempotent_reingestion_and_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            fp = Path(tmp) / "raw.csv"
            rows = fixture_10_dec_2026_rows()
            m1 = upsert_raw_rows(fp, [], rows)
            m2 = upsert_raw_rows(fp, m1, rows)
            self.assertEqual((len(m1), len(m2)), (3, 3))
            revised = [dict(r) for r in rows]
            revised[0]["settle_price"] = "25830.00"
            m3 = upsert_raw_rows(fp, m2, revised)
            self.assertEqual(len(m3), 3)
            self.assertEqual(m3[0]["settle_price"], "25830.00")  # revision replaces, never duplicates

    def test_expiry_acceptance_holiday_shift_and_sep_2025(self):
        from scripts.futures_validate import _expiry_acceptable as ok
        self.assertTrue(ok(date(2023, 3, 29), date(2023, 3, 30)))   # holiday shift
        self.assertTrue(ok(date(2025, 9, 25), date(2025, 9, 30)))   # Sep 2025 Thursday listing
        self.assertTrue(ok(date(2026, 12, 29), date(2026, 12, 29)))
        self.assertFalse(ok(date(2026, 12, 22), date(2026, 12, 29)))  # a week early is a surprise
        self.assertFalse(ok(date(2026, 12, 30), date(2026, 12, 29)))  # later than the rule

    def test_expiry_rule_by_era(self):
        self.assertEqual(expected_monthly_expiry(2026, 2, set()), date(2026, 2, 24))
        self.assertEqual(expected_monthly_expiry(2025, 8, set()), date(2025, 8, 28))  # last Thursday (old rule)
        self.assertEqual(expected_monthly_expiry(2025, 9, set()), date(2025, 9, 30))  # last Tuesday
        self.assertEqual(expected_monthly_expiry(2027, 2, self.holidays), date(2027, 2, 23))

    def test_repo_staleness_uses_last_verified_not_last_change(self):
        self.assertIsNone(check_repo_staleness(date(2026, 12, 12), date(2027, 1, 20), 100))
        self.assertIsNotNone(check_repo_staleness(date(2026, 12, 12), date(2027, 5, 1), 100))

    def test_weekend_and_holiday_exit_cleanly_without_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            self.assertFalse(ingest_single_date(date(2026, 12, 12), root, {}))  # Saturday
            self.assertFalse(ingest_single_date(date(2026, 12, 25), root, {}))  # listed holiday
            self.assertFalse((root / "data/futures/raw_nifty_futures.csv").exists())

    def test_not_published_yet_is_soft_until_final_attempt(self):
        err = urllib.error.HTTPError("u", 404, "Not Found", None, None)
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            with mock.patch.object(futures_fetch, "download_zip_bytes", side_effect=err):
                self.assertFalse(ingest_single_date(date(2026, 12, 10), root, {}, final_attempt=False))
                self.assertFalse((root / "data/futures/status.json").exists())  # no alarm, no failure count
                with self.assertRaises(urllib.error.HTTPError):
                    ingest_single_date(date(2026, 12, 10), root, {}, final_attempt=True)
                self.assertTrue((root / "data/futures/status.json").exists())

    def test_end_to_end_local_zip_then_double_ingest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            z = Path(tmp) / "bhav.zip"
            z.write_bytes(self._udiff_zip())
            self.assertTrue(ingest_single_date(date(2026, 12, 10), root, {}, local_zip=z))
            latest = json.loads((root / "data/futures/latest.json").read_text(encoding="utf-8"))
            self.assertEqual(latest["contracts"][0]["ann_basis_pct"], 7.77)
            self.assertFalse(latest["stale"])
            self.assertFalse(ingest_single_date(date(2026, 12, 10), root, {}, local_zip=z))  # already ingested

    def test_html_instead_of_zip_fails_clearly(self):
        with self.assertRaises(RuntimeError) as cm:
            futures_fetch.extract_first_csv(b"<html>Access Denied</html>")
        self.assertIn("not a zip", str(cm.exception))

    def test_legacy_file_parses_with_unknown_lot_and_passes_validation(self):
        hdr = "INSTRUMENT,SYMBOL,EXPIRY_DT,STRIKE_PR,OPTION_TYP,OPEN,HIGH,LOW,CLOSE,SETTLE_PR,CONTRACTS,VAL_INLAKH,OPEN_INT,CHG_IN_OI,TIMESTAMP"
        body = [hdr,
                "FUTIDX,NIFTY,28-OCT-2010,0,XX,0,0,0,6020.5,6021.1,100,1,5000000,0,28-SEP-2010",
                "FUTIDX,NIFTY,25-NOV-2010,0,XX,0,0,0,6045.5,6046.1,100,1,900000,0,28-SEP-2010",
                "FUTIDX,NIFTY,30-DEC-2010,0,XX,0,0,0,6070.5,6071.1,100,1,200000,0,28-SEP-2010",
                "FUTIDX,BANKNIFTY,28-OCT-2010,0,XX,0,0,0,11000,11000,1,1,1,0,28-SEP-2010"]
        rows, und = parse_legacy_csv("\n".join(body), date(2010, 9, 28), "fo28SEP2010bhav.csv.zip", "x", spot_override=6000.0)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["expiry_date"], "2010-10-28")
        self.assertEqual(rows[0]["lot_size"], 0)
        errs, _ = validate_daily_rows(date(2010, 9, 28), rows, self.holidays, self.settings)
        self.assertEqual(errs, [])

    def test_repo_history_covers_2010_and_known_rates(self):
        from futures_metrics import load_repo_history, repo_for_date
        rr = load_repo_history(ROOT / "config/repo_rate_history.csv")
        self.assertEqual(repo_for_date(date(2010, 1, 4), rr)[0], 4.75)
        self.assertEqual(repo_for_date(date(2011, 12, 1), rr)[0], 8.50)
        self.assertEqual(repo_for_date(date(2021, 6, 1), rr)[0], 4.00)
        self.assertEqual(repo_for_date(date(2026, 12, 10), rr)[0], 6.00)

    def test_long_history_is_weekly_and_written_to_its_own_file(self):
        from futures_metrics import write_outputs
        rows = []
        for i, td in enumerate(["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10"]):
            for r in fixture_10_dec_2026_rows():
                rows.append(dict(r, trade_date=td))
        der, latest, hist, life = compute_all_series(rows, self.repo_rows, self.settings)
        self.assertEqual(len(hist["long_series"]["series"]), 1)  # one ISO week -> one point
        with tempfile.TemporaryDirectory() as tmp:
            write_outputs(Path(tmp), der, latest, hist, life)
            self.assertTrue((Path(tmp) / "history_long.json").exists())
            self.assertNotIn("long_series", json.loads((Path(tmp) / "history.json").read_text(encoding="utf-8")))

    def test_catch_up_fills_gap_records_missing_day_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            z = Path(tmp) / "seed.zip"
            z.write_bytes(self._udiff_zip())
            self.assertTrue(ingest_single_date(date(2026, 12, 7), root, {}, local_zip=z))  # last stored day
            ok_zip = self._udiff_zip()

            def fake_download(url, *a, **k):
                if "20261209" in url:
                    raise urllib.error.HTTPError(url, 404, "Not Found", None, None)  # unlisted holiday
                return ok_zip

            with mock.patch.object(futures_fetch, "download_zip_bytes", side_effect=fake_download):
                s = ingest_missing(date(2026, 12, 11), root, {}, final_attempt=False)
            self.assertEqual(s["ingested"], ["2026-12-08", "2026-12-10", "2026-12-11"])
            self.assertEqual(s["missing"], ["2026-12-09"])
            ledger = json.loads((root / "data/futures/missing_dates.json").read_text(encoding="utf-8"))
            self.assertIn("2026-12-09", ledger["dates"])
            # second run: nothing to do, the missing day is not retried
            with mock.patch.object(futures_fetch, "download_zip_bytes", side_effect=AssertionError("must not download")):
                s2 = ingest_missing(date(2026, 12, 11), root, {})
            self.assertEqual((s2["ingested"], s2["missing"]), ([], []))

    def test_catch_up_cap_leaves_rest_for_backfill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            z = Path(tmp) / "seed.zip"
            z.write_bytes(self._udiff_zip())
            ingest_single_date(date(2026, 12, 1), root, {}, local_zip=z)
            ok_zip = self._udiff_zip()
            with mock.patch.object(futures_fetch, "download_zip_bytes", return_value=ok_zip):
                s = ingest_missing(date(2026, 12, 11), root, {}, max_days=3)
            self.assertEqual(len(s["ingested"]), 3)
            self.assertEqual(s["deferred"], 5)  # 8 trading days missing, 3 fetched

    def test_todays_404_is_quiet_until_final_attempt(self):
        err = urllib.error.HTTPError("u", 404, "Not Found", None, None)
        with tempfile.TemporaryDirectory() as tmp:
            root = self._temp_root(tmp)
            z = Path(tmp) / "seed.zip"
            z.write_bytes(self._udiff_zip())
            ingest_single_date(date(2026, 12, 10), root, {}, local_zip=z)
            with mock.patch.object(futures_fetch, "download_zip_bytes", side_effect=err):
                s = ingest_missing(date(2026, 12, 11), root, {}, final_attempt=False)
                self.assertEqual(s["not_yet"], ["2026-12-11"])
                with self.assertRaises(urllib.error.HTTPError):
                    ingest_missing(date(2026, 12, 11), root, {}, final_attempt=True)

    # ---- helpers
    def _temp_root(self, tmp: str) -> Path:
        root = Path(tmp) / "proj"
        shutil.copytree(ROOT / "config", root / "config")
        return root

    def _udiff_zip(self) -> bytes:
        hdr = "FinInstrmTp,TckrSymb,XpryDt,SttlmPric,ClsPric,OpnIntrst,TtlTradgVol,NewBrdLotQty,UndrlygPric"
        lines = [hdr]
        for r in fixture_10_dec_2026_rows():
            lines.append(f"IDF,NIFTY,{r['expiry_date']},{r['settle_price']},{r['close_price']},{r['open_interest']},{r['volume']},65,25719.45")
        lines.append("IDF,BANKNIFTY,2026-12-29,59000,59000,1,1,30,58900")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("BhavCopy_NSE_FO.csv", "\n".join(lines))
        return buf.getvalue()


if __name__ == "__main__":
    unittest.main()
