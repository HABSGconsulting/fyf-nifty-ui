import os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts", "report"))


class ReportTest(unittest.TestCase):
    def test_builds_all_pages_with_links_and_footer(self):
        import market_report as M
        out = os.path.join(ROOT, "public", "booklet", "_t.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        n = M.render(out)
        html = open(out, encoding="utf-8").read()
        os.remove(out)
        self.assertGreaterEqual(n, 12)
        self.assertIn("https://markets.fundyourfreedom.in/", html)
        self.assertIn("ARN-76668", html)
        self.assertIn("<svg", html)
        for w in ("bullish", "bearish", "buy ", "overheated", "cheap", "expensive", "forecast:"):
            self.assertNotIn(w, html.lower())



class EconomyReportTest(unittest.TestCase):
    def test_builds(self):
        import economy_report as E
        out = os.path.join(ROOT, "public", "booklet", "_e.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        n = E.render(out)
        html = open(out, encoding="utf-8").read()
        os.remove(out)
        self.assertGreaterEqual(n, 8)
        self.assertIn("markets.fundyourfreedom.in/economy/", html)
        self.assertIn("ARN-76668", html)


if __name__ == "__main__":
    unittest.main()
