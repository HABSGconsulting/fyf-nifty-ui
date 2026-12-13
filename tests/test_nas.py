import unittest
from scripts import economy_nas_feed as n


class Nas(unittest.TestCase):
    def test_period_end(self):
        self.assertEqual(n.period_end("2025-26", "Q1"), "2025-06")
        self.assertEqual(n.period_end("2025-26", "Q4"), "2026-03")

    def test_yoy_and_base_priority(self):
        def r(b, p, v):
            return {"base_year": b, "period": p, "indicator": "G", "current_price": v, "constant_price": v}
        rows = [r("old", "2020-06", 100), r("old", "2021-06", 110), r("old", "2022-06", 121),
                r("new", "2021-06", 200), r("new", "2022-06", 240)]
        self.assertAlmostEqual(dict(n.yoy(rows, "old", "G"))["2021-06"], 10.0)
        c = dict(n.combined_yoy(rows, "G", new="new", old="old"))
        self.assertAlmostEqual(c["2021-06"], 10.0)      # only the old base has it
        self.assertAlmostEqual(c["2022-06"], 20.0)      # new base wins where it exists

    def test_bad_rows_skipped(self):
        self.assertEqual(n.to_rows([{"year": "2025-26", "quarter": "Q9"}, {"junk": 1}]), [])


if __name__ == "__main__":
    unittest.main()
