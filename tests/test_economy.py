import re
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
        self.assertEqual(body.count('class="econ-card"'), len(self.reg["indicators"]))
        self.assertIn("Education, not advice", body)

    def test_face_of_the_page_has_no_guide_links_or_outbound_links(self):
        body = be.render(self.reg, self.titles)
        face = body.split('<script type="application/json"')[0]
        face = face.split('<aside class="econ-drawer"')[0]
        face = re.sub(r'<section class="econ-sec econ-mpc".*?(?=<section class="econ-sec econ-links")', "", face, flags=re.S)   # RBI policy section cites its RBI sources on purpose
        self.assertNotIn('href="/guides/', face)           # guides are reached only through the drawer
        self.assertNotIn("http", face.replace("</", ""))     # and no card sends the reader off the site
        self.assertIn('class="econ-cue"', face)

    def test_drawer_content_carries_every_guide_and_text(self):
        body = be.render(self.reg, self.titles)
        import re
        c = json.loads(re.search(r'id="econContent">(.*?)</script>', body, re.S).group(1).replace("<\\/", "</"))
        for k, i in self.reg["indicators"].items():
            self.assertEqual(len(c["inds"][k]["guides"]), len(i["guides"]))
            for f in ("mechanism", "prompt", "caution", "what"):
                self.assertTrue(c["inds"][k][f], (k, f))
        self.assertTrue(c["method"]["guides"])


class Hindi(unittest.TestCase):
    def setUp(self):
        self.reg = json.load(open(os.path.join(ROOT, "config", "economy_indicators.json"), encoding="utf-8"))
        self.hi = json.load(open(os.path.join(ROOT, "config", "economy_indicators.hi.json"), encoding="utf-8"))

    def test_hindi_text_is_complete(self):
        be.check_complete(self.reg, self.hi)                       # raises if anything is missing

    def test_incomplete_hindi_is_refused(self):
        broken = json.loads(json.dumps(self.hi))
        del broken["indicators"]["gdp"]["caution"]
        with self.assertRaises(SystemExit):
            be.check_complete(self.reg, broken)

    def test_hindi_page_links_hindi_guides_and_has_no_english_prose(self):
        body = be.render(self.reg, be.guide_titles("hi"), self.hi, "hi")
        self.assertEqual(body.count('class="econ-card"'), len(self.reg["indicators"]))
        self.assertIn('https://guides.fundyourfreedom.in/hi/', body)
        self.assertNotIn('href="/guides/', body)
        self.assertNotIn('/hi/guides/', body)
        for phrase in ("Education, not advice", "Read the guide", "How to read this tile", "Watch for"):
            self.assertNotIn(phrase, body)

    def test_overrides_only_for_guides_that_exist(self):
        for slug in self.hi.get("title_overrides", {}):
            self.assertIn(slug, be.guide_titles("hi"))

    def test_units_travel_in_the_content_json_for_the_script(self):
        body = be.render(self.reg, be.guide_titles("hi"), self.hi, "hi")
        self.assertIn("₹ प्रति अमेरिकी डॉलर", body)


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
            self.assertIn(self.reg_kind(k), ("macro_csv", "repo_rate", "amfi", "rbi_mmo", "mospi_cpi", "mospi_wpi", "extracted", "derived_real_repo", "rbi_weekly", "rbi_weekly_spread", "rbi_weekly_minus_macro", "cpi2024_core", "mospi_nas", "flows_csv"))

    def reg_kind(self, k):
        return json.load(open(ed.REG, encoding="utf-8"))["indicators"][k]["feed"]["kind"]


if __name__ == "__main__":
    unittest.main()


class MospiFeeds(unittest.TestCase):
    def test_cpi_and_wpi_entries(self):
        import csv, tempfile
        from datetime import date
        from scripts import economy_data as ed
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "data", "economy"))
            with open(os.path.join(d, "data", "economy", "cpi_allindia.csv"), "w", newline="") as f:
                w = csv.writer(f); w.writerow(["year", "month", "group", "subgroup", "index", "inflation", "status", "series"])
                for i, (y, m) in enumerate([(2025, 10), (2025, 11), (2025, 12)]):
                    w.writerow([y, f"{m:02d}", "General", "General Index (All Groups)", 190 + i, 0.25 + i * 0.1, "F", "Current"])
                    w.writerow([y, f"{m:02d}", "Consumer Food Price", "Consumer Food Price-Overall", 200, -2.0 - i, "F", "Current"])
            with open(os.path.join(d, "data", "economy", "wpi_headline.csv"), "w", newline="") as f:
                w = csv.writer(f); w.writerow(["year", "month", "majorgroup", "group", "index", "base_year"])
                w.writerow([2025, "04", "Wholesale price index", "", 160, "2011-12"]); w.writerow([2026, "04", "Wholesale price index", "", 168, "2011-12"])
                w.writerow([2026, "04", "Primary articles", "", 999, "2011-12"])
            old = ed.ROOT; ed.ROOT = d
            try:
                h = ed.cpi_entry({"feed": {"group": "General"}}, date(2026, 1, 5))
                self.assertEqual(h["value"], 0.5); self.assertEqual(h["asof"], "2025-12-31"); self.assertEqual(h["chg_1m"], 0.1)
                fd = ed.cpi_entry({"feed": {"group": "Consumer Food Price", "subgroup_ends": "Overall"}}, date(2026, 1, 5))
                self.assertEqual(fd["value"], -4.0)
                self.assertTrue(ed.cpi_entry({"feed": {"group": "General"}}, date(2026, 12, 13))["stale"])
                w = ed.wpi_entry({}, date(2026, 5, 20))
                self.assertEqual(w["value"], 5.0); self.assertFalse(w["stale"])
            finally:
                ed.ROOT = old


