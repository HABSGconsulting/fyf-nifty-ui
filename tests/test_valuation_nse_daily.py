import os, sys, unittest, tempfile
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import valuation_nse_daily as v

SAMPLE = ("Index Name,Index Date,Open Index Value,High Index Value,Low Index Value,Closing Index Value,"
          "Points Change,Change(%),Volume,Turnover (Rs. Cr.),P/E,P/B,Div Yield\n"
          "Nifty 100,11-12-2026,1,1,1,1,0,0,1,1,23.1,3.9,1.2\n"
          "Nifty 50,11-12-2026,25800,25950,25700,25921.80,200,0.79,1000,5000,22.45,3.61,1.33\n")


class FakeResp:
    def __init__(s, code, text=""): s.status_code, s.text = code, text


class FakeSession:
    def __init__(s, table): s.table, s.calls = table, 0
    def get(s, url, timeout=0):
        s.calls += 1
        for k, r in s.table.items():
            if k in url:
                return r
        return FakeResp(404)


class T(unittest.TestCase):
    def test_parse_picks_nifty50_row(self):
        self.assertEqual(v.parse_daily(SAMPLE), ("2026-12-11", 22.45, 3.61, 1.33))

    def test_parse_handles_bom_and_blank_values(self):
        t = "﻿" + SAMPLE.replace("22.45,3.61,1.33", "22.45,-,-")
        self.assertEqual(v.parse_daily(t), ("2026-12-11", 22.45, None, None))

    def test_parse_rejects_other_text(self):
        self.assertIsNone(v.parse_daily("<html>blocked</html>"))
        self.assertIsNone(v.parse_daily(SAMPLE.replace("Nifty 50,", "Nifty Next 50,")))

    def test_run_stores_skips_and_resumes(self):
        with tempfile.TemporaryDirectory() as d:
            v.OUT, v.MISSING = os.path.join(d, "n.csv"), os.path.join(d, "m.txt")
            sess = FakeSession({"05112026": FakeResp(200, SAMPLE.replace("11-12-2026", "05-11-2026"))})
            new, errs = v.run(date(2026, 11, 2), date(2026, 11, 5), 0, pause=0, session=sess)
            self.assertEqual((new, errs), (1, 0))
            self.assertIn("2026-11-05", open(v.OUT).read())
            self.assertIn("2026-11-02", open(v.MISSING).read())   # old 404s are remembered
            calls = sess.calls
            v.run(date(2026, 11, 2), date(2026, 11, 5), 0, pause=0, session=sess)
            self.assertEqual(sess.calls, calls)                  # nothing re-requested

    def test_server_errors_are_not_remembered_as_holidays(self):
        with tempfile.TemporaryDirectory() as d:
            v.OUT, v.MISSING = os.path.join(d, "n.csv"), os.path.join(d, "m.txt")
            v.time.sleep = lambda *_: None
            sess = FakeSession({"": FakeResp(403)})
            new, errs = v.run(date(2026, 12, 8), date(2026, 12, 9), 0, pause=0, session=sess)
            self.assertEqual(new, 0); self.assertGreater(errs, 0)
            self.assertFalse(os.path.isfile(v.MISSING) and open(v.MISSING).read().strip())


if __name__ == "__main__":
    unittest.main()


class IngestCompat(unittest.TestCase):
    def test_own_daily_file_keeps_dividend_yield(self):
        import valuation_ingest as vi
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "nse_daily.csv")
            open(p, "w").write("date,pe,pb,dy\n2026-12-11,21.11,3.18,1.32\n")
            self.assertEqual(vi.read_export(p)["2026-12-11"][1:], (21.11, 3.18, 1.32))

    def test_snapshot_closes_skip_partial_and_old_bars(self):
        import valuation_analytics as va, json
        with tempfile.TemporaryDirectory() as d:
            for day, vol, close in (("2026-12-07", 5, 1.0), ("2026-12-10", 9, 2.0), ("2026-12-11", 0, 3.0)):
                json.dump({"type": "trading", "close": close, "volume": vol}, open(os.path.join(d, day + ".json"), "w"))
            self.assertEqual(va.snapshot_closes("2026-12-08", d), {"2026-12-10": 2.0})
