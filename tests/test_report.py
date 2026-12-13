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


    def test_every_site_panel_is_covered(self):
        import re, market_report as M
        site = set(re.findall(r'data-drawer(?:-btn)?="([a-z_0-9]+)"', open(os.path.join(ROOT, "public", "index.html"), encoding="utf-8").read()))
        for f in ("deep-panel.js", "deep-panel2.js", "deep-panel3.js"):
            site |= {t.strip(" ·") for t in re.findall(r'card\("([^"]+)"', open(os.path.join(ROOT, "public", f), encoding="utf-8").read())}
        missing = sorted(k for k in site if k not in M.COVERS)
        self.assertEqual(missing, [], f"Website panels with no place in the PDF report: {missing}. Add a page in market_report.py and list it in COVERS.")
        titles = {p[0] for p in M.build()[1]}
        self.assertEqual(sorted(v for v in M.COVERS.values() if v not in titles), [])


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


class WeeklyReportTest(unittest.TestCase):
    def test_builds(self):
        import weekly_report as W
        out = os.path.join(ROOT, "public", "booklet", "_w.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        n = W.render(out)
        html = open(out, encoding="utf-8").read()
        os.remove(out)
        self.assertEqual(n, 3)
        self.assertIn("markets.fundyourfreedom.in", html)
        self.assertIn("ARN-76668", html)


if __name__ == "__main__":
    unittest.main()
