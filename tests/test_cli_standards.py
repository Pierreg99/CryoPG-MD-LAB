"""Exercise the CLI public contract in subprocesses."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class StandardsCLITests(unittest.TestCase):
    def invoke(self, source, *args):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "doc.md"
            path.write_text(source, encoding="utf-8")
            return subprocess.run([sys.executable, "-m", "packages.cli", str(path), *args],
                                  capture_output=True, text=True, timeout=10)

    def test_commonmark(self):
        result = self.invoke("**Grüße**", "--mode", "commonmark")
        self.assertEqual(result.returncode, 0)
        self.assertIn("<strong>Grüße</strong>", result.stdout)

    def test_gfm_table(self):
        result = self.invoke("| a |\n| --- |\n| b |", "--mode", "gfm")
        self.assertEqual(result.returncode, 0)
        self.assertIn("<table>", result.stdout)

    def test_lint_warning(self):
        result = self.invoke("# Title\n### Jump", "--lint")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)[0]["code"], "heading-jump")

    def test_lint_clean(self):
        result = self.invoke("# Title\n## Next", "--lint")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), [])
