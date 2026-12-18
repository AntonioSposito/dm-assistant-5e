#!/usr/bin/env python3
"""Flag paragraphs, list items and table rows that carry no source citation.

A unit passes if it contains a citation such as [F02 p.47] or [F01 §Session 3],
the [INVENTED] marker, or the phrase "Not in loaded sources".
Headings, code blocks, table headers and rules are not checked.
With --registry, every cited ID must also be listed in 00_sources.md.

Usage: check_citations.py FILE [--registry 00_sources.md]   (use - for standard input)
Exit codes: 0 every unit cited, 1 uncited units or unknown IDs, 2 usage or read error.
Standard library only, no network, no writes.
"""
import argparse
import re
import sys

CITED = re.compile(r"\[F\d{2}\b[^\]]*\]|\[INVENTED\]|Not in loaded sources")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
RULE = re.compile(r"^([-*_])(\s*\1){2,}$")


def units(lines):
    """Return (line_number, text) for each paragraph, list item and table row."""
    out, buf, start, fence = [], [], 0, False

    def flush():
        if buf:
            out.append((start, " ".join(buf)))
            buf.clear()

    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        if line.startswith(("```", "~~~")):
            flush()
            fence = not fence
            continue
        if fence:
            continue
        if not line or line.startswith("#") or RULE.match(line):
            flush()
            continue
        if "---" in line and set(line) <= set("|:- "):
            # table separator: the row just before it is the header, not a claim
            flush()
            if out and out[-1][0] == number - 1:
                out.pop()
            continue
        if line.startswith("|"):
            flush()
            out.append((number, line))
            continue
        if line.startswith(">"):
            line = line.lstrip("> ").strip()
            if not line:
                flush()
                continue
        if LIST_ITEM.match(raw):
            flush()
        if not buf:
            start = number
        buf.append(line)
    flush()
    return [(n, t) for n, t in out if re.search(r"\w", t)]


def uncited(text):
    return [(n, t) for n, t in units(text.splitlines()) if not CITED.search(t)]


def registry_ids(registry_text):
    return set(re.findall(r"^\s*\|\s*(F\d{2})\s*\|", registry_text, re.M))


def unknown_ids(text, known):
    """Return (line_number, id) for each citation of a source not in the registry."""
    return [(n, i) for n, line in enumerate(text.splitlines(), 1)
            for i in re.findall(r"\[(F\d{2})\b", line) if i not in known]


def main():
    # Windows consoles default to a legacy code page: always write UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("file", help="text to check, or - for standard input")
    parser.add_argument("--registry", help="00_sources.md: also flag citations of unregistered IDs")
    args = parser.parse_args()
    try:
        if args.file == "-":
            text = sys.stdin.read()
        else:
            with open(args.file, encoding="utf-8") as f:
                text = f.read()
        known = None
        if args.registry:
            with open(args.registry, encoding="utf-8") as f:
                known = registry_ids(f.read())
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if known is not None and not known:
        print(f"error: no source IDs found in {args.registry}", file=sys.stderr)
        return 2
    missing = uncited(text)
    for number, unit in missing:
        print(f"{args.file}:{number}: no citation: {unit[:120]}")
    unknown = unknown_ids(text, known) if known is not None else []
    for number, source_id in unknown:
        print(f"{args.file}:{number}: {source_id} is not in the registry")
    if missing:
        print(f"{len(missing)} unit(s) without [Fxx ...] or [INVENTED]")
    if unknown:
        print(f"{len(unknown)} citation(s) of unregistered sources")
    if missing or unknown:
        return 1
    print("OK: every paragraph, list item and table row is cited"
          + (", every cited source is registered" if known is not None else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
