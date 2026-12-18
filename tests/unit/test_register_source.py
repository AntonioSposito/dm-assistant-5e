import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/dm-sources/scripts/register_source.py"
TEMPLATE = ROOT / "templates/00_sources.md"


class RegisterSource(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.registry = self.tmp / "00_sources.md"
        shutil.copy(TEMPLATE, self.registry)
        self.source = self.tmp / "module.md"
        self.source.write_text("some module text\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_script(self, *args, file=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.registry), str(file or self.source), *args],
            capture_output=True, text=True, encoding="utf-8")

    def test_appends_row_with_next_id_and_hash(self):
        result = self.run_script("--type", "PDF", "--title", "The Module", "--edition", "2024",
                                 "--priority", "2", "--date", "2026-12-18")
        self.assertEqual(result.returncode, 0, result.stderr)
        digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        last = self.registry.read_text(encoding="utf-8").splitlines()[-1]
        self.assertEqual(last, f"| F02 | PDF | The Module | module.md | 2024 | 2026-12-18 | {digest} | 2 |")

    def test_second_source_gets_next_id(self):
        self.run_script("--type", "PDF", "--title", "A")
        other = self.tmp / "other.md"
        other.write_text("different\n", encoding="utf-8")
        self.run_script("--type", "Web", "--title", "B", "--location", "https://example.com/b", file=other)
        self.assertIn("| F03 | Web | B | https://example.com/b |",
                      self.registry.read_text(encoding="utf-8"))

    def test_duplicate_hash_rejected(self):
        self.run_script("--type", "PDF", "--title", "A")
        result = self.run_script("--type", "PDF", "--title", "A again")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn("A again", self.registry.read_text(encoding="utf-8"))

    def test_duplicate_id_rejected(self):
        self.assertEqual(self.run_script("--type", "PDF", "--title", "A", "--id", "F01").returncode, 1)

    def test_pipe_in_title_escaped(self):
        self.run_script("--type", "PDF", "--title", "Odd | title")
        self.assertIn("Odd \\| title", self.registry.read_text(encoding="utf-8"))
        # the escaped pipe must not shift the hash column
        self.assertEqual(self.run_script("--type", "PDF", "--title", "Same file").returncode, 1)

    def test_web_needs_location(self):
        self.assertEqual(self.run_script("--type", "Web", "--title", "A").returncode, 2)

    def test_registry_not_ending_with_table_rejected(self):
        self.registry.write_text("# Source registry\n\nno table\n", encoding="utf-8")
        self.assertEqual(self.run_script("--type", "PDF", "--title", "A").returncode, 2)

    def test_missing_file(self):
        result = self.run_script("--type", "PDF", "--title", "A", file=self.tmp / "missing.pdf")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
