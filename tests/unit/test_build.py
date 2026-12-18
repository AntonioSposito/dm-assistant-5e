import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".github/scripts/build.py"
spec = importlib.util.spec_from_file_location("build", SCRIPT)
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class Build(unittest.TestCase):
    def test_rules_go_after_title(self):
        text = "---\nname: x\n---\n\n# x\n\nBody.\n"
        out = build.insert_rules(text, "## Critical\n\n1. Rule.\n")
        self.assertEqual(out, "---\nname: x\n---\n\n# x\n\n## Critical\n\n1. Rule.\n\nBody.\n")

    def test_no_frontmatter_rejected(self):
        with self.assertRaises(ValueError):
            build.insert_rules("# x\n", "rules")

    def test_full_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "dist"
            result = subprocess.run([sys.executable, str(SCRIPT), "--out", str(out)],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr)
            rules = (ROOT / "shared/grounding-rules.md").read_text(encoding="utf-8").strip()
            for skill in ("dm-prep", "dm-recap", "dm-sources", "dm-table"):
                text = (out / skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\nname: " + skill), skill)
                self.assertIn(rules, text)
            for skill in ("dm-prep", "dm-recap", "dm-table"):
                self.assertTrue((out / skill / "scripts/check_citations.py").exists(), skill)
            self.assertFalse(list(out.rglob("__pycache__")))


if __name__ == "__main__":
    unittest.main()
