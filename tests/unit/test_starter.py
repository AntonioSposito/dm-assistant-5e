import importlib.util
import pathlib
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("starter", ROOT / ".github/scripts/starter.py")
starter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(starter)


class Starter(unittest.TestCase):
    def test_kit_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = starter.build("9.9.9", pathlib.Path(tmp))
            self.assertEqual(path.name, "campaign-starter-9.9.9.zip")
            with zipfile.ZipFile(path) as z:
                names = set(z.namelist())
                instructions = z.read("campaign-starter/project-instructions.txt").decode("utf-8")
                start = z.read("campaign-starter/START-HERE.txt").decode("utf-8")
        files = {n.split("/", 2)[2] for n in names if n.startswith("campaign-starter/project-files/")}
        self.assertIn("00_sources.md", files)
        self.assertIn("05_journal.md", files)
        self.assertNotIn("project_instructions.md", files)
        self.assertEqual(sum(f.startswith("system-reference-document") for f in files),
                         len(list((ROOT / "srd").glob("*.md"))))
        self.assertIn("campaign-starter/NOTICE", names)
        self.assertTrue(instructions.startswith("This Project is the memory of the CAMPAIGN NAME"))
        self.assertIn("9.9.9", start)


if __name__ == "__main__":
    unittest.main()
