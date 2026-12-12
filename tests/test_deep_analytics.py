import os, sys, unittest
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import deep_analytics as da

def synth(n=1500, seed=3):
    rng = np.random.default_rng(seed)
    r = rng.standard_t(4, n) * 0.008
    c = 10000 * np.exp(np.cumsum(r))
    dates = [f"{2000 + i // 250}-{(i % 250) // 21 + 1:02d}-{(i % 21) + 1:02d}" for i in range(n)]
    return dates, c

class T(unittest.TestCase):
    def test_efficiency_extremes(self):
        up = np.exp(np.linspace(0, 1, 60)); zig = np.exp(np.tile([0, .01], 40))
        self.assertAlmostEqual(da.efficiency_ratio(up, 30), 1.0, places=6)
        self.assertLess(da.efficiency_ratio(zig, 30), 0.05)
    def test_variance_ratio_iid_near_one(self):
        r = np.random.default_rng(1).normal(0, .01, 5000)
        v = da.variance_ratio(r, 5)
        self.assertAlmostEqual(v["vr"], 1.0, delta=0.1); self.assertGreater(v["p"], 0.01)
    def test_variance_ratio_detects_momentum(self):
        rng = np.random.default_rng(2); e = rng.normal(0, .01, 5000); r = e.copy()
        for i in range(1, len(r)): r[i] = e[i] + 0.4 * r[i - 1]
        self.assertGreater(da.variance_ratio(r, 5)["vr"], 1.3)
    def test_ewma_reacts_to_shock(self):
        r = np.r_[np.full(100, .005), .05, np.full(5, .005)]
        sig, nxt = da.ewma_sigma(r)
        self.assertGreater(sig[101], sig[100] * 2)
    def test_hill_pareto(self):
        x = np.random.default_rng(5).pareto(3.0, 20000) + 1
        self.assertAlmostEqual(da.hill(x, 0.05), 3.0, delta=0.5)
    def test_drawdown_episode(self):
        c = np.array([100, 110, 99, 95, 105, 111, 112], float)
        d = [f"d{i}" for i in range(len(c))]
        e = da.drawdown_episodes(d, c, 0.05)
        self.assertEqual(len(e), 1); self.assertEqual(e[0]["trough"], "d3"); self.assertEqual(e[0]["recovered"], "d5")
        self.assertAlmostEqual(e[0]["depth_pct"], -13.6, places=1)
    def test_bootstrap_ci_brackets_truth(self):
        x = np.random.default_rng(9).normal(0, .01, 800)
        lo, hi = da.stationary_bootstrap(x, lambda a: np.std(a, ddof=1) * 100, 300)
        self.assertLess(lo, 1.0); self.assertGreater(hi, 1.0)
    def test_build_shape_and_determinism(self):
        d, c = synth()
        ohlc = {d[-1]: dict(open=c[-1], high=c[-1] * 1.001, low=c[-1] * .999, close=c[-1], prev_close=c[-2], volume=0)}
        a = da.build(d, c, ohlc); b = da.build(d, c, ohlc)
        self.assertEqual(a["distribution"], b["distribution"])
        for k in ("today", "temperament", "range", "distribution", "quality"): self.assertIn(k, a)
        self.assertEqual(sum(a["distribution"]["all"]["hist"]["counts"]), len(c) - 1)
        self.assertIn("volume is 0", a["today"]["ohlc_flags"][0])
if __name__ == "__main__": unittest.main()
