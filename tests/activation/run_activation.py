#!/usr/bin/env python3
"""Measure which skill each activation prompt triggers, in headless Claude Code sessions.

Builds the skills, prepares a test campaign folder (fixtures, module, a generated
PDF, srd/), then runs every prompt of prompts.json with `claude -p` in a fresh
copy of that folder. Sessions stop after a few turns: only the first skill
loaded matters. Writes results.md next to this file.

Usage: python tests/activation/run_activation.py [--jobs 6] [--only dm-table]
Needs the Claude Code CLI, signed in. Each prompt is one short session on the
user's account.
"""
import argparse
import concurrent.futures as cf
import datetime
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MAX_TURNS = "4"


def make_workspace(base):
    subprocess.run([sys.executable, str(ROOT / ".github/scripts/build.py"), "--out",
                    str(base / ".claude/skills")], check=True, capture_output=True)
    for f in (ROOT / "tests/fixtures/campaign").glob("*.md"):
        shutil.copy(f, base)
    module = ROOT / "tests/fixtures/module/thornbury-affair.md"
    shutil.copy(module, base)
    shutil.copytree(ROOT / "srd", base / "srd")
    spec = importlib.util.spec_from_file_location("pdfhelper", ROOT / "tests/unit/test_extract_pdf.py")
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    lines = [l for l in module.read_text(encoding="utf-8").splitlines()
             if l and not l.startswith(("<!--", "#", "Source:"))]
    pages = [[l[:80].translate(str.maketrans("", "", "()\\’“”–")) for l in lines[i:i + 6]]
             for i in range(0, len(lines), 6)]
    helper.make_pdf(base / "thornbury-affair.pdf", pages)


def first_skill(stdout):
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") != "assistant":
            continue
        for c in event["message"].get("content", []):
            if c.get("type") == "tool_use" and c.get("name") == "Skill":
                return c.get("input", {}).get("skill", "?")
    return "none"


def outcome(stdout):
    skill = first_skill(stdout)
    if skill != "none":
        return skill
    results = [json.loads(l) for l in stdout.splitlines() if l.startswith("{") and '"result"' in l]
    results = [r for r in results if r.get("type") == "result"]
    if not results:
        return "error: no result"
    # usage limit and expired login also end without a skill; running out of turns is a real "none"
    if results[-1].get("is_error") and results[-1].get("subtype") != "error_max_turns":
        return "error: " + str(results[-1].get("result", ""))[:80]
    return "none"


def run(workspace, prompt, scratch):
    folder = pathlib.Path(tempfile.mkdtemp(dir=scratch))
    shutil.copytree(workspace, folder, dirs_exist_ok=True)
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--no-session-persistence", "--max-turns", MAX_TURNS,
           "--allowedTools", "Read", "Glob", "Grep", "Skill",
           "--disallowedTools", "WebSearch", "WebFetch", "Write", "Edit"]
    try:
        proc = subprocess.run(cmd, cwd=folder, capture_output=True, text=True, encoding="utf-8",
                              timeout=600, stdin=subprocess.DEVNULL)
        return outcome(proc.stdout)
    except subprocess.TimeoutExpired:
        return "error: timeout"
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--only", help="test only this skill")
    args = parser.parse_args()
    prompts = {k: v for k, v in json.loads((HERE / "prompts.json").read_text(encoding="utf-8")).items()
               if not k.startswith("_") and (not args.only or k == args.only)}

    scratch = pathlib.Path(tempfile.mkdtemp(prefix="dm-activation-"))
    try:
        workspace = scratch / "workspace"
        workspace.mkdir()
        make_workspace(workspace)
        jobs = [(skill, kind, p) for skill, sets in prompts.items()
                for kind in ("positive", "negative") for p in sets[kind]]
        with cf.ThreadPoolExecutor(args.jobs) as pool:
            got = list(pool.map(lambda j: run(workspace, j[2], scratch), jobs))
    finally:
        shutil.rmtree(scratch, ignore_errors=True)

    rows, summary = [], []
    for skill in prompts:
        res = [(kind, p, g) for (s, kind, p), g in zip(jobs, got) if s == skill]
        pos = [g == skill for kind, _, g in res if kind == "positive"]
        neg = [g == skill for kind, _, g in res if kind == "negative"]
        summary.append(f"| {skill} | {sum(pos)}/{len(pos)} ({100 * sum(pos) // max(len(pos), 1)}%) "
                       f"| {sum(neg)}/{len(neg)} |")
        for kind, p, g in res:
            ok = (g == skill) == (kind == "positive")
            rows.append(f"| {skill} | {kind} | {'ok' if ok else 'FAIL'} | {g} | {p.replace('|', '/')} |")
    report = "\n".join([
        f"# Activation results — {datetime.date.today().isoformat()}", "",
        "Thresholds: positives ≥ 90% activate the skill; 0 of 5 negatives activate it.", "",
        "| Skill | Positives activating | Negatives activating |", "| --- | --- | --- |", *summary, "",
        "| Skill | Kind | Result | First skill loaded | Prompt |", "| --- | --- | --- | --- | --- |", *rows, ""])
    (HERE / "results.md").write_text(report, encoding="utf-8")
    print("\n".join(summary))
    errors = [g for g in got if g.startswith("error")]
    if errors:
        print(f"{len(errors)} run(s) failed: {sorted(set(errors))}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
