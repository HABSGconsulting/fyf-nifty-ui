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

    def test_gst_crore_table_and_pib_url(self):
        g = x.TARGETS["gst"]
        item = {"value": 2.16548, "period": "2026-11", "unit": "Rs lakh crore", "source_url": "https://tutorial.gst.gov.in/a.pdf",
                "quote": "Total Gross GST Revenue 1,70,276. 2,16,548. 27.2% 14,75,488. 16,94,115. 14.8%."}
        page = "GST collections nov-25 nov-26 % growth Total Gross GST Revenue 1,70,276 2,16,548 27.2% 14,75,488 16,94,115 14.8%"
        self.assertTrue(x.verify(item, g, page, None, TODAY)[0])
        self.assertEqual(x.indian(216548), "2,16,548")
        self.assertEqual(x.pib_url("https://pib.gov.in/PressReleaseDetail.aspx?PRID=2335416"), "https://pib.gov.in/PressReleasePage.aspx?PRID=2335416")

    def test_backfill_periods_and_requested_month(self):
        self.assertEqual(x.backfill_periods("cpi_headline", TODAY, 3), ["2026-10", "2026-09", "2026-08"])
        self.assertEqual(x.backfill_periods("gdp", TODAY), ["2026-06", "2026-03", "2025-12", "2025-09", "2025-06"])
        self.assertEqual(x.period_label("2026-09", True), "the quarter ending September 2026")
        old = {**ITEM, "period": "2026-08", "quote": ITEM["quote"].replace("November 2026", "August 2026")}
        page = PAGE.replace("November 2026", "August 2026")
        self.assertTrue(x.verify(old, T, page, None, TODAY, requested="2026-08")[0])
        self.assertFalse(x.verify(old, T, page, None, TODAY, requested="2026-09")[0])

    def test_must_be_newer(self):
        self.assertFalse(x.verify(ITEM, T, PAGE, "2026-11", TODAY)[0])

    def test_parse_and_domain(self):
        self.assertEqual(x.parse_model_json('```json\n{"value": 1}\n```'), {"value": 1})
        self.assertIsNone(x.parse_model_json("no json"))
        self.assertTrue(x.domain_ok("https://www.pib.gov.in/a")); self.assertFalse(x.domain_ok("https://pib.gov.in.evil.com/a"))


if __name__ == "__main__":
    unittest.main()


class DirectReader(unittest.TestCase):
    def test_parse_list(self):
        import economy_extract as x
        self.assertEqual(x.parse_model_list('noise [{"period":"2026-05","value":1}] more')[0]["period"], "2026-05")
        self.assertEqual(x.parse_model_list("nothing"), [])

    def test_direct_reads_only_what_the_page_holds(self):
        import economy_extract as x, tempfile, os
        page = "AMFI monthly note. SIP contribution for May 2026 was 29,500 crore in the month."
        calls = []
        os.environ["GEMINI_API_KEY_FREE_1"] = "k1"
        x.ask = lambda m, k, p, search=True: (calls.append(search) or ("m", '[{"period":"2026-05","value":29500,"quote":"SIP contribution for May 2026 was 29,500 crore in the month."},{"period":"2026-04","value":99999,"quote":"made up"}]', {}))
        x.page_text = lambda s, u: page
        x.load_sources = lambda: {"sip": ["https://www.amfiindia.com/x"]}
        x.held_periods = lambda i: set()
        x.backfill_periods = lambda i, t: ["2026-05", "2026-04"]
        d = tempfile.mkdtemp()
        x.OUT = os.path.join(d, "extracted.csv")
        x.run_direct(["sip"], "k", None, False)
        rows = open(x.OUT).read()
        self.assertIn("2026-05", rows)
        self.assertNotIn("2026-04", rows)
        self.assertEqual(set(calls), {False})


    def test_free_keys_fall_back_in_order_and_skip_paid(self):
        import economy_extract as x
        seen = []
        def fake(m, k, p, search=True):
            seen.append(k)
            return (None, "HTTP 429", None) if k == "a" else ("m", "ok", {})
        x.ask = fake
        self.assertEqual(x.ask_free(["m"], ["a", "b"], "p")[1], "ok")
        self.assertEqual(seen, ["a", "b"])
        import os
        os.environ.pop("GEMINI_API_KEY_FREE_1", None); os.environ.pop("GEMINI_API_KEY_FREE_2", None)
        self.assertEqual(x.free_keys(), [])


