import math, os, sys, unittest
from datetime import date, timedelta
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import deep_analytics2 as da

def bdays(n, start=date(2010, 1, 4)):
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5: out.append(d.isoformat())
        d += timedelta(days=1)
    return out

def rows(dates, rets_pct, start=10000.0, spread=0.004, seed=0):
    rng = np.random.default_rng(seed); c = start; out = {}
    for d, r in zip(dates, rets_pct):
        o = c; c = c * math.exp(r / 100)
        hi = max(o, c) * (1 + abs(rng.normal(0, spread))); lo = min(o, c) * (1 - abs(rng.normal(0, spread)))
        out[d] = dict(open=o, high=hi, low=lo, close=c, volume=1e6)
    return out

def garch_path(n, w=0.02, a=0.08, b=0.90, seed=1):
    rng = np.random.default_rng(seed); h = w / (1 - a - b); r = np.empty(n)
    for t in range(n):
        r[t] = math.sqrt(h) * rng.standard_normal(); h = w + a * r[t] ** 2 + b * h
    return r

class T(unittest.TestCase):
    def test_garch_recovers_persistence(self):
        r = garch_path(3000)
        g = da.garch11(r)
        self.assertTrue(g["converged"]); self.assertAlmostEqual(g["persistence"], 0.98, delta=0.03)
        self.assertAlmostEqual(g["alpha"], 0.08, delta=0.04)
    def test_us_session_before_drives_nifty(self):
        n = 1500; d = bdays(n); rng = np.random.default_rng(4)
        us = rng.normal(0, 1, n)                                  # US return on calendar date d[i]
        nif = np.empty(n); nif[0] = 0
        nif[1:] = 0.4 * us[:-1] + rng.normal(0, .5, n - 1)         # Nifty day i reacts to US session i-1
        data = {"nifty": rows(d, nif), "sp500": rows(d, us, 3000)}
        cfg = {"series": [{"id": "nifty", "kind": "ret"}, {"id": "sp500", "label": "S&P", "kind": "ret", "us_close": True}]}
        b = da.block_linked(cfg, data)["assets"][0]
        self.assertGreater(b["corr_all"], 0.4); self.assertAlmostEqual(b["beta"], 0.4, delta=0.05)
        self.assertLess(abs(b["lags"]["1"]), 0.1)                 # no relation with the NEXT US session
    def test_same_day_series_negative(self):
        n = 1200; d = bdays(n); rng = np.random.default_rng(5)
        fx = rng.normal(0, .4, n); nif = -0.6 * fx + rng.normal(0, .5, n)
        data = {"nifty": rows(d, nif), "usdinr": rows(d, fx, 60)}
        cfg = {"series": [{"id": "nifty", "kind": "ret"}, {"id": "usdinr", "label": "USDINR", "kind": "ret", "us_close": False}]}
        self.assertLess(da.block_linked(cfg, data)["assets"][0]["corr_all"], -0.4)
    def test_event_study_finds_jump(self):
        n = 2000; d = bdays(n); r = np.random.default_rng(6).normal(0.03, .7, n)
        ev = []
        for i in range(100, 1900, 100):
            r[i] += 2.0; ev.append({"date": d[i], "tag": "Budget", "note": ""})
        data = {"nifty": rows(d, r)}
        b = da.block_events(data, ev)["tags"]["Budget"]
        self.assertEqual(b["n"], 18); self.assertAlmostEqual(b["mean_path"][5 + 0], 2.0, delta=0.5)
        self.assertIsNotNone(b["ci"]); self.assertGreater(b["day0_abs_vs_typical"], 2)
    def test_event_without_enough_window_skipped(self):
        d = bdays(300); data = {"nifty": rows(d, np.zeros(300) + 0.01)}
        self.assertEqual(da.block_events(data, [{"date": d[2], "tag": "x", "note": ""}])["tags"], {})
    def test_range_vol_gating_and_vix(self):
        n = 1500; d = bdays(n); r = garch_path(n, seed=3)
        nd = rows(d, r); vix = rows(d, np.zeros(n)); 
        for k, dd in enumerate(d): vix[dd]["close"] = 15 + (k % 7)
        out = da.block_vol({"nifty": nd, "vix": vix})
        self.assertIn("garch", out); self.assertIn("parkinson_20d", out["range_vol"]); self.assertIn("spread_pctile", out["vix"])
        bad = dict(nd); last = d[-1]; bad[last] = dict(bad[last], high=bad[last]["low"], volume=0)
        bad[d[-2]] = dict(bad[d[-2]], high=bad[d[-2]]["low"]); bad[d[-3]] = dict(bad[d[-3]], high=bad[d[-3]]["low"])
        self.assertEqual(da.block_vol({"nifty": bad})["range_vol"].get("available"), False)
    def test_build_survives_missing_series(self):
        d = bdays(800); data = {"nifty": rows(d, garch_path(800))}
        res = da.build({"series": [{"id": "nifty", "kind": "ret"}]}, data, [])
        self.assertIn("volatility", res); self.assertIn("meta", res)
if __name__ == "__main__": unittest.main()
