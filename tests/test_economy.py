import json, os, sys, tempfile, unittest
from datetime import date
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import economy_data as ed
import build_economy as be


class Registry(unittest.TestCase):
    def setUp(self):
        self.reg = json.load(open(os.path.join(ROOT, "config", "economy_indicators.json"), encoding="utf-8"))
        self.titles = be.guide_titles()

    def test_every_guide_slug_exists(self):
        used = {g for i in self.reg["indicators"].values() for g in i["guides"]} | {g for s in self.reg["sections"] for g in s.get("guides", [])}
        self.assertEqual(used - set(self.titles), set())

    def test_every_indicator_is_in_a_section_and_has_content(self):
        placed = [k for s in self.reg["sections"] for k in s.get("indicators", [])]
        self.assertEqual(sorted(placed), sorted(self.reg["indicators"]))
        for k, i in self.reg["indicators"].items():
            for f in ("title", "unit", "freq", "what", "caution", "source", "guides"):
                self.assertTrue(i.get(f), f"{k} lacks {f}")
            self.assertTrue(i["guides"], k)

    def test_economy_guides_all_have_a_home(self):
        used = {g for i in self.reg["indicators"].values() for g in i["guides"]} | {g for s in self.reg["sections"] for g in s.get("guides", [])}
        for slug in self.titles:
            t = open(os.path.join(ROOT, "content", "guides", slug + ".md"), encoding="utf-8").read(1500)
            if 'terminal_anchor: "/economy/"' in t:
                self.assertIn(slug, used, f"{slug} is meant for /economy/ but no tile or section lists it")

    def test_compliance_words_absent(self):
        text = json.dumps(self.reg, ensure_ascii=False).lower()
        for w in ("bullish", "bearish", "overheated", "cheap", "expensive", "sentiment", "aggressive", "buy now", "sell now"):
            self.assertNotIn(w, text)

    def test_page_renders_a_tile_per_indicator(self):
        body = be.render(self.reg, self.titles)
        self.assertEqual(body.count('class="econ-tile"'), len(self.reg["indicators"]))
        self.assertIn("Education, not advice", body)


class Data(unittest.TestCase):
    def test_changes_and_weekend_skip(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.csv")
            open(p, "w").write("date,open,high,low,close,volume\n2026-11-10,1,1,1,100,0\n2026-12-10,1,1,1,110,0\n2026-12-12,1,1,1,999,0\n")
            rows = ed.read_close(p)
            self.assertEqual(rows[-1], ("2026-12-10", 110.0))                 # Saturday bar ignored
            self.assertEqual(ed.change(rows, rows[-1], 30, "pct"), 10.0)
            self.assertEqual(ed.change(rows, rows[-1], 30, "pp"), 10.0)
            self.assertIsNone(ed.change(rows, rows[-1], 3000, "pct"))         # no history that far back

    def test_build_never_invents(self):
        out = ed.build(date(2026, 12, 12))
        for k, v in out["indicators"].items():
            self.assertIsInstance(v["value"], float)
            self.assertIn(self.reg_kind(k), ("macro_csv", "repo_rate"))

    def reg_kind(self, k):
        return json.load(open(ed.REG, encoding="utf-8"))["indicators"][k]["feed"]["kind"]


if __name__ == "__main__":
    unittest.main()