class TestLatestAndPatterns(unittest.TestCase):
    def test_template_urls_fill_month_and_year(self):
        import economy_extract as e
        u = e.template_urls("demat", ["2026-06"])
        self.assertEqual(u[0], "https://www.cdslindia.com/Downloads/Publications/Periodic%20Stats/June%20-2026.pdf")
        self.assertEqual(e.template_urls("ca", ["2026-06"]), [])

    def test_page_links_keep_official_pdf_and_release_links_only(self):
        import economy_extract as e
        html = ('<a href="/a/Sep.pdf">x</a><a href="https://evil.com/b.pdf">y</a>'
                '<a href="/Scripts/BS_PressReleaseDisplay.aspx?prid=1">z</a><a href="/about">n</a>')
        class R: status_code = 200; content = b"<html>"; text = html
        class S:
            def get(self, url, timeout=0): return R()
        out = e.page_links(S(), "https://www.rbi.org.in/x")
        self.assertEqual(out, ["https://www.rbi.org.in/a/Sep.pdf", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=1"])


class TestDatePatterns(unittest.TestCase):
    def test_amfi_and_cdsl_and_rbi_patterns(self):
        import economy_extract as e
        self.assertIn("https://portal.amfiindia.com/spages/amoct2026repo.pdf", e.template_urls("sip", ["2026-10"]))
        self.assertIn("https://www.cdslindia.com/Downloads/Publications/Depository%20Statistics/Investor%20Archive/BO-Aggregate-June-2026.csv", e.template_urls("demat", ["2026-06"]))
        self.assertEqual(e.template_urls("forex", ["2026-11"]), ["https://www.rbi.org.in/Scripts/BS_viewWssExtract.aspx?SelectedDate=11/27/2026"])

    def test_last_friday(self):
        import economy_extract as e
        self.assertEqual(e.last_friday("2026-11"), "11/27/2026")
        self.assertEqual(e.last_friday("2026-12"), "12/25/2026")

    def test_link_text_filter(self):
        import economy_extract as e
        html = '<a href="/s/BS_PressReleaseDisplay.aspx?prid=7">Developments in India\'s Balance of Payments</a><a href="/s/BS_PressReleaseDisplay.aspx?prid=8">Money market</a>'
        class R: status_code = 200; content = b"<h"; text = html
        class S:
            def get(self, url, timeout=0): return R()
        self.assertEqual(e.page_links(S(), "https://www.rbi.org.in/x", "balance of payments"), ["https://www.rbi.org.in/s/BS_PressReleaseDisplay.aspx?prid=7"])

    def test_prid_scan_resumes_and_keeps_only_bop(self):
        import economy_extract as e, tempfile, os, json
        e.PRID_BATCH = 3; e.PRID_STATE = os.path.join(tempfile.mkdtemp(), "s.json")
        pages = {101: "x " * 800 + "Balance of Payments", 102: "x " * 800}
        orig = e.page_text; e.page_text = lambda s, u: pages.get(int(u.split("=")[-1]), "")
        try:
            out = e.scan_prids(None, ["https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=100"])
        finally:
            e.page_text = orig
        self.assertEqual(out, ["https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=101"])
        self.assertEqual(json.load(open(e.PRID_STATE))["next"], 103)


class TestRescale(unittest.TestCase):
    def test_millions_become_billions_only_when_quoted(self):
        import economy_extract as e
        t = {"unit": "US$ billion"}
        ok = e.rescale({"value": 687930, "quote": "Total reserves 6,87,930"}, t)
        self.assertEqual(ok["value"], 687.93) if "687,930" in ok["quote"] else None
        a = e.rescale({"value": 687930, "quote": "Total reserves 687,930 US$ mn"}, t)
        self.assertAlmostEqual(a["value"], 687.93)
        b = e.rescale({"value": 687930, "quote": "no number here"}, t)
        self.assertEqual(b["value"], 687930)
        self.assertEqual(e.rescale({"value": 690.1, "quote": "690.1"}, t)["value"], 690.1)
