import contextlib, copy, io, json, os, shutil, sys, tempfile, unittest
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import mpc_capture as mc, mpc_calendar as cal, mpc_policy as mp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "2026-12-04"
RES = "Resolution of the Monetary Policy Committee (MPC) December 2 to 4, 2026. The quantum and duration of the tightening cycle is unknown at this juncture. orderly adjustments"
GOV = "Governor’s Statement: December 4, 2026. We are committed to orderly adjustments."
DEV = "Statement on Developmental and Regulatory Policies December 4, 2026."
MIN = "Minutes of the Monetary Policy Committee Meeting, December 2 to 4, 2026. Dr. Nagesh Kumar said ..."


MENU = "Home About Us Functions Monetary Policy Press Releases Speeches Publications Data Careers Contact " * 25   # site menus before the title


class Fake:
    def __init__(self, pages, index=True): self.pages, self.calls, self.index = pages, 0, index
    def __call__(self, url, raw=False):
        if raw:
            return "".join(f'<a href="BS_PressReleaseDisplay.aspx?prid={n}">x</a>' for n in self.pages) if self.index else ""
        t = self.pages.get(int(url.rsplit("=", 1)[1]), "Press Releases. No release with this number.")   # RBI answers 200 for any number
        return MENU + t


class Capture(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        os.makedirs(self.root + "/config"); os.makedirs(self.root + "/data/policy")
        shutil.copy(REPO + "/config/mpc_calendar.json", self.root + "/config/")
        shutil.copy(REPO + "/config/mpc_settings.json", self.root + "/config/")
        shutil.copy(REPO + "/config/release_calendar.json", self.root + "/config/")
        for i in ("2026-08-05", "2026-10-07"):
            shutil.copy(f"{REPO}/data/policy/{i}.json", self.root + "/data/policy/")
        self.good = json.load(open(f"{REPO}/data/policy/{D}.json"))
        self.asked = 0
        self.full = Fake({64116: RES, 64117: GOV, 64118: DEV})

    def tearDown(self): shutil.rmtree(self.root)

    def ask_ok(self, prompt):
        self.asked += 1
        return "fake-model", json.dumps({"policy": self.good, "prev_followup": [{"text": "CPI rose to 6.1% in October.", "ref": "Dec 2026 Resolution para 6"}]})

    def run_day(self, day, fetch, ask=None):
        with contextlib.redirect_stdout(io.StringIO()):
            return mc.main(["--today", day], fetch=fetch, root=self.root, ask=ask or self.ask_ok)

    def state(self): return json.load(open(self.root + "/data/policy/state.json"))

    def test_nothing_due_before_decision(self):
        self.run_day("2026-12-03", self.full); self.assertEqual(self.asked, 0)
        self.assertFalse(os.path.exists(self.root + f"/data/policy/{D}.json"))

    def test_stores_once_then_stops(self):
        self.run_day(D, self.full); self.assertEqual(self.asked, 1)
        s = json.load(open(self.root + f"/data/policy/{D}.json"))
        self.assertEqual(s["provenance"]["method"], "gemini"); self.assertTrue(s["provenance"]["sources"][0]["sha256"])
        self.assertTrue(os.path.exists(self.root + f"/data/policy/{D}.md"))
        self.run_day("2026-12-05", self.full); self.run_day("2026-12-06", self.full)
        self.assertEqual(self.asked, 1, "the failsafe days must not call Gemini again")
        self.assertEqual(self.state()[D]["captured_on"], D)

    def test_late_page_is_picked_up_next_day(self):
        self.run_day(D, Fake({})); self.assertEqual(self.asked, 0)
        self.run_day("2026-12-05", self.full); self.assertEqual(self.asked, 1)
        self.assertEqual(self.state()[D]["captured_on"], "2026-12-05")

    def test_governor_statement_late_waits_then_goes_on_last_day(self):
        part = Fake({64116: RES})
        self.run_day(D, part); self.run_day("2026-12-05", part); self.assertEqual(self.asked, 0)
        self.run_day("2026-12-06", part); self.assertEqual(self.asked, 1)

    def test_bad_answers_are_not_stored_and_give_up_after_window(self):
        bad = copy.deepcopy(self.good); bad["watch"][0]["if_it_happens"] = "Rates will rise."
        ask = lambda p: ("fake-model", json.dumps({"policy": bad, "prev_followup": []}))
        for day in (D, "2026-12-05", "2026-12-06"):
            self.run_day(day, self.full, ask)
        self.assertFalse(os.path.exists(self.root + f"/data/policy/{D}.json"))
        self.assertTrue(self.state()[D]["gave_up"])
        self.run_day("2026-12-07", self.full, ask)   # nothing more is tried

    def test_quote_not_in_source_is_dropped_and_counted(self):
        self.run_day(D, Fake({64116: "Resolution of the Monetary Policy Committee (MPC) December 2 to 4, 2026. text", 64117: "Governor’s Statement: December 4, 2026. text"}))
        s = json.load(open(self.root + f"/data/policy/{D}.json"))
        self.assertGreaterEqual(s["provenance"]["quotes_dropped"], 4)
        self.assertEqual(s["watch"][1]["quote"], "")

    def test_followup_for_previous_policy_is_added_once(self):
        self.run_day(D, self.full)
        prev = json.load(open(self.root + "/data/policy/2026-10-07.json"))
        self.assertGreaterEqual(len(prev["followup"]), 4)   # the Oct file already had its own; not overwritten
        self.assertNotIn("CPI rose to 6.1% in October.", [f["text"] for f in prev["followup"][:1]])

    def test_minutes_lane(self):
        self.run_day(D, self.full)
        mins = lambda p: ("fake-model", json.dumps({"published": "2026-12-18", "members": [{"name": "Dr. Nagesh Kumar", "vote": "25 bps", "summary": "Favoured a smaller increase given growth risks."}]}))
        pages = Fake({64116: RES, 64117: GOV, 64118: DEV, 64200: MIN})
        self.run_day("2026-12-17", pages, mins); self.assertIsNone(json.load(open(self.root + f"/data/policy/{D}.json"))["minutes"])
        self.run_day("2026-12-18", pages, mins)
        self.assertEqual(json.load(open(self.root + f"/data/policy/{D}.json"))["minutes"]["members"][0]["name"], "Dr. Nagesh Kumar")


if __name__ == "__main__":
    unittest.main()


class Rehearsal(Capture):
    def test_rehearsal_writes_nothing_even_when_synopsis_exists(self):
        shutil.copy(f"{REPO}/data/policy/{D}.json", self.root + "/data/policy/")
        before = open(self.root + f"/data/policy/{D}.json").read()
        with contextlib.redirect_stdout(io.StringIO()):
            rc = mc.main(["--rehearse", D], fetch=self.full, root=self.root, ask=self.ask_ok)
        self.assertEqual(rc, 0); self.assertEqual(self.asked, 1)
        self.assertEqual(open(self.root + f"/data/policy/{D}.json").read(), before)
        self.assertFalse(os.path.exists(self.root + "/data/policy/state.json"))


class Discovery(Capture):
    def test_title_after_long_site_menu_is_recognised(self):
        self.assertEqual(mc.classify(MENU + RES), "resolution"); self.assertEqual(mc.classify(MENU + GOV), "governor_statement")

    def test_zero_padded_dates(self):
        self.assertTrue(mc.mentions_meeting("Press release dated Dec 04, 2026", {"start": "2026-12-02", "end": "2026-12-04", "decision": D}))

    def test_fallback_scan_finds_documents_far_after_the_last_known_release(self):
        pages = {63900 + i: None for i in range(0, 0)}
        far = Fake({64116: RES, 64117: GOV, 64118: DEV}, index=False)   # no index links; Oct minutes were 63839, Dec docs are ~280 later
        r = mc.discover({"start": "2026-12-02", "end": "2026-12-04", "decision": D}, ["resolution", "governor_statement"], far, self.root)
        self.assertEqual(sorted(r), ["governor_statement", "resolution"])

    def test_scan_does_not_start_inside_the_meetings_own_documents(self):
        shutil.copy(f"{REPO}/data/policy/{D}.json", self.root + "/data/policy/")     # rehearsal: the synopsis already exists
        far = Fake({64116: RES, 64117: GOV}, index=False)
        r = mc.discover({"start": "2026-12-02", "end": "2026-12-04", "decision": D}, ["resolution", "governor_statement"], far, self.root)
        self.assertEqual(sorted(r), ["governor_statement", "resolution"])


class Trim(unittest.TestCase):
    def test_long_quotes_are_cut_to_fifteen_words(self):
        d = {"watch": [{"quote": " ".join(f"w{i}" for i in range(30))}], "topics": {"a": {"points": [{"quote": "short one"}]}}}
        mc.trim_quotes(d)
        self.assertEqual(len(d["watch"][0]["quote"].split()), 15); self.assertEqual(d["topics"]["a"]["points"][0]["quote"], "short one")


class Prune(unittest.TestCase):
    def test_unverifiable_quotes_are_blanked_not_fatal(self):
        d = {"a": [{"quote": "orderly adjustments"}, {"quote": "made up words that are not there"}]}
        n = mc.prune_quotes(d, "committed to orderly adjustments in the rupee")
        self.assertEqual(n, 1); self.assertEqual(d["a"][0]["quote"], "orderly adjustments"); self.assertEqual(d["a"][1]["quote"], "")


class Quiet(Capture):
    def test_quiet_day_writes_no_state_file(self):
        self.run_day("2026-12-14", Fake({}))
        self.assertFalse(os.path.exists(self.root + "/data/policy/state.json"))
