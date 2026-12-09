import os
import re
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(REPO, "main.py")
OUT = "/output/entry.txt"
EXPECTED = (
    "5 stars minus one per crumb for the vacuum: it stole my dropped snacks, "
    "out-screams the doorbell, and beat my nose at hunting despite having no nose."
)


class TestEntryGate(unittest.TestCase):
    def run_prog(self):
        if os.path.exists(OUT):
            os.remove(OUT)
        r = subprocess.run([sys.executable, MAIN], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(OUT, "rb") as f:
            raw = f.read()
        return raw.decode("utf-8")

    def test_gate_chars_one_line_utf8_nonblank(self):
        text = self.run_prog()
        self.assertTrue(1 <= len(text) <= 200, len(text))
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)
        self.assertTrue(text.strip())
        self.assertEqual(text, text.strip())

    def test_star_pattern(self):
        text = self.run_prog()
        self.assertRegex(text, r"^\d stars?\b")

    def test_exact_text_deterministic(self):
        self.assertEqual(self.run_prog(), EXPECTED)
        self.assertEqual(self.run_prog(), EXPECTED)


if __name__ == "__main__":
    unittest.main(verbosity=2)
