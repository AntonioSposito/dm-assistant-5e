#!/usr/bin/env python3
"""Build the installable skills into plugins/dm-assistant-5e/skills/.

The output is committed: the marketplace installs the plugin from it, and CI fails
if it is not up to date. For each skill in skills/:
  - copy the folder to <out>/<skill>/ (without __pycache__);
  - insert shared/grounding-rules.md into SKILL.md, right after its first # heading
    (or after the frontmatter if there is none);
  - copy every scripts/NAME.py that SKILL.md mentions but the skill lacks, from the
    one skill that has it (e.g. check_citations.py from dm-prep).

Usage: python .github/scripts/build.py [--out plugins/dm-assistant-5e/skills]
Exit codes: 0 built, 1 a skill is malformed or a mentioned script exists nowhere.
Standard library only, no network; writes only inside the output folder.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT_REF = re.compile(r"scripts/([\w.-]+\.py)")


def insert_rules(skill_md, rules):
    """Return SKILL.md text with the rules inserted; raise ValueError if no frontmatter."""
    m = re.match(r"---\n.*?\n---\n", skill_md, re.S)
    if not m:
        raise ValueError("SKILL.md has no frontmatter")
    head, body = skill_md[:m.end()], skill_md[m.end():]
    title = re.match(r"\s*# .*\n", body)
    cut = title.end() if title else 0
    return head + body[:cut] + "\n" + rules.strip() + "\n\n" + body[cut:].lstrip("\n")


def build(out):
    rules = (ROOT / "shared/grounding-rules.md").read_text(encoding="utf-8")
    skills = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
    owners = {}  # script name -> skills that contain it
    for skill in skills:
        for script in (skill / "scripts").glob("*.py"):
            owners.setdefault(script.name, []).append(script)

    if out.exists():
        shutil.rmtree(out)
    errors = []
    for skill in skills:
        target = out / skill.name
        shutil.copytree(skill, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        try:
            (target / "SKILL.md").write_text(insert_rules(text, rules), encoding="utf-8", newline="\n")
        except ValueError as e:
            errors.append(f"{skill.name}: {e}")
            continue
        for name in sorted(set(SCRIPT_REF.findall(text))):
            if (target / "scripts" / name).exists():
                continue
            sources = owners.get(name, [])
            if len(sources) != 1:
                errors.append(f"{skill.name}: scripts/{name} is mentioned but found in "
                              f"{len(sources)} skills, expected 1")
                continue
            (target / "scripts").mkdir(exist_ok=True)
            shutil.copy2(sources[0], target / "scripts" / name)
            print(f"{skill.name}: copied scripts/{name} from {sources[0].parent.parent.name}")
        print(f"built {target}")
    return errors


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=str(ROOT / "plugins/dm-assistant-5e/skills"))
    errors = build(pathlib.Path(parser.parse_args().out))
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
