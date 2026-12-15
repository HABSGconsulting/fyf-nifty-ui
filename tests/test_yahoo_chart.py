import os, sys, unittest
from datetime import date, datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "pipeline"))
import fetch_nifty as fn

IST = timezone(timedelta(hours=5, minutes=30))
def ts(y, m, d, hh, mm): return int(datetime(y, m, d, hh, mm, tzinfo=IST).timestamp())

def payload(close, mkt_time):
    """Shape and numbers of the 2026-12-15 probe: 14 Dec bar had open/high/low and an empty close."""
    return {"chart": {"result": [{"meta": {"regularMarketPrice": 25931.5, "regularMarketTime": mkt_time},
        "timestamp": [ts(2026, 12, 11, 9, 15), ts(2026, 12, 14, 9, 15)],
        "indicators": {"quote": [{"open": [25590.35, 25989.15], "high": [25953.9, 26046.4], "low": [25549.9, 25798.1],
                                  "close": [25921.8, close], "volume": [295600, 0]}]}}]}}

class T(unittest.TestCase):
    def test_unfinished_bar_uses_quote_after_close(self):
        r = fn.parse_yahoo_chart(payload(None, ts(2026, 12, 14, 15, 30)), date(2026, 12, 14))
        self.assertEqual((r["open"], r["high"], r["low"], r["close"]), (25989.15, 26046.4, 25798.1, 25931.5))
        self.assertEqual(r["source"], "yahoo_chart_fallback")
    def test_not_final_before_close(self):
        with self.assertRaises(ValueError): fn.parse_yahoo_chart(payload(None, ts(2026, 12, 14, 14, 0)), date(2026, 12, 14))
    def test_stale_quote_rejected(self):
        with self.assertRaises(ValueError): fn.parse_yahoo_chart(payload(None, ts(2026, 12, 11, 15, 30)), date(2026, 12, 14))
    def test_finished_bar_close_is_used(self):
        self.assertEqual(fn.parse_yahoo_chart(payload(25931.5, ts(2026, 12, 14, 15, 30)), date(2026, 12, 14))["close"], 25931.5)
    def test_missing_day(self):
        with self.assertRaises(ValueError): fn.parse_yahoo_chart(payload(None, ts(2026, 12, 14, 15, 30)), date(2026, 12, 15))
    def test_earlier_day_is_found(self):
        self.assertEqual(fn.parse_yahoo_chart(payload(None, ts(2026, 12, 14, 15, 30)), date(2026, 12, 11))["close"], 25921.8)

if __name__ == "__main__":
    unittest.main()
