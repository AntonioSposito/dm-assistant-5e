import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/dm-recap/scripts/check_leaks.py"
CAMPAIGN = ROOT / "tests/fixtures/campaign"
spec = importlib.util.spec_from_file_location("check_leaks", SCRIPT)
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

FILES = [CAMPAIGN / f for f in ("02_npcs.md", "04_plots_secrets.md", "05_journal.md")]


def leaks(player_text, files=FILES):
    secrets, words, phrases = cl.load_secrets(files)
    return [(kind, term) for _, kind, term, _ in cl.find_leaks(player_text, secrets, words, phrases)]


class CheckLeaks(unittest.TestCase):
    def test_public_text_passes(self):
        text = ("Mira Holt gave you a free room at the Gilded Goose. [F01 §Session 3]\n"
                "Captain Rennick refused to show you the ledger, and Baron Aldric Voss was mentioned.\n")
        self.assertEqual(leaks(text), [])

    def test_secret_phrase_found(self):
        found = leaks("Rumour says Mira is the illegitimate daughter of Baron Aldric Voss.\n")
        self.assertIn(("phrase", "the illegitimate daughter of"), found)

    def test_secret_phrase_ignores_case_and_punctuation(self):
        found = leaks("They say: TAKES SILVER, from the Ashen Hand!\n")
        self.assertIn(("phrase", "takes silver from the"), found)

    def test_secret_only_name_found(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "npcs.md"
            path.write_text("## Old Tamsin\n- Secrets: [DM SECRET] she serves Lady Morwen.\n",
                            encoding="utf-8")
            self.assertEqual(leaks("A letter signed by Morwen.\n", [path]),
                             [("name", "morwen")])
            # a name that opens the secret sentence is not taken as a name
            path.write_text("- [DM SECRET] Morwen pays her.\n", encoding="utf-8")
            self.assertEqual(leaks("Morwen\n", [path]), [])

    def test_marker_in_player_text(self):
        self.assertIn(("marker", "[DM SECRET]"), leaks("Note: [DM SECRET] hidden\n"))

    def test_citations_do_not_create_matches(self):
        self.assertEqual(leaks("You met the herbalist. [F02 p.9]\n"), [])

    def test_discovered_secret_passes_after_marker_removed(self):
        text = "You found a tunnel behind the mill wheel.\n"
        # the phrase is in two secrets (02_npcs.md, 04_plots_secrets.md) but is reported once
        self.assertEqual(leaks(text).count(("phrase", "tunnel behind the mill")), 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "plots.md"
            path.write_text("- The chapel's entrance is a tunnel behind the mill wheel. "
                            "[F01 §Session 3]\n", encoding="utf-8")
            self.assertEqual(leaks(text, [path]), [])

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = pathlib.Path(tmp) / "clean.md"
            dirty = pathlib.Path(tmp) / "dirty.md"
            clean.write_text("You rested at the inn.\n", encoding="utf-8")
            dirty.write_text("Rennick takes silver from the Ashen Hand.\n", encoding="utf-8")
            run = lambda *a: subprocess.run([sys.executable, str(SCRIPT), *map(str, a)],
                                            capture_output=True, text=True).returncode
            self.assertEqual(run(clean, *FILES), 0)
            self.assertEqual(run(dirty, *FILES), 1)
            self.assertEqual(run(pathlib.Path(tmp) / "missing.md", *FILES), 2)


if __name__ == "__main__":
    unittest.main()
