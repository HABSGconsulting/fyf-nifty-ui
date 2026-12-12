import math, os, sys, tempfile, unittest
from datetime import date, timedelta
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import valuation_ingest as vi, valuation_analytics as va

def bdays(n, start=date(2008, 1, 1)):
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5: out.append(d.isoformat())
        d += timedelta(days=1)
    return out

def synth(n=4700, seed=1):
    rng = np.random.default_rng(seed); ds = bdays(n)
    lnpe = np.empty(n); lnpe[0] = math.log(20)
    for i in range(1, n): lnpe[i] = lnpe[i-1] + 0.002 * (math.log(20) - lnpe[i-1]) + rng.normal(0, .006)   # slow mean reversion
    lne = np.cumsum(np.full(n, 0.10 / 252) + rng.normal(0, .002, n)) + math.log(300)
    pe = np.exp(lnpe); price = np.exp(lne) * pe
    rows = [(d, float(p), 3.0, 1.2) for d, p in zip(ds, pe)]
    return rows, {d: float(p) for d, p in zip(ds, price)}

class T(unittest.TestCase):
    def test_export_parsing_variants(self):
        txt = '﻿Index Name,Date,P/E,P/B,Div Yield\nNifty 50,"11 Dec 2026","22.45","3.40",1.32\nNIFTY 50,10-Dec-2026,22.5,3.41,1.31\nNifty Bank,10-Dec-2026,15,2,0.9\nNifty 50,09-Dec-2026,-,3.4,1.3\n'
        p = os.path.join(tempfile.mkdtemp(), "x.csv"); open(p, "w", encoding="utf-8").write(txt)
        got = vi.read_export(p)
        self.assertEqual(sorted(got), ["2026-12-10", "2026-12-11"])
        self.assertEqual(got["2026-12-11"][1:], (22.45, 3.40, 1.32))
    def test_export_without_index_column_and_dmy(self):
        p = os.path.join(tempfile.mkdtemp(), "y.csv"); open(p, "w").write("Date,P/E,P/B,Div Yield\n01/04/2021,38.0,4.0,0.9\n")
        self.assertEqual(vi.read_export(p)["2021-04-01"][1], 38.0)
    def test_regression_finds_mean_reversion(self):
        rows, closes = synth()
        res = va.build(rows, closes, [("2009-01-01", 5.0)])
        f = res["forward"]["3y"]
        self.assertLess(f["slope_pp_per_pe_point"], 0)
        self.assertLess(f["slope_ci"][1], 0.2)
        q = {t["quintile"]: t["median_cagr"] for t in f["table"]}
        self.assertGreater(q[1], q[5])
        self.assertGreater(f["independent_periods"], 3)
    def test_decomposition_adds_up_and_break_flag(self):
        rows, closes = synth()
        res = va.build(rows, closes, [("2009-01-01", 5.0)])
        for d in res["decomposition"]:
            if not d["crosses_basis_break"]:
                tot = (1 + d["earnings_cagr"] / 100) * (1 + d["pe_change_cagr"] / 100) - 1
                self.assertAlmostEqual(tot * 100, d["price_cagr"], delta=0.15)
        self.assertEqual(res["meta"]["break_date"], "2021-04-01")
    def test_percentiles_bounds_and_series(self):
        rows, closes = synth()
        c = va.build(rows, closes, [("2009-01-01", 5.0)])["current"]
        self.assertTrue(0 <= c["pe_pctile_all"] <= 100); self.assertIsNotNone(c["pe_pctile_post"])
        self.assertAlmostEqual(c["earnings_yield"], 100 / c["pe"], places=1); self.assertAlmostEqual(c["ey_minus_repo"], c["earnings_yield"] - 5.0, places=1)
    def test_too_little_data_returns_none(self):
        rows, closes = synth(200); self.assertIsNone(va.build(rows, closes, []))
if __name__ == "__main__": unittest.main()
