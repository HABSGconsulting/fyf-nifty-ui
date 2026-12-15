import json, os, shutil, sys, tempfile, unittest
from datetime import date, datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "pipeline"))
import fetch_nifty as fn
import price_gap_fill as pg

IST = timezone(timedelta(hours=5, minutes=30))
def ist(y, m, d, hh, mm): return datetime(y, m, d, hh, mm, tzinfo=IST)
HOL = set()   # no holidays in the test week

def bar(c): return {"open": c - 20, "high": c + 60, "low": c - 100, "close": c, "volume": 0, "source": "test"}

class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.old = fn.SNAPSHOT_DIR
        json.dump({"date": "2026-12-11", "close": 25921.8, "_final": True}, open(os.path.join(self.d, "2026-12-11.json"), "w"))
        pg.holidays_for = lambda years: HOL                  # offline: no holiday download
        pg.load_holiday_names = lambda y: {}
    def tearDown(self):
        fn.SNAPSHOT_DIR = self.old; shutil.rmtree(self.d)

    def test_expected_latest_counts_today_only_after_close(self):
        self.assertEqual(pg.expected_latest(ist(2026, 12, 15, 7, 0), HOL), date(2026, 12, 14))
        self.assertEqual(pg.expected_latest(ist(2026, 12, 15, 16, 0), HOL), date(2026, 12, 15))
        self.assertEqual(pg.expected_latest(ist(2026, 12, 14, 9, 0), HOL), date(2026, 12, 11))   # Monday morning: Friday is the latest

    def test_gap_found_and_filled_from_a_later_source(self):
        calls = []
        def nse(d): calls.append("nse"); raise ValueError("empty")
        def yd(d): calls.append("yd"); raise ValueError("no row")
        def yc(d): calls.append("yc"); return bar(25931.5)
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), sources=[("NSE", nse), ("Yahoo daily history", yd), ("Yahoo raw chart", yc)], snap_dir=self.d, chart_path="/none")
        self.assertEqual((code, calls), (0, ["nse", "yd", "yc"]))
        self.assertEqual(rep["gaps"], ["2026-12-14"]); self.assertEqual(rep["filled"][0]["source"], "Yahoo raw chart")
        snap = json.load(open(os.path.join(self.d, "2026-12-14.json")))
        self.assertEqual((snap["close"], snap["prev_close"]), (25931.5, 25921.8))

    def test_no_gap_does_nothing(self):
        json.dump({"date": "2026-12-14", "close": 25931.5}, open(os.path.join(self.d, "2026-12-14.json"), "w"))
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), sources=[], snap_dir=self.d, chart_path="/none")
        self.assertEqual((code, rep["gaps"], rep["filled"]), (0, [], []))

    def test_all_sources_fail_writes_nothing_and_exits_1(self):
        def boom(d): raise ValueError("down")
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), sources=[("A", boom), ("B", boom)], snap_dir=self.d, chart_path="/none")
        self.assertEqual(code, 1); self.assertFalse(os.path.exists(os.path.join(self.d, "2026-12-14.json")))
        self.assertIn("2026-12-14", rep["failed"])

    def test_a_source_that_exits_is_survived(self):
        def ex(d): raise SystemExit(1)
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), sources=[("A", ex), ("B", lambda d: bar(25931.5))], snap_dir=self.d, chart_path="/none")
        self.assertEqual(code, 0)

    def test_implausible_bar_rejected(self):
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), sources=[("A", lambda d: bar(30000.0))], snap_dir=self.d, chart_path="/none")
        self.assertEqual(code, 1); self.assertFalse(os.path.exists(os.path.join(self.d, "2026-12-14.json")))

    def test_multi_day_gap_filled_in_order(self):
        rep, code = pg.run(ist(2026, 12, 17, 18, 0), sources=[("A", lambda d: bar(25900 + d.day))], snap_dir=self.d, chart_path="/none")
        self.assertEqual([f["date"] for f in rep["filled"]], ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17"])
        self.assertEqual(json.load(open(os.path.join(self.d, "2026-12-15.json")))["prev_close"], 25914)

    def test_dry_only_reports(self):
        rep, code = pg.run(ist(2026, 12, 15, 7, 0), dry=True, sources=[], snap_dir=self.d, chart_path="/none")
        self.assertEqual((code, rep["gaps"]), (1, ["2026-12-14"])); self.assertFalse(os.path.exists(os.path.join(self.d, "2026-12-14.json")))

if __name__ == "__main__":
    unittest.main()
