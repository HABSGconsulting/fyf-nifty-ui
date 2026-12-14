import copy, json, os, re, subprocess, sys, unittest
from datetime import date
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import debt_yields_ingest as di
CATS = json.load(open(os.path.join(ROOT, "config", "debt_categories.json"), encoding="utf-8"))
HELD = json.load(open(os.path.join(ROOT, "data", "debt", "yields.json"), encoding="utf-8"))
BANNED = re.compile(r"\b(bullish|bearish|aggressive|overheated|cheap|expensive|sentiment|signal|recommend\w*|guarantee\w*|safe|safest|best|should|will|shall)\b", re.I)
LABELS = {"overnight": "Overnight Fund", "liquid": "Liquid Fund", "money_market": "Money Market Fund", "ultra_short": "Ultra Short Term Fund", "low_duration": "Ultra Short to Short Term Fund",
          "short": "Short Term Fund", "medium": "Medium Term Fund", "medium_long": "Medium to Long Term Fund", "long": "Nivesh Lakshya Long Term Fund", "dynamic": "Dynamic Term Fund",
          "corporate": "Corporate Bond Fund", "credit_risk": "Credit Risk Fund", "banking_psu": "Banking and PSU Fund", "gilt": "Gilt Fund", "floater": "Floating Rate Fund"}


def raw(as_of="2026-12-15", shift=0.0):
    return {"as_of": as_of, "rows": [{"label": LABELS[k], "ytm": v[0] + shift, "md": v[1]} for k, v in HELD["categories"].items()]}


class Data(unittest.TestCase):
    def test_sixteen_unique_categories(self):
        ids = [c["id"] for c in CATS["categories"]]
        self.assertEqual(len(ids), 16); self.assertEqual(len(set(ids)), 16)

    def test_fields_and_ranges(self):
        for c in CATS["categories"]:
            for f in ("name", "rule", "md_text", "irisk", "crisk", "prc", "riskometer", "road"):
                self.assertTrue(c[f], c["id"])
            self.assertLessEqual(c["md_lo"], c["md_hi"]); self.assertTrue(0 <= c["corp_share"] <= 1)

    def test_snapshot_consistent(self):
        ids = {c["id"] for c in CATS["categories"]}
        self.assertTrue(set(HELD["categories"]) <= ids)
        self.assertEqual(set(HELD["not_in_source"]), ids - set(HELD["categories"]))
        for y, d in HELD["categories"].values():
            self.assertTrue(3 < y < 15 and 0 <= d < 15)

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
        r = self.js("L.scenario({md:3,dyBp:100,share:0,yieldPct:8,months:12})")
        self.assertAlmostEqual(r["rate"], -0.03 + 0.5 * 12 * 0.0001, places=9)
        self.assertAlmostEqual(r["carry"], 0.09, places=9)

    def test_spread_only_on_credit_share(self):
        self.assertEqual(self.js("L.scenario({md:5,dyBp:0,dsBp:200,share:0,yieldPct:8})")["spread"], 0)
        self.assertAlmostEqual(self.js("L.scenario({md:5,dyBp:0,dsBp:200,share:0.5,yieldPct:8})")["spread"], -0.05, places=9)

    def test_down_move_gains_and_no_negative_yield(self):
        self.assertGreater(self.js("L.scenario({md:5,dyBp:-100,yieldPct:7})")["price"], 0)
        self.assertEqual(self.js("L.scenario({md:5,dyBp:-1000,yieldPct:7})")["newYield"], 0)

    def test_bond_pulls_to_par(self):
        p = self.js("L.pullToPar(7.5,9,5)")
        self.assertAlmostEqual(p[-1], 100, places=6); self.assertTrue(all(p[i] < p[i + 1] for i in range(5)))

    def test_credit(self):
        r = self.js("L.credit({share:8,lossPct:50,md:3,downShare:10,jumpBp:100,yieldPct:8})")
        self.assertAlmostEqual(r["defaultHit"], 0.04, places=9); self.assertAlmostEqual(r["downgradeHit"], 0.003, places=9)


class Ingest(unittest.TestCase):
    def test_accepts_clean(self):
        new, p = di.validate(raw(), HELD, today=date(2026, 12, 20)); self.assertEqual(p, []); self.assertEqual(len(new["categories"]), 15)

    def test_rejects_future_old_unknown_jump_dupes(self):
        self.assertTrue(di.validate(raw("2027-01-01"), HELD, today=date(2026, 12, 20))[1])
        self.assertTrue(di.validate(raw("2026-12-01"), HELD, today=date(2026, 12, 20))[1])
        r = raw(); r["rows"][0]["label"] = "Mystery"; self.assertTrue(di.validate(r, HELD, today=date(2026, 12, 20))[1])
        self.assertTrue(di.validate(raw(shift=2.0), HELD, today=date(2026, 12, 20))[1])
        self.assertEqual(di.validate(raw(shift=2.0), HELD, today=date(2026, 12, 20), force=True)[1], [])
        r = raw(); r["rows"].append(copy.deepcopy(r["rows"][0])); self.assertTrue(di.validate(r, HELD, today=date(2026, 12, 20))[1])

    def test_rejects_too_few_and_bad_numbers(self):
        r = raw(); r["rows"] = r["rows"][:5]; self.assertTrue(di.validate(r, HELD, today=date(2026, 12, 20))[1])
        r = raw(); r["rows"][1]["ytm"] = "n/a"; self.assertTrue(di.validate(r, HELD, today=date(2026, 12, 20))[1])


if __name__ == "__main__":
    unittest.main()
