#!/usr/bin/env python3
"""Extract the text of a PDF to markdown, with page markers, for dm-sources.

Each page starts with a marker line <!-- p.N -->, where N is the page number
the PDF viewer shows (page label). PDF bookmarks become headings; with
--split-pages, a long PDF is split into one file per top-level bookmark.
Running headers and footers repeated on most pages are removed, and words
hyphenated across a line break are joined.

Usage: extract_pdf.py PDF OUT_DIR [--title T] [--split-pages N] [--min-chars N]
Exit codes: 0 written, 2 error or "scanned PDF, OCR needed".
Needs pypdf; no network; writes only inside OUT_DIR.
"""
import argparse
import pathlib
import re
import sys
import unicodedata
from collections import Counter

try:
    from pypdf import PdfReader
except ImportError:
    print("error: pypdf is not installed (pip install pypdf)", file=sys.stderr)
    sys.exit(2)

LOW_TEXT = 50  # characters below which a page is reported as image-only


def slug(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "untitled"


def bookmarks(reader):
    """Return (page_index, level, title) for every bookmark that points to a page."""
    out = []

    def walk(items, level):
        for item in items:
            if isinstance(item, list):
                walk(item, level + 1)
                continue
            try:
                page = reader.get_destination_page_number(item)
            except Exception:  # broken bookmark: skip it, the text is still extracted
                continue
            if page is not None and page >= 0 and item.title:
                out.append((page, level, " ".join(item.title.split())))

    try:
        walk(reader.outline, 0)
    except Exception:  # unreadable outline: extract without headings
        return []
    return out


def strip_edges(pages, depth=2):
    """Remove running headers and footers.

    A line counts as one when it is among the first or last `depth` lines of a page and
    repeats, digits aside, on most pages. Two lines deep catches a page number printed
    under a running header; looking no deeper keeps body text safe.
    """
    norm = lambda line: re.sub(r"\d+", "#", line.strip())
    split = [[l for l in text.splitlines() if l.strip()] for text in pages]
    counts = Counter()
    for lines in split:
        counts.update({norm(l) for l in lines[:depth] + lines[-depth:]})
    repeated = {e for e, c in counts.items() if c >= max(3, len(pages) // 2)}
    out = []
    for lines in split:
        head = 0
        while head < min(depth, len(lines)) and norm(lines[head]) in repeated:
            head += 1
        tail = len(lines)
        while tail > head and len(lines) - tail < depth and norm(lines[tail - 1]) in repeated:
            tail -= 1
        out.append("\n".join(lines[head:tail]))
    return out


def dehyphenate(text):
    # shortcut: joins every "word-" + lowercase line start, so a real compound split
    # at a line end ("half-" / "elf") loses its hyphen; fix by hand if it matters
    return re.sub(r"(\w)-\n(\w)", lambda m: m.group(1) + m.group(2) if m.group(2).islower()
                  else m.group(0), text)


def chapter_level(marks):
    """Shallowest bookmark level with 2+ entries: a lone root bookmark is the title, not a chapter."""
    counts = Counter(level for _, level, _ in marks)
    return min((level for level, c in counts.items() if c >= 2), default=0)


def chunks(n_pages, marks, split):
    """Return (title_or_None, first_page, last_page) ranges, 0-based inclusive."""
    starts = sorted({(p, t) for p, level, t in marks if level == 0})
    if not split or not starts:
        return [(None, 0, n_pages - 1)]
    out = []
    if starts[0][0] > 0:
        out.append(("Front matter", 0, starts[0][0] - 1))
    for i, (page, title) in enumerate(starts):
        end = starts[i + 1][0] - 1 if i + 1 < len(starts) else n_pages - 1
        if end >= page:
            out.append((title, page, end))
    return out


def render(title, source_name, first, last, pages, labels, marks, split):
    lines = [f"# {title}", "",
             f"Source: {source_name}, pages {labels[first]}–{labels[last]}. "
             "Converted from the original PDF with extract_pdf.py; not reviewed.", ""]
    for i in range(first, last + 1):
        lines.append(f"<!-- p.{labels[i]} -->")
        for page, level, heading in marks:
            if page == i and not (split and level == 0):
                depth = level + 1 if split else level + 2
                lines.append("#" * min(depth, 6) + " " + heading)
        if pages[i]:
            lines.append(pages[i])
        lines.append("")
    return "\n".join(lines)


def main():
    # Windows consoles default to a legacy code page: always write UTF-8
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pdf")
    parser.add_argument("out_dir")
    parser.add_argument("--title", help="document title (default: PDF metadata or file name)")
    parser.add_argument("--split-pages", type=int, default=50,
                        help="split by top-level bookmarks above this many pages (default 50, 0 = never)")
    parser.add_argument("--min-chars", type=int, default=200,
                        help="below this average of characters per page the PDF counts as scanned")
    args = parser.parse_args()

    pdf = pathlib.Path(args.pdf)
    try:
        reader = PdfReader(pdf)
        if reader.is_encrypted and not reader.decrypt(""):
            print("error: the PDF is password-protected", file=sys.stderr)
            return 2
        pages = [page.extract_text() or "" for page in reader.pages]
        labels = list(reader.page_labels)
    except Exception as e:  # pypdf raises many types on damaged files
        print(f"error: cannot read {pdf}: {e}", file=sys.stderr)
        return 2
    if not pages:
        print("error: the PDF has no pages", file=sys.stderr)
        return 2

    text_chars = sum(len(p.strip()) for p in pages)
    if text_chars < args.min_chars * len(pages):
        print(f"scanned PDF, OCR needed: {text_chars} characters of text in {len(pages)} pages",
              file=sys.stderr)
        return 2

    pages = [dehyphenate(p) for p in strip_edges(pages)]
    marks = bookmarks(reader)
    top = chapter_level(marks)
    marks = [(page, level - top, t) for page, level, t in marks if level >= top]
    meta_title = reader.metadata.title if reader.metadata else None
    title = args.title or (meta_title or "").strip() or pdf.stem
    split = 0 < args.split_pages < len(pages)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    parts = chunks(len(pages), marks, split)
    for n, (chapter, first, last) in enumerate(parts, 1):
        if chapter is None:
            name, heading = f"{slug(title)}.md", title
        else:
            name, heading = f"{slug(title)}-{n:02d}-{slug(chapter)}.md", f"{title} – {chapter}"
        path = out_dir / name
        path.write_text(render(heading, pdf.name, first, last, pages, labels, marks,
                               chapter is not None), encoding="utf-8")
        print(f"wrote {path} (pages {labels[first]}–{labels[last]})")

    low = [labels[i] for i, p in enumerate(pages) if len(p.strip()) < LOW_TEXT]
    if low:
        print(f"warning: little or no text on pages {', '.join(low)} (images or scans?)")
    if not marks:
        print("note: the PDF has no bookmarks, so no headings were added")
    return 0


if __name__ == "__main__":
    sys.exit(main())
