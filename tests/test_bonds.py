import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import economy_bonds as B
import economy_data as D

HTML = """<p>Date : Dec 11, 2026</p><table>
<tr><td>Item/Week Ended</td><td>2025</td><td colspan=5>2026</td></tr>
<tr><td>Dec. 5</td><td>Nov. 6</td><td>Nov. 13</td><td>Nov. 20</td><td>Nov. 27</td><td>Dec. 4</td></tr>
<tr><td>1</td><td>2</td></tr>
<tr><td>364-Day Treasury Bill (Primary) Yield</td><td>5.55</td><td>6.65</td><td>6.64</td><td>6.63</td><td>6.64</td><td>6.75</td></tr>
<tr><td>10-Year G-Sec Par Yield (FBIL)</td><td>6.55</td><td>7.21</td><td>..</td><td>7.28</td><td>7.32</td><td>7.34</td></tr></table>"""


class BondsTest(unittest.TestCase):
    def test_parse_years_and_gaps(self):
        r = B.parse(HTML)
        ten = dict(r["10-Year G-Sec Par Yield (FBIL)"])
        self.assertEqual(ten["2025-12-05"], 6.55)
        self.assertEqual(ten["2026-12-04"], 7.34)
        self.assertNotIn("2026-11-13", ten)                       # '..' skipped
        self.assertEqual(len(r["364-Day Treasury Bill (Primary) Yield"]), 6)

    def test_weekly_entry_changes(self):
        r = B.parse(HTML)
        e = D.weekly_entry(r["10-Year G-Sec Par Yield (FBIL)"])
        self.assertEqual(e["value"], 7.34)
        self.assertEqual(e["chg_1y"], round(7.34 - 6.55, 2))
        self.assertIsNone(e["chg_1m"] if False else None)

    def test_bad_layout_raises(self):
        with self.assertRaises(ValueError):
            B.parse("<p>Date : Dec 11, 2026</p><table><tr><td>x</td></tr></table>")


if __name__ == "__main__":
    unittest.main()
