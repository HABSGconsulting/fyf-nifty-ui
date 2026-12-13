import unittest
from scripts import sector_history as sh


class SectorHistory(unittest.TestCase):
    def test_merge_no_duplicates(self):
        s = [{"date": "2026-12-11", "name": "IT", "ticker": "X", "close": 100.0}]
        rows, a = sh.merge([], s)
        rows, b = sh.merge(rows, s)
        self.assertEqual((a, b, len(rows)), (1, 0, 1))

    def test_weekly_needs_six_sessions(self):
        rows = [{"date": f"2026-12-0{i}", "sector": "IT", "ticker": "", "close": str(100 + i)} for i in range(1, 6)]
        self.assertEqual(sh.weekly_changes(rows), [])
        rows.append({"date": "2026-12-06", "sector": "IT", "ticker": "", "close": "110"})
        r = sh.weekly_changes(rows)
        self.assertAlmostEqual(r[0]["pct"], (110 / 101 - 1) * 100, places=4)

    def test_bad_rows_skipped(self):
        rows, a = sh.merge([], [{"date": "d", "name": "n", "close": "x"}, {"date": "d", "name": "m", "close": -1}])
        self.assertEqual(a, 0)


if __name__ == "__main__":
    unittest.main()
