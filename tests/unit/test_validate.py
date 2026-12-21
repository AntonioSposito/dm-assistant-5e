import importlib.util
import json
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("validate", ROOT / ".github/scripts/validate.py")
validate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validate)

GOOD = """---
name: dm-demo
description: Does one thing for game masters. Use when asked for it.
license: MIT
compatibility: Python 3.
metadata:
  author: Someone
  version: 0.1.0
  category: tabletop-rpg
  tags: game-master
---

# dm-demo

Body.
"""


def repo(tmp, skill_md=GOOD, version="0.1.0", folder="dm-demo"):
    root = pathlib.Path(tmp)
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin/marketplace.json").write_text(json.dumps({
        "name": "m", "owner": {"name": "Someone"},
        "plugins": [{"name": "p", "source": "./plugins/p", "version": version}]}), encoding="utf-8")
    skill = root / "plugins/p/skills" / folder
    skill.mkdir(parents=True)
    (skill / "SKILL.md").write_text(skill_md, encoding="utf-8")
    return root


class Validate(unittest.TestCase):
    def errors(self, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(tmp, **kw)
            return validate.validate(root, kw.get("release"))

    def test_real_repo_is_valid(self):
        self.assertEqual(validate.validate(ROOT), [])

    def test_good_skill(self):
        self.assertEqual(self.errors(), [])

    def test_each_rule(self):
        cases = {
            "angle brackets": GOOD.replace("for it.", "for <it>."),
            "trademark": GOOD.replace("game masters", "D&D game masters"),
            "license must be MIT": GOOD.replace("license: MIT", "license: GPL"),
            "unexpected fields": GOOD.replace("license: MIT", "license: MIT\nversion: 1"),
            "MAJOR.MINOR.PATCH": GOOD.replace("version: 0.1.0", "version: 1.0"),
            "words": GOOD.replace("Body.", "word " * 5001),
            "no frontmatter": "# dm-demo\n",
        }
        for expected, text in cases.items():
            with self.subTest(expected):
                self.assertTrue(any(expected in e for e in self.errors(skill_md=text)), expected)

    def test_name_must_match_folder_and_avoid_reserved_words(self):
        self.assertTrue(any("folder name" in e for e in self.errors(folder="dm-other")))
        text = GOOD.replace("name: dm-demo", "name: claude-dm")
        self.assertTrue(any("claude or anthropic" in e for e in self.errors(skill_md=text, folder="claude-dm")))

    def test_versions_must_agree(self):
        self.assertTrue(any("versions differ" in e for e in self.errors(version="0.2.0")))
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(any("release 0.2.0" in e for e in validate.validate(repo(tmp), "0.2.0")))

    def test_readme_inside_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = repo(tmp)
            (root / "plugins/p/skills/dm-demo/README.md").write_text("x", encoding="utf-8")
            self.assertTrue(any("README.md" in e for e in validate.validate(root)))


if __name__ == "__main__":
    unittest.main()
