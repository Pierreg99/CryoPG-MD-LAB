import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class CLITests(unittest.TestCase):
    def invoke(self, path):
        return subprocess.run([sys.executable, "-m", "packages.cli", str(path)],
                              capture_output=True, text=True, timeout=10)
    def test_render_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "sample.md"
            p.write_text("# Grüsse\n<script>", encoding="utf-8")
            result = self.invoke(p)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout.strip(), "<h1>Grüsse</h1>\n<p>&lt;script&gt;</p>")
    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(self.invoke(Path(directory) / "missing.md").returncode, 2)
    def test_input_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "large.md"
            p.write_bytes(b"x" * 1_000_001)
            result = self.invoke(p)
            self.assertEqual(result.returncode, 2)
            self.assertIn("input exceeds", result.stderr)
    def test_invalid_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "invalid.md"
            p.write_bytes(b"\xff")
            self.assertEqual(self.invoke(p).returncode, 2)
