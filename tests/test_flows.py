import unittest
from scripts import flows_feed as f

SAMPLE = [{"buyValue": "15314.1", "category": "DII", "date": "11-Dec-2026", "netValue": "1272.32", "sellValue": "14041.78"},
          {"buyValue": "13120.61", "category": "FII/FPI", "date": "11-Dec-2026", "netValue": "-444.45", "sellValue": "13565.06"}]


class Flows(unittest.TestCase):
    def test_parse_and_merge_idempotent(self):
        p = f.parse(SAMPLE)
        self.assertEqual({r["category"] for r in p}, {"FII", "DII"})
        rows, a = f.merge([], p)
        rows, b = f.merge(rows, p)
        self.assertEqual((a, b, len(rows)), (2, 0, 2))

    def test_inconsistent_row_rejected(self):
        bad = [{**SAMPLE[0], "netValue": "999"}, {"junk": 1}]
        self.assertEqual(f.parse(bad), [])

    def test_window_sum_needs_enough_sessions(self):
        rows = [{"date": f"2026-12-0{i}", "category": "FII", "buy": 0, "sell": 0, "net": float(i)} for i in range(1, 6)]
        self.assertIsNone(f.window_sum(rows, "FII", 6))
        self.assertEqual(f.window_sum(rows, "FII", 5)[0], 15.0)


if __name__ == "__main__":
    unittest.main()
