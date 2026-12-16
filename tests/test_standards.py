import unittest
from packages.standards import render, validate

class StandardsTests(unittest.TestCase):
    def test_inline(self):
        self.assertIn("<strong>bold</strong>", render("**bold**"))
        self.assertIn("<em>em</em>", render("*em*"))
    def test_fence(self):
        self.assertIn("<pre><code", render("```py\nprint(1)\n```"))
    def test_list(self):
        self.assertIn("<ul>", render("- one\n- two"))
    def test_table(self):
        self.assertIn("<table>", render("| a | b |\n| --- | --- |\n| c | d |"))
    def test_strike(self):
        self.assertIn("<s>old</s>", render("~~old~~"))
    def test_commonmark_no_table(self):
        self.assertNotIn("<table>", render("| a |\n| --- |\n| b |", "commonmark"))
    def test_raw_html_escaped(self):
        self.assertNotIn("<script>", render("<script>alert(1)</script>"))
        self.assertIn("&lt;script&gt;", render("<script>alert(1)</script>"))
    def test_unsafe_link(self):
        self.assertNotIn("href=", render("[bad](javascript:alert(1))"))
    def test_preview_inert(self):
        result = render("[link](https://example.com) ![x](https://example.com/a.png)", preview=True)
        self.assertNotIn("href=", result)
        self.assertNotIn("<img", result)
    def test_validator(self):
        self.assertEqual(validate("# Title\n### Jump")[0]["line"], 2)
        self.assertEqual(validate("# Title\n## Next"), [])
    def test_limit(self):
        with self.assertRaises(ValueError):
            render("x" * 1000001)
    def test_invalid_mode(self):
        with self.assertRaises(ValueError):
            render("x", "invalid")
