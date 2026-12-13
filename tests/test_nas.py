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


class GrowthPage(unittest.TestCase):
    def test_page_skipped_without_data_and_built_with_it(self):
        import sys, os
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts", "report"))
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
        import economy_report as er
        import economy_nas_feed as n
        g = {"reading-gdp-growth": {"title": "T", "url_en": "https://x/"}}
        n.load = lambda: []
        self.assertIsNone(er.growth_history_page(g))
        rows = []
        for ind in ("Gross Domestic Product", "Gross Fixed Capital Formation", "Private Final Consumption Expenditure"):
            v = 100.0
            for y in range(2012, 2016):
                for m in ("06", "09", "12", "03"):
                    yy = y if m != "03" else y + 1
                    v *= 1.02
                    rows.append({"base_year": "2011-12", "period": f"{yy}-{m}", "indicator": ind, "current_price": v, "constant_price": v})
        n.load = lambda: rows
        page = er.growth_history_page(g)
        self.assertEqual(page[0], "Growth and the policy rate")


class MacroTrim(unittest.TestCase):
    def test_trim_drops_bars_before_floor(self):
        import sys, os
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
        import fetch_macro_history as f
        self.assertEqual(sorted(f.trim({"2007-09-24": 1, "2007-09-26": 2}, "2007-09-26")), ["2007-09-26"])
