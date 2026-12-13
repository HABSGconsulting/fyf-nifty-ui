import unittest
from scripts import economy_extract as x

T = x.TARGETS["cpi_headline"]
PAGE = "Press Note. The all-India year-on-year inflation rate based on CPI (All India General Index) is 0.71% for the month of November 2026."
ITEM = {"value": 0.71, "period": "2026-11", "unit": "%", "source_url": "https://pib.gov.in/PressReleasePage.aspx?PRID=1",
        "quote": "The all-India year-on-year inflation rate based on CPI (All India General Index) is 0.71% for the month of November 2026."}


class Verify(unittest.TestCase):
    def test_accepts_good(self):
        self.assertTrue(x.verify(ITEM, T, PAGE, "2025-12")[0])

    def test_rejects_each_failure(self):
        for patch, page in (({"value": 99}, PAGE), ({"period": "Nov 2026"}, PAGE), ({"source_url": "https://example.com/x"}, PAGE),
                            ({}, None), ({"quote": "A sentence that is not on the page at all, honest."}, PAGE),
                            ({"value": 0.8}, PAGE), ({"value": None}, PAGE)):
            self.assertFalse(x.verify({**ITEM, **patch}, T, page, "2025-12")[0], patch)

    def test_must_be_newer(self):
        self.assertFalse(x.verify(ITEM, T, PAGE, "2026-11")[0])

    def test_parse_and_domain(self):
        self.assertEqual(x.parse_model_json('```json\n{"value": 1}\n```'), {"value": 1})
        self.assertIsNone(x.parse_model_json("no json"))
        self.assertTrue(x.domain_ok("https://www.pib.gov.in/a")); self.assertFalse(x.domain_ok("https://pib.gov.in.evil.com/a"))


if __name__ == "__main__":
    unittest.main()
