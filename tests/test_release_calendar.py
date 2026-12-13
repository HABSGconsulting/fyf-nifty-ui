import unittest
from datetime import date
from scripts import release_calendar as rc


class Calendar(unittest.TestCase):
    def test_every_event_has_source_and_valid_date(self):
        cal = rc.load()
        for e in cal["events"]:
            date.fromisoformat(e["date"])
            self.assertIn(e["source"], cal["sources"])
            self.assertTrue(e["what"])

    def test_upcoming_sorted_and_future_only(self):
        cal = rc.load()
        u = rc.upcoming(cal, date(2026, 12, 20), 3)
        self.assertEqual([e["date"] for e in u], ["2026-12-28", "2027-01-07", "2027-01-12"])
        self.assertEqual(rc.upcoming(cal, date(2030, 1, 1)), [])


if __name__ == "__main__":
    unittest.main()