class ExtractedMerge(unittest.TestCase):
    def test_verified_figures_extend_the_series_and_fill_pending_cards(self):
        import csv, tempfile
        from datetime import date
        from scripts import economy_data as ed
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "data", "economy"))
            with open(os.path.join(d, "data", "economy", "cpi_allindia.csv"), "w", newline="") as f:
                w = csv.writer(f); w.writerow(["year", "month", "group", "subgroup", "index", "inflation", "status", "series"])
                w.writerow([2025, "12", "General", "G", 190, 1.33, "F", "Current"])
            with open(os.path.join(d, "data", "economy", "extracted.csv"), "w", newline="") as f:
                w = csv.writer(f); w.writerow(["indicator", "period", "value", "unit", "source_url", "quote", "checks", "model", "fetched_at", "parser"])
                w.writerow(["cpi_headline", "2026-10", 6.09, "%", "https://pib.gov.in/PressReleasePage.aspx?PRID=1", "q", "c", "m", "2026-12-13T00:00Z", "p"])
                w.writerow(["gst", "2026-11", 2.16548, "L", "https://pib.gov.in/PressReleasePage.aspx?PRID=2", "q", "c", "m", "2026-12-13T00:00Z", "p"])
            old = ed.ROOT; ed.ROOT = d
            try:
                c = ed.cpi_entry({"_id": "cpi_headline", "feed": {"group": "General"}}, date(2026, 12, 13))
                self.assertEqual(c["value"], 6.1); self.assertEqual(c["asof"], "2026-10-31"); self.assertIn("PRID=1", c["source_url"])
                g = ed.extracted_entry({"_id": "gst", "feed": {"decimals": 2}}, date(2026, 12, 13))
                self.assertEqual(g["value"], 2.17); self.assertFalse(g["stale"])
                self.assertIsNone(ed.extracted_entry({"_id": "iip", "feed": {}}, date(2026, 12, 13)))
            finally:
                ed.ROOT = old


class RealRepo(unittest.TestCase):
    def test_repo_in_force_at_month_end(self):
        import scripts.economy_data as d
        rows = [("2025-06-06", 5.5), ("2025-12-05", 5.25)]
        self.assertEqual(d.repo_on(rows, "2025-11-30"), 5.5)
        self.assertEqual(d.repo_on(rows, "2025-12-31"), 5.25)
        self.assertIsNone(d.repo_on(rows, "2025-01-31"))


class YieldGap(unittest.TestCase):
    def test_us_on_uses_last_close_within_four_days_only(self):
        import economy_data as ed
        s = [("2026-12-01", 4.0), ("2026-12-03", 4.2)]
        self.assertEqual(ed.us_on(s, "2026-12-04"), 4.2)
        self.assertEqual(ed.us_on(s, "2026-12-03"), 4.2)
        self.assertIsNone(ed.us_on(s, "2026-12-20"))
        self.assertIsNone(ed.us_on(s, "2026-11-30"))


class TestGateAndMissing(unittest.TestCase):
    def test_no_page_links_the_pdfs_directly(self):
        import glob
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for f in glob.glob(os.path.join(root, "public", "**", "*.html"), recursive=True) + glob.glob(os.path.join(root, "public", "*.js")):
            self.assertNotIn("booklet-latest", open(f, encoding="utf-8").read(), f)

    def test_missing_report_lists_only_what_is_absent(self):
        import economy_data as ed
        reg = {"indicators": {"a": {"title": "A", "feed": {"kind": "x"}}, "sip": {"title": "SIP", "feed": {"kind": "extracted"}}}}
        out = {"generated": "t", "indicators": {"a": {"asof": "2026-01-01"}}}
        txt = ed.missing_report(reg, out)
        self.assertIn("- sip:", txt)
        self.assertNotIn("- a:", txt)
        self.assertIn("Not available yet: 1", txt)


class TestLinks(unittest.TestCase):
    def test_corr_and_changes(self):
        import economy_links as el
        x = {str(i): float(i) for i in range(40)}
        self.assertEqual(el.corr(x, x)[0], 1.0)
        self.assertEqual(el.corr(x, {k: -v for k, v in x.items()})[0], -1.0)
        self.assertEqual(el.corr({"a": 1.0}, {"a": 2.0}), (None, 0))

    def test_rebase_starts_at_100_and_skips_gaps(self):
        import economy_links as el
        self.assertEqual(el.rebase({"2020-01": 50.0, "2020-03": 100.0}, ["2020-01", "2020-02", "2020-03"]), [100.0, None, 200.0])

    def test_text_exists_in_both_languages_for_every_panel_and_guides_exist(self):
        import economy_links as el, json
        cfg = json.load(open(os.path.join(el.ROOT, "config", "economy_links.json"), encoding="utf-8"))
        for pid in cfg["en"]["panels"]:
            for k in ("title", "idea", "read"):
                self.assertTrue(cfg["hi"]["panels"][pid][k], (pid, k))
        for lang in ("en", "hi"):
            for k in cfg["en"]["labels"]:
                self.assertIn(k, cfg[lang]["labels"])
            for k in cfg["en"]["ui"]:
                self.assertIn(k, cfg[lang]["ui"])
        be.links_text("en", be.guide_titles("en"), "https://guides.fundyourfreedom.in/")

    def test_no_forbidden_words_in_section_text(self):
        import economy_links as el
        raw = open(os.path.join(el.ROOT, "config", "economy_links.json"), encoding="utf-8").read().lower()
        for w in ("bullish", "bearish", "aggressive", "overheated", "cheap", "expensive", "sentiment", "signal", "buy ", "sell "):
            self.assertNotIn(w, raw, w)
