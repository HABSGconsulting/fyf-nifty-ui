import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import economy_feeds as f

# Lines copied from the real November 2026 AMFI monthly report, as the runner read them.
AMFI = """A Open ended Schemes
I Debt Schemes
i Overnight Fund 40              8,43,891          8,02,441.58    8,33,040.34    -30,598.76 1,09,621.41    1,46,315.58    -            -
ii Liquid Fund 44              45,22,059        5,02,139.95    4,78,195.09    23,944.85   7,27,980.10    7,60,456.41    -            -
Sub Total - I 344            1,02,03,690    13,73,335.79 14,02,003.03 -28,667.24 18,64,615.58 19,44,896.73 7.00          -
II Equity Schemes
i Multi Cap Fund 33              1,22,28,762    4,642.77         2,924.13         1,718.64     2,69,679.87    2,61,236.37    -            -
Sub Total - II 586            19,26,66,188 56,085.26       49,156.00       6,929.26     42,00,000.00 41,00,000.00 -            -
III Hybrid Schemes
Sub Total - III 150            3,00,00,000 20,000.00 15,000.00 5,000.00 9,00,000.00 8,80,000.00 -            -
Grand Total 1,200            25,00,00,000 1,00,000.00 90,000.00 10,000.00 80,00,000.00 79,00,000.00 -            -
"""
MMO = """<table><tr><td>Money Market Operations as on December 10, 2026</td></tr></table>
<table><tr><td>I. Call Money</td><td>13,737.15</td><td>5.82</td><td>4.80-5.95</td></tr></table>
<table><tr><td>5. Net liquidity injected from today's operations [injection (+)/absorption (-)]*</td><td></td><td>-1,35,327.00</td></tr></table>"""


class Amfi(unittest.TestCase):
    def test_parses_rows_groups_and_total(self):
        r = f.parse_amfi_text(AMFI)
        self.assertEqual(r["total"], {"net_cr": 10000.0, "aum_cr": 8000000.0, "folios": 250000000.0})
        self.assertEqual(r["groups"]["debt"]["net_cr"], -28667.24)
        self.assertEqual(r["groups"]["equity"]["aum_cr"], 4200000.0)
        self.assertEqual(sorted(r["groups"]), ["debt", "equity", "hybrid"])

    def test_no_totals_means_nothing_is_stored(self):
        self.assertIsNone(f.parse_amfi_text(AMFI.replace("Grand Total", "Other line")))
        self.assertIsNone(f.parse_amfi_text("no tables here"))


class Rbi(unittest.TestCase):
    def test_parses_date_net_liquidity_and_call_rate(self):
        self.assertEqual(f.parse_rbi_mmo(MMO), {"date": "2026-12-10", "net_injection_cr": -135327.0, "call_rate": 5.82})

    def test_unrecognised_page_is_none(self):
        self.assertIsNone(f.parse_rbi_mmo("<html>Error occured. Please try again.</html>"))


if __name__ == "__main__":
    unittest.main()


class OtherGroup(unittest.TestCase):
    def test_other_is_everything_after_the_first_four_groups(self):
        from scripts import economy_feeds as f
        text = "\n".join([
            "Sub Total - I 343 99,31,249 14,15,109.84 13,01,671.95 1,13,437.89 18,81,341.37 19,57,378.98 7.00 -",
            "Sub Total - II 584 19,19,37,225 65,581.36 32,587.72 32,993.64 37,14,550.45 37,27,920.82 - -",
            "Sub Total - III 191 2,29,80,835 34,113.53 30,599.47 3,514.06 11,48,634.30 12,34,171.35 3.00 -",
            "Sub Total - IV 7 38,248 98.11 1.75 96.36 261.32 215.76 - -",
            "Sub Total - V 40 41,70,235 529.72 224.78 304.94 54,441.63 58,283.97 - -",
            "Sub Total - VI 386 1,60,27,277 13,315.45 10,224.94 3,090.51 3,22,388.83 3,21,888.41 - -",
            "Sub Total - VII 366 4,03,37,537 38,142.25 17,849.20 20,293.05 11,57,292.45 11,55,566.12 - -",
            "Grand Total 2,015 28,78,11,511 15,68,132.38 13,94,303.39 1,73,828.98 83,38,858.06 85,17,504.70 10.00 -"])
        g = f.parse_amfi_text(text)["groups"]
        self.assertEqual(sorted(g), ["debt", "equity", "hybrid", "other", "solution"])
        self.assertAlmostEqual(g["other"]["net_cr"], 304.94 + 3090.51 + 20293.05, 2)
