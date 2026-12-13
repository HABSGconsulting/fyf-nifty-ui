import unittest
from scripts import economy_extract as x

from datetime import date
TODAY = date(2026, 12, 13)
T = x.TARGETS["cpi_headline"]
PAGE = "Press Note. The all-India year-on-year inflation rate based on CPI (All India General Index) is 0.71% for the month of November 2026."
ITEM = {"value": 0.71, "period": "2026-11", "unit": "%", "source_url": "https://pib.gov.in/PressReleasePage.aspx?PRID=1",
        "quote": "The all-India year-on-year inflation rate based on CPI (All India General Index) is 0.71% for the month of November 2026."}


class Verify(unittest.TestCase):
    def test_accepts_good(self):
        self.assertTrue(x.verify(ITEM, T, PAGE, "2025-12", TODAY)[0])

    def test_rejects_each_failure(self):
        for patch, page in (({"value": 99}, PAGE), ({"period": "Nov 2026"}, PAGE), ({"source_url": "https://example.com/x"}, PAGE),
                            ({}, None), ({"quote": "A sentence that is not on the page at all, honest."}, PAGE),
                            ({"value": 0.8}, PAGE), ({"value": None}, PAGE)):
            self.assertFalse(x.verify({**ITEM, **patch}, T, page, "2025-12", TODAY)[0], patch)

    def test_rejects_old_figures(self):
        old = {**ITEM, "period": "2024-05", "quote": "The all-India year-on-year inflation rate based on CPI (All India General Index) is 0.71% for the month of May 2024."}
        self.assertFalse(x.verify(old, T, PAGE.replace("November 2026", "May 2024"), None, TODAY)[0])

    def test_loose_quote_needs_number_nearby(self):
        item = {**ITEM, "quote": "Retail inflation based on Consumer Price Index in November 2026 is 0.71 per cent overall."}
        page = "Retail inflation based on the Consumer Price Index in November 2026 stood at 0.71 per cent overall in the country."
        self.assertTrue(x.verify(item, T, page, None, TODAY)[0])
        self.assertFalse(x.verify(item, T, "Totally different text, with 0.71 somewhere but nothing else relevant at all here.", None, TODAY)[0])

    def test_must_be_newer(self):
        self.assertFalse(x.verify(ITEM, T, PAGE, "2026-11", TODAY)[0])

    def test_parse_and_domain(self):
        self.assertEqual(x.parse_model_json('```json\n{"value": 1}\n```'), {"value": 1})
        self.assertIsNone(x.parse_model_json("no json"))
        self.assertTrue(x.domain_ok("https://www.pib.gov.in/a")); self.assertFalse(x.domain_ok("https://pib.gov.in.evil.com/a"))


if __name__ == "__main__":
    unittest.main()
