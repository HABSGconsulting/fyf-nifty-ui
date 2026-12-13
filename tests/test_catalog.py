import json, os, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Catalog(unittest.TestCase):
    def test_registry_is_well_formed(self):
        reg = json.load(open(os.path.join(ROOT, "config", "datasets.json"), encoding="utf-8"))
        ids = [d["id"] for d in reg["datasets"]]
        self.assertEqual(len(ids), len(set(ids)))
        for d in reg["datasets"]:
            for k in ("id", "title", "path", "format", "frequency", "source"):
                self.assertTrue(d.get(k), (d.get("id"), k))
            self.assertFalse(os.path.isabs(d["path"]))

    def test_amfi_records_carry_provenance(self):
        from scripts import economy_feeds as f
        self.assertTrue(f.PARSER_VERSION)
