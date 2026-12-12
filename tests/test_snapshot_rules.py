import os, sys, unittest
from datetime import date, datetime, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "pipeline"))
import snapshot_rules as sr

def ist(y, m, d, hh, mm): return datetime(y, m, d, hh, mm, tzinfo=sr.IST)

class T(unittest.TestCase):
    def test_today_before_and_after_close(self):
        d = date(2026, 12, 11)
        self.assertFalse(sr.bar_is_final(d, ist(2026, 12, 11, 9, 17)))      # the bug: bar captured just after the open
        self.assertFalse(sr.bar_is_final(d, ist(2026, 12, 11, 15, 44)))
        self.assertTrue(sr.bar_is_final(d, ist(2026, 12, 11, 15, 45)))
        self.assertTrue(sr.bar_is_final(d, ist(2026, 12, 11, 20, 30)))
    def test_utc_clock_is_converted(self):
        from datetime import timezone
        utc_0347 = datetime(2026, 12, 11, 3, 47, tzinfo=timezone.utc)       # = 09:17 IST
        self.assertFalse(sr.bar_is_final(date(2026, 12, 11), utc_0347))
    def test_future_never_final(self):
        self.assertFalse(sr.bar_is_final(date(2026, 12, 14), ist(2026, 12, 12, 22, 0)))
    def test_partial_never_written(self):
        self.assertFalse(sr.needs_write(None, date(2026, 12, 11), ist(2026, 12, 11, 9, 17)))
    def test_missing_final_bar_written(self):
        self.assertTrue(sr.needs_write(None, date(2026, 12, 11), ist(2026, 12, 11, 17, 0)))
    def test_unverified_recent_snapshot_is_healed(self):
        old = {"close": 25580.25, "volume": 0}                              # legacy snapshot, no _final flag
        self.assertTrue(sr.needs_write(old, date(2026, 12, 11), ist(2026, 12, 14, 17, 0)))
    def test_final_snapshot_left_alone(self):
        self.assertFalse(sr.needs_write({"close": 1, "_final": True}, date(2026, 12, 11), ist(2026, 12, 14, 17, 0)))
    def test_old_legacy_snapshot_not_rewritten(self):
        self.assertFalse(sr.needs_write({"close": 1}, date(2026, 11, 1), ist(2026, 12, 14, 17, 0)))
    def test_stamp_is_ist_wall_clock(self):
        s = sr.stamp(); self.assertTrue(s.endswith("+05:30"))
        self.assertLess(abs((datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S") - sr.now_ist().replace(tzinfo=None)).total_seconds()), 5)
if __name__ == "__main__": unittest.main()
