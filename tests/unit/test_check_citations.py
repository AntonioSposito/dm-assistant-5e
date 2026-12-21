import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    "check_citations", ROOT / "skills/dm-prep/scripts/check_citations.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)


class CheckCitations(unittest.TestCase):
    def lines(self, text):
        return [n for n, _ in cc.uncited(text)]

    def test_cited_forms_pass(self):
        text = (
            "The inn is old. [F02 p.4]\n\n"
            "Rennick lied. [F01 §Session 3]\n\n"
            "- Pell is a fisherman. [INVENTED]\n"
            "- The chapel's builder: Not in loaded sources.\n"
        )
        self.assertEqual(self.lines(text), [])

    def test_uncited_paragraph_and_item(self):
        text = "First paragraph [F02 p.1]\n\nSecond paragraph\nstill second.\n\n- item\n"
        self.assertEqual(self.lines(text), [3, 6])

    def test_multiline_paragraph_cited_once(self):
        self.assertEqual(self.lines("Line one\nline two [F00 p.12]\n"), [])

    def test_headings_code_and_rules_ignored(self):
        text = "# Title\n\n```\ncode\n```\n\n---\n\n## Sub [F02 p.1]\n"
        self.assertEqual(self.lines(text), [])

    def test_table_rows_checked_header_skipped(self):
        text = "| Thread | Source |\n| --- | --- |\n| A | [F01 §Session 1] |\n| B | |\n|  |  |\n"
        self.assertEqual(self.lines(text), [4])

    def test_list_continuation_joins_item(self):
        self.assertEqual(self.lines("- item\n  continued [F02 p.3]\n- other\n"), [3])

    def test_marker_lookalikes_do_not_count(self):
        self.assertEqual(self.lines("Text [F2 p.1]\n\nText [source]\n"), [1, 3])

    def test_unknown_ids_against_registry(self):
        registry = "| ID | Type |\n| --- | --- |\n| F00 | PDF |\n| F01 | Notes |\n| F02 | PDF |\n"
        known = cc.registry_ids(registry)
        self.assertEqual(known, {"F00": "PDF", "F01": "Notes", "F02": "PDF"})
        text = "Rennick lies. [F02 p.7]\n\nMira owes. [F04 §Session 1] [F01 §Session 1]\n"
        self.assertEqual(cc.unknown_ids(text, known), [(3, "F04")])

    def test_pdf_citation_needs_a_page(self):
        known = {"F01": "Notes", "F02": "PDF"}
        text = ("[F02 p.11] [F02 p.2\u20133] [F02 pp. 4-5] [F02 p.iv] [F01 \u00a7Session 1] [F04 \u00a7X]\n"
                "[F02 \u00a7Encounter] [F02 p.?] [F02]\n")
        self.assertEqual(cc.pageless(text, known),
                         [(2, "[F02 \u00a7Encounter]"), (2, "[F02 p.?]"), (2, "[F02]")])


if __name__ == "__main__":
    unittest.main()
