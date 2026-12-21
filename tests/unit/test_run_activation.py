import importlib.util
import json
import pathlib
import unittest

PATH = pathlib.Path(__file__).resolve().parents[1] / "activation/run_activation.py"
spec = importlib.util.spec_from_file_location("run_activation", PATH)
ra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ra)

SKILL = {"type": "assistant", "message": {"content": [
    {"type": "tool_use", "name": "Skill", "input": {"skill": "dm-table"}}]}}


def stream(*events):
    return "\n".join(json.dumps(e) for e in events)


class Outcome(unittest.TestCase):
    def test_skill_found_even_if_session_then_fails(self):
        self.assertEqual(ra.outcome(stream(SKILL, {"type": "result", "is_error": True, "result": "limit"})), "dm-table")

    def test_usage_limit_is_an_error_not_none(self):
        out = ra.outcome(stream({"type": "result", "subtype": "success", "is_error": True, "result": "You've hit your 5-hour limit"}))
        self.assertTrue(out.startswith("error: You've hit"))

    def test_out_of_turns_is_none(self):
        self.assertEqual(ra.outcome(stream({"type": "result", "subtype": "error_max_turns", "is_error": True})), "none")

    def test_empty_output_is_an_error(self):
        self.assertEqual(ra.outcome(""), "error: no result")


if __name__ == "__main__":
    unittest.main()
