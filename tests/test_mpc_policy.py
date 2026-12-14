import copy, json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import mpc_policy as mp


class Policy(unittest.TestCase):
    def setUp(self):
        self.docs = mp.load_all()

    def test_three_policies_pass_all_checks(self):
        self.assertGreaterEqual(len(self.docs), 3)
        for i, d in enumerate(self.docs):
            self.assertEqual(mp.check(d, self.docs[i - 1] if i else None), [], d["id"])

    def test_rate_path_is_consistent(self):
        d = {x["id"]: x for x in self.docs}
        self.assertEqual(d["2026-12-04"]["decision"]["repo_pct"], 6.0)
        self.assertEqual(d["2026-10-07"]["decision"]["stance"]["previous"], "Neutral")

    def test_forecast_words_are_rejected(self):
        d = copy.deepcopy(self.docs[-1]); d["watch"][0]["if_it_happens"] = "If CPI rises, rates will rise."
        self.assertTrue(any("conditional" in p or "wording" in p for p in mp.check(d)))

    def test_if_it_happens_must_be_conditional(self):
        d = copy.deepcopy(self.docs[-1]); d["watch"][0]["if_it_happens"] = "Inflation can stay high for several months more."
        self.assertTrue(any("must start with 'If'" in p for p in mp.check(d)))

    def test_quote_must_exist_in_source_text(self):
        d = copy.deepcopy(self.docs[-1])
        self.assertTrue(mp.check(d, source_text="nothing relevant here"))
        self.assertEqual(mp.check(d, source_text="The quantum and duration is unknown at this juncture. orderly adjustments"), [])

    def test_wrong_bps_is_rejected(self):
        d = copy.deepcopy(self.docs[-1]); d["decision"]["change_bps"] = 25
        self.assertTrue(any("change_bps" in p for p in mp.check(d, self.docs[-2])))

    def test_watch_must_span_topics(self):
        d = copy.deepcopy(self.docs[-1])
        for w in d["watch"]: w["topic"] = "inflation"
        self.assertTrue(any("three different topics" in p for p in mp.check(d)))

    def test_html_and_markdown_build(self):
        h = mp.render_html(self.docs)
        self.assertIn("What to watch before the next policy", h); self.assertIn("Since the previous policy", h)
        self.assertIn("Education, not advice", mp.markdown(self.docs[-1]))


if __name__ == "__main__":
    unittest.main()
