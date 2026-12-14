import os, sys, tempfile, unittest
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import mpc_calendar as c

TXT = ("Meeting Schedule of the Monetary Policy Committee for 2026-27: April 6 to 8, 2026; June 3 to 5, 2026; August 3 to 5, 2026; "
       "October 5 to 7, 2026; December 2 to 4, 2026; February 3 to 5, 2027. Minutes of the Monetary Policy Committee Meeting, October 5 to 7, 2026")


class Cal(unittest.TestCase):
    def setUp(self): self.p = os.path.join(tempfile.mkdtemp(), "c.json")

    def test_reads_six_meetings_and_ignores_repeats(self):
        m = c.parse_schedule(TXT)
        self.assertEqual(len(m), 6); self.assertEqual(c.validate(m, "2026-27"), [])
        self.assertEqual(m[-1], (date(2027, 2, 3), date(2027, 2, 5)))

    def test_rejects_wrong_counts_and_odd_gaps(self):
        self.assertTrue(c.validate(c.parse_schedule(TXT)[:5], "2026-27"))
        odd = c.parse_schedule(TXT); odd[2] = (date(2026, 6, 20), date(2026, 6, 22))
        self.assertTrue(c.validate(sorted(odd), "2026-27"))

    def test_when_it_runs(self):
        empty = {"years": []}
        self.assertTrue(c.due_to_refresh(empty, date(2026, 8, 20)))                 # no calendar for the year
        full = c.load(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config", "mpc_calendar.json"))
        self.assertFalse(c.due_to_refresh(full, date(2026, 12, 14)))
        self.assertTrue(c.due_to_refresh(full, date(2027, 4, 3)))                   # new financial year, and April
        self.assertTrue(c.due_to_refresh(full, date(2026, 12, 1)))                  # first of the month

    def test_write_is_idempotent_and_failure_keeps_old_file(self):
        self.assertEqual(c.refresh(date(2026, 4, 3), text=TXT, path=self.p)[0], "written")
        self.assertEqual(c.refresh(date(2026, 4, 4), text=TXT, path=self.p)[0], "unchanged")
        before = open(self.p).read()
        self.assertEqual(c.refresh(date(2026, 5, 1), text="no dates here", path=self.p)[0], "failed")
        self.assertEqual(open(self.p).read(), before)

    def test_financial_year(self):
        self.assertEqual(c.fy_of(date(2027, 3, 31)), "2026-27"); self.assertEqual(c.fy_of(date(2027, 4, 1)), "2027-28")


if __name__ == "__main__":
    unittest.main()
