import hashlib, json, os, re, subprocess, unittest
ROOT = os.path.join(os.path.dirname(__file__), "..")
CATS = json.load(open(os.path.join(ROOT, "config", "debt_categories.json"), encoding="utf-8"))
HELD = json.load(open(os.path.join(ROOT, "data", "debt", "durations.json"), encoding="utf-8"))
BANNED = re.compile(r"\b(bullish|bearish|aggressive|overheated|cheap|expensive|sentiment|signal|recommend\w*|guarantee\w*|safe|safest|best|should|will|shall)\b", re.I)
class Data(unittest.TestCase):
    def test_seventeen_unique_categories(self):
        ids = [c["id"] for c in CATS["categories"]]
        self.assertEqual(len(ids), 17); self.assertEqual(len(set(ids)), 17)

    def test_fields_and_ranges(self):
        for c in CATS["categories"]:
            for f in ("name", "rule", "md_text", "irisk", "crisk", "prc", "riskometer", "road"):
                self.assertTrue(c[f], c["id"])
            self.assertLessEqual(c["md_lo"], c["md_hi"]); self.assertTrue(0 <= c["corp_share"] <= 1)

    def test_snapshot_consistent(self):
        ids = {c["id"] for c in CATS["categories"]}
        self.assertTrue(set(HELD["durations"]) <= ids)
        self.assertEqual(set(HELD["not_in_source"]), ids - set(HELD["durations"]))
        for d in HELD["durations"].values():
            self.assertTrue(0 <= d < 15)

    def test_no_scheme_or_amc_names(self):
        blob = json.dumps(HELD) + json.dumps(CATS) + open(os.path.join(ROOT, "public", "debt", "index.html"), encoding="utf-8").read()
        self.assertNotRegex(blob.lower(), r"\b(nippon|hdfc|icici|sbi|kotak|aditya birla)\b")

    def test_page_wording(self):
        t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", open(os.path.join(ROOT, "public", "debt", "index.html"), encoding="utf-8").read(), flags=re.S)
        main = re.search(r"<main>(.*)</main>", t, re.S).group(1)
        text = re.sub(r"<[^>]+>", " ", main)
        self.assertIsNone(BANNED.search(text), BANNED.search(text))
        js = open(os.path.join(ROOT, "public", "debt", "debt.js"), encoding="utf-8").read()
        strings = " ".join(re.findall(r'"([^"]{20,})"', js))
        self.assertIsNone(BANNED.search(strings), BANNED.search(strings))
        self.assertIn("Education, not advice", text)


class Maths(unittest.TestCase):
    def js(self, expr):
        code = "const L=require('./public/debt/debt.js');console.log(JSON.stringify(" + expr + "))"
        return json.loads(subprocess.check_output(["node", "-e", code], cwd=ROOT))

    def test_rate_effect(self):
        r = self.js("L.scenario({md:3,dyBp:100,share:0})")
        self.assertAlmostEqual(r["rate"], -0.03 + 0.5 * 12 * 0.0001, places=9)
        self.assertEqual(set(r), {"rate", "spread", "price"})

    def test_spread_only_on_credit_share(self):
        self.assertEqual(self.js("L.scenario({md:5,dyBp:0,dsBp:200,share:0})")["spread"], 0)
        self.assertAlmostEqual(self.js("L.scenario({md:5,dyBp:0,dsBp:200,share:0.5})")["spread"], -0.05, places=9)

    def test_down_move_gains(self):
        self.assertGreater(self.js("L.scenario({md:5,dyBp:-100})")["price"], 0)

    def test_bond_pulls_to_par(self):
        p = self.js("L.pullToPar(7.5,9,5)")
        self.assertAlmostEqual(p[-1], 100, places=6); self.assertTrue(all(p[i] < p[i + 1] for i in range(5)))

    def test_credit(self):
        r = self.js("L.credit({share:8,lossPct:50,md:3,downShare:10,jumpBp:100,yieldPct:8})")
        self.assertAlmostEqual(r["defaultHit"], 0.04, places=9); self.assertAlmostEqual(r["downgradeHit"], 0.003, places=9)


class NoYields(unittest.TestCase):
    """The page shows no yield for any category or index, and nothing in the build can bring one back."""

    def read(self, *p):
        return open(os.path.join(ROOT, *p), encoding="utf-8").read()

    def test_page_has_no_yield_figures(self):
        page = self.read("public", "debt", "index.html")
        data = json.loads(re.search(r'<script id="debtData" type="application/json">(.*?)</script>', page, re.S).group(1))
        self.assertEqual(set(data), {"categories", "durations", "notes"})
        self.assertNotRegex(page, r"(?i)yield to maturity|indicative|after holding|Yields dated|band_bp|ytm|<span>Yield</span>")

    def test_script_works_out_no_after_holding_result(self):
        self.assertNotRegex(self.read("public", "debt", "debt.js"), r"after \" \+|S\.months|DATA\.yields|\blMo\b")

    def test_assets_are_versioned(self):
        page = self.read("public", "debt", "index.html")
        for name in ("debt.css", "debt.js"):
            with open(os.path.join(ROOT, "public", "debt", name), "rb") as f:
                self.assertIn(f"/debt/{name}?v={hashlib.sha1(f.read()).hexdigest()[:8]}", page)

    def test_no_yield_data_or_job(self):
        self.assertFalse(os.path.exists(os.path.join(ROOT, "data", "debt", "yields.json")))
        self.assertFalse(os.path.exists(os.path.join(ROOT, ".github", "workflows", "debt-yields.yml")))
        self.assertNotRegex(json.dumps(HELD["durations"]), r"\[|ytm")


if __name__ == "__main__":
    unittest.main()
