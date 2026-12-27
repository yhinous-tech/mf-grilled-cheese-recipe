import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "main.py")
sys.path.insert(0, ROOT)
import main  # noqa: E402

EXPECTED = (
    "Spread mayo on the outside of two thick sourdough slices, fill with 1/2 cup grated sharp cheddar "
    "and 1/4 cup gruy\u00e8re plus a pinch of mustard powder, cook covered on low 4 min a side until deep gold."
)


class TestEntry(unittest.TestCase):
    def run_script(self, output_dir):
        env = os.environ.copy()
        env["MAKEFUN_OUTPUT_DIR"] = output_dir
        return subprocess.run(
            [sys.executable, SCRIPT],
            env=env,
            capture_output=True,
            text=True,
        )

    def test_writes_exact_line_with_single_newline(self):
        self.assertEqual(main.LINE, EXPECTED)
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "nested", "out")
            result = self.run_script(out_dir)
            self.assertEqual(result.returncode, 0, result.stderr)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, encoding="utf-8", newline="") as f:
                content = f.read()
            self.assertEqual(content, EXPECTED + "\n")
            self.assertLessEqual(len(EXPECTED), 200)

    def test_second_run_overwrites_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "out")
            result = self.run_script(out_dir)
            self.assertEqual(result.returncode, 0, result.stderr)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write("stale content\nmore lines\n")
            result = self.run_script(out_dir)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(path, encoding="utf-8", newline="") as f:
                content = f.read()
            self.assertEqual(content, EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main()
