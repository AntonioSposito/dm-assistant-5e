#!/usr/bin/env python3
"""Check the marketplace and the built skills before they are published.

Reads .claude-plugin/marketplace.json, then every skills/<name>/SKILL.md of each
plugin it lists. Checks the Agent Skills frontmatter rules (the same ones as
skills-ref validate) and this project's own rules: MIT license, metadata with one
SemVer version shared by every skill and the marketplace, no angle brackets in
descriptions, no "claude"/"anthropic" in names, no game trademark in names or
descriptions, SKILL.md under 5,000 words, no README.md inside a skill.

Usage: python .github/scripts/validate.py [--root .] [--version 0.1.0]
Exit codes: 0 valid, 1 problems found (one line each on stderr).
Standard library only, no network, no writes.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIELDS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
REQUIRED = {"name", "description", "license", "compatibility", "metadata"}
META = {"author", "version", "category", "tags"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
TRADEMARK = re.compile(r"d\s*&\s*d|dungeons\s*(&|and)\s*dragons", re.I)
RESERVED = re.compile(r"claude|anthropic", re.I)
MAX_WORDS = 5000


def frontmatter(text):
    """Return (fields, body) of a SKILL.md; nested keys only one level deep, as here."""
    m = re.match(r"---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.S)
    if not m:
        raise ValueError("no frontmatter")
    fields, parent = {}, None
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        key, sep, value = line.strip().partition(":")
        if not sep:
            raise ValueError(f"not a key: value line: {line!r}")
        if line.startswith((" ", "\t")) and parent:
            fields[parent][key] = value.strip()
        elif value.strip():
            fields[key], parent = value.strip(), None
        else:
            fields[key], parent = {}, key
    return fields, text[m.end():]


def check_skill(folder, errors):
    """Validate one skill folder; return its metadata version or None."""
    where = folder.name
    skill_md = folder / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"{where}: missing SKILL.md")
        return None
    try:
        fields, body = frontmatter(skill_md.read_text(encoding="utf-8"))
    except ValueError as e:
        errors.append(f"{where}: {e}")
        return None
    if set(fields) - FIELDS:
        errors.append(f"{where}: unexpected fields {sorted(set(fields) - FIELDS)}")
    if REQUIRED - set(fields):
        errors.append(f"{where}: missing fields {sorted(REQUIRED - set(fields))}")
    name, description = fields.get("name", ""), fields.get("description", "")
    if not NAME.match(name) or len(name) > 64:
        errors.append(f"{where}: name {name!r} is not lowercase kebab-case of at most 64 characters")
    if name != folder.name:
        errors.append(f"{where}: name {name!r} does not match the folder name")
    if RESERVED.search(name):
        errors.append(f"{where}: name contains claude or anthropic")
    if not 0 < len(description) <= 1024:
        errors.append(f"{where}: description has {len(description)} characters, allowed 1-1024")
    if "<" in description or ">" in description:
        errors.append(f"{where}: description contains angle brackets")
    if TRADEMARK.search(name + " " + description):
        errors.append(f"{where}: name or description names the game trademark")
    if fields.get("license") != "MIT":
        errors.append(f"{where}: license must be MIT")
    if len(fields.get("compatibility", "")) > 500:
        errors.append(f"{where}: compatibility over 500 characters")
    meta = fields.get("metadata")
    if not isinstance(meta, dict) or META - set(meta):
        errors.append(f"{where}: metadata must have {sorted(META)}")
        meta = {}
    version = meta.get("version")
    if version is not None and not SEMVER.match(version):
        errors.append(f"{where}: metadata.version {version!r} is not MAJOR.MINOR.PATCH")
    words = len(body.split())
    if words > MAX_WORDS:
        errors.append(f"{where}: SKILL.md has {words} words, limit {MAX_WORDS}")
    for readme in folder.rglob("README.md"):
        errors.append(f"{where}: README.md not allowed inside a skill ({readme.relative_to(folder)})")
    return version


def validate(root, release=None):
    errors = []
    path = root / ".claude-plugin/marketplace.json"
    try:
        market = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return [f"marketplace.json: {e}"]
    for key in ("name", "owner", "plugins"):
        if key not in market:
            errors.append(f"marketplace.json: missing {key}")
    if not isinstance(market.get("owner"), dict) or not market["owner"].get("name"):
        errors.append("marketplace.json: owner.name is required")
    if TRADEMARK.search(json.dumps(market, ensure_ascii=False)):
        errors.append("marketplace.json: names the game trademark")
    versions = {}
    for plugin in market.get("plugins", []):
        pname, source = plugin.get("name", "?"), plugin.get("source", "")
        if RESERVED.search(pname):
            errors.append(f"plugin {pname}: name contains claude or anthropic")
        if not isinstance(source, str) or not source.startswith("./") or ".." in source:
            errors.append(f"plugin {pname}: source must be a ./ path inside the repo")
            continue
        skills = sorted(p for p in (root / source / "skills").glob("*") if p.is_dir())
        if not skills:
            errors.append(f"plugin {pname}: no skills in {source}/skills")
        versions[f"plugin {pname}"] = plugin.get("version")
        for folder in skills:
            versions[folder.name] = check_skill(folder, errors)
    found = {v for v in versions.values()}
    if len(found) > 1:
        errors.append(f"versions differ: {versions}")
    if release and found != {release}:
        errors.append(f"release {release} does not match the versions {sorted(map(str, found))}")
    return errors


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--version", help="release version: every version must equal it")
    args = parser.parse_args()
    errors = validate(pathlib.Path(args.root), args.version)
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    if errors:
        return 1
    print("OK: marketplace and skills are valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
