import unittest
from scripts import gemini_models as g


class Models(unittest.TestCase):
    def setUp(self):
        self.cfg = g.load()

    def test_every_script_role_exists(self):
        for roles in self.cfg["script_role_defaults"].values():
            for r in roles.values():
                self.assertIn(r, self.cfg["roles"])

    def test_free_by_default_and_extractor_always_free(self):
        self.assertEqual(g.models_for("writer", self.cfg), self.cfg["default_models"]["free"])
        self.assertEqual(g.models_for("extractor", self.cfg, use_paid=True), self.cfg["default_models"]["free"])

    def test_paid_when_switched_on(self):
        self.assertEqual(g.models_for("writer", self.cfg, use_paid=True), self.cfg["default_models"]["paid"])

    def test_capability_filter_and_override(self):
        cfg = {**self.cfg, "capabilities": {"gemini-3.5-flash-lite": ["json"]}}
        self.assertEqual(g.models_for("extractor", cfg), ["gemini-3.1-flash-lite"])
        cfg["roles"] = {**cfg["roles"], "writer": {**cfg["roles"]["writer"], "models": {"free": ["x"], "paid": ["y"]}}}
        self.assertEqual(g.models_for("writer", cfg), ["x"])

    def test_unknown_role(self):
        with self.assertRaises(KeyError):
            g.models_for("nope", self.cfg)


if __name__ == "__main__":
    unittest.main()
