import os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts", "report"))


class ReportTest(unittest.TestCase):
    def test_ordinal_suffixes(self):
        import kit as K
        self.assertEqual([K.nth(x) for x in (1, 2, 3, 4, 11, 12, 13, 21, 22, 32, 101, 111)],
                         ["1st", "2nd", "3rd", "4th", "11th", "12th", "13th", "21st", "22nd", "32nd", "101st", "111th"])

    def test_weekly_uses_right_ordinal(self):
        import re, weekly_report as W
        html = "".join(p[2] for p in W.build()[1])
        for n, suf in re.findall(r"(\d+)(st|nd|rd|th) percentile", html):
            self.assertEqual(n + suf, __import__("kit").nth(int(n)))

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


    def test_builds_both_with_and_without_a_confirmed_final_bar(self):
        # deep_analytics drops the open/high/low/gap/range readings when the latest bar is unconfirmed (volume 0).
        # The booklet must still build either way; on 20 Dec 2026 it crashed on the missing "range_pct".
        import copy, market_report as M
        real = M.load
        D = real()
        full = copy.deepcopy(D); full["l"]["today"].update(dict(open=100.0, high=110.0, low=95.0, gap_pct=0.1, intraday_pct=0.2,
                                gap_share_pct=30, close_location=0.6, range_pct=1.2, range_pctile_1y=55)); full["l"]["today"].pop("bar_unconfirmed", None)
        cut = copy.deepcopy(D)
        for k in ("open", "high", "low", "gap_pct", "intraday_pct", "gap_share_pct", "close_location", "range_pct", "range_pctile_1y"):
            cut["l"]["today"].pop(k, None)
        cut["l"]["today"]["bar_unconfirmed"] = True
        try:
            for d, want in ((full, "Where the move came from"), (cut, "confirmed final bar")):
                M.load = lambda d=d: d
                html = "".join(p[2] for p in M.build()[1])
                self.assertIn(want, html)
        finally:
            M.load = real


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
        self.assertEqual(n, 4)
        self.assertIn("markets.fundyourfreedom.in", html)
        self.assertIn("ARN-76668", html)
        pages = html.split('<section class="pg')[1:]
        for i, pg in enumerate(pages, 1):
            self.assertIn("Mutual Fund investments are subject to market risks", pg, f"page {i} has no market-risk line")


if __name__ == "__main__":
    unittest.main()
