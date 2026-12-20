import os, sys, unittest
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import economy_due as d
import economy_data as ed


class EconomyDue(unittest.TestCase):
    def test_expected_month(self):
        self.assertEqual(d.expected_month(date(2026, 12, 20), 12), "2026-11")   # CPI: November is due after the 12th
        self.assertEqual(d.expected_month(date(2026, 12, 13), 12), "2026-10")   # inside the grace days
        self.assertEqual(d.expected_month(date(2027, 1, 5), 12), "2026-11")
        self.assertEqual(d.expected_month(date(2026, 12, 20), 28), "2026-10")   # IIP

    def test_overdue_flags_old_cpi_only(self):
        data = {"indicators": {"cpi_headline": {"asof": "2026-10-31"}, "gst": {"asof": "2026-11-30"},
                               "gsec10": {"asof": "2026-12-11"}, "usdinr": {"asof": "2026-12-18"}}}
        got = [k for k, *_ in d.overdue(data, date(2026, 12, 20))]
        self.assertEqual(got, ["cpi_headline"])

    def test_weekly_and_daily_limits(self):
        data = {"indicators": {"gsec10": {"asof": "2026-11-27"}, "brent": {"asof": "2026-12-10"}}}
        got = sorted(k for k, *_ in d.overdue(data, date(2026, 12, 20)))
        self.assertEqual(got, ["brent", "gsec10"])


class Cpi2024Merge(unittest.TestCase):
    def test_headline_reads_mospi_api_from_2026(self):
        months = ed.cpi2024_months({"cpi2024": {"division": "CPI (General)", "group": ""}})
        if not months:
            self.skipTest("cpi2024_allindia.csv not present")
        self.assertTrue(min(months) >= "2026-01")
        self.assertIn("2026-10", months)


if __name__ == "__main__":
    unittest.main()
