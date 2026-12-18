#!/usr/bin/env python3
"""Add a source to the 00_sources.md registry, with its ID and SHA-256.

The hash is computed on FILE: the original PDF, or the dated markdown copy of a
web page. The new row is appended to the table at the end of the registry.

Usage: register_source.py REGISTRY FILE --type PDF --title "Title" [options]
Exit codes: 0 registered, 1 ID or hash already in the registry,
2 usage, read or format error. Standard library only, no network;
writes only REGISTRY.
"""
import argparse
import datetime
import hashlib
import pathlib
import re
import sys

ID = re.compile(r"^F\d{2}$")
FIRST_FREE_ID = 2  # F00 is the SRD, F01 the session journal


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def rows(registry_text):
    """Return the cells of each data row of the registry table."""
    out = []
    for line in registry_text.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if line.lstrip().startswith("|") and ID.match(cells[0]):
            out.append(cells)
    return out


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def main():
    # Windows consoles default to a legacy code page: always write UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("registry", help="path of 00_sources.md")
    parser.add_argument("file", help="original PDF or markdown web copy, used for the hash")
    parser.add_argument("--type", required=True, choices=["PDF", "Web", "Notes"])
    parser.add_argument("--title", required=True)
    parser.add_argument("--location", help="file name or URL (default: name of FILE; required for Web)")
    parser.add_argument("--edition", default="—", help="2014, 2024 or — (default)")
    parser.add_argument("--priority", type=int, default=3, help="1 = highest (default 3)")
    parser.add_argument("--id", help="Fxx (default: next free ID from F02)")
    parser.add_argument("--date", default=datetime.date.today().isoformat(), help="acquisition date")
    args = parser.parse_args()

    if args.type == "Web" and not args.location:
        parser.error("--location URL is required for Web sources")
    if args.id and not ID.match(args.id):
        parser.error("--id must look like F07")
    if args.priority < 1:
        parser.error("--priority must be 1 or more")
    try:
        registry = pathlib.Path(args.registry)
        text = registry.read_text(encoding="utf-8")
        digest = sha256(args.file)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    lines = [l for l in text.splitlines() if l.strip()]
    if not lines or not lines[-1].lstrip().startswith("|"):
        print("error: the registry must end with its table", file=sys.stderr)
        return 2

    existing = rows(text)
    ids = {r[0] for r in existing}
    source_id = args.id or "F%02d" % max([FIRST_FREE_ID] + [int(i[1:]) + 1 for i in ids])
    if source_id in ids:
        print(f"error: {source_id} is already in the registry", file=sys.stderr)
        return 1
    for r in existing:
        if len(r) > 6 and r[6] == digest:
            print(f"error: this file is already registered as {r[0]}", file=sys.stderr)
            return 1

    location = args.location or pathlib.Path(args.file).name
    row = [source_id, args.type, args.title, location, args.edition, args.date, digest, args.priority]
    line = "| " + " | ".join(cell(v) for v in row) + " |\n"
    with open(registry, "a", encoding="utf-8") as f:
        f.write(("" if text.endswith("\n") else "\n") + line)
    print(f"registered {source_id}: {args.title} (SHA-256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
