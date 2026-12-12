import unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hindi_vetting as h

REG = h.load_register()
def terms(text): return [f["term"] for f in h.vet_text(text, REG)]

class VetTests(unittest.TestCase):
    def test_flags_exact_word(self):
        self.assertIn("साल", terms("हर साल निवेश"))
    def test_flags_inflected_forms(self):
        self.assertIn("साल", terms("कई सालों में"))
    def test_flags_without_nukta(self):
        self.assertIn("ज़्यादा", terms("ज्यादा"))
    def test_flags_precomposed_nukta(self):
        self.assertIn("ज़्यादा", terms("ज़्यादा"))
    def test_exact_only_not_stretched(self):
        self.assertEqual(terms("अगरचे"), [])
    def test_keep_phrase_masked(self):
        self.assertEqual(terms("अवसर लागत"), [])
    def test_frontmatter_and_urls_ignored(self):
        t = "---\ntitle: \"साल\"\n---\nपाठ [लिंक](https://x.in/साल) और (/guides/साल/)\n"
        self.assertEqual(terms(t), [])
    def test_clean_text_passes(self):
        self.assertEqual(terms("फ्यूचर्स सूचकांक से ऊपर क्यों रहता है"), [])

if __name__ == "__main__":
    unittest.main()
