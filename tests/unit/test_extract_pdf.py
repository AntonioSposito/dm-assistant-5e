import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills/dm-sources/scripts/extract_pdf.py"

try:
    import importlib.util
    import pypdf  # noqa: F401
    HAVE_PYPDF = True
    _spec = importlib.util.spec_from_file_location("extract_pdf", SCRIPT)
    ex = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(ex)
except ImportError:
    HAVE_PYPDF = False


def make_pdf(path, pages, outline=()):
    """Write a minimal PDF: pages is a list of line lists, outline (title, page_index) pairs.

    PDFs are never committed, so test files are built here.
    """
    n = len(pages)
    page_ids = [4 + i for i in range(n)]
    content_ids = [4 + n + i for i in range(n)]
    outline_ids = [4 + 2 * n + i for i in range(len(outline))]
    objs = {
        1: "<< /Type /Catalog /Pages 2 0 R" + (" /Outlines 3 0 R" if outline else "") + " >>",
        2: f"<< /Type /Pages /Kids [{' '.join(f'{p} 0 R' for p in page_ids)}] /Count {n} >>",
        3: (f"<< /Type /Outlines /First {outline_ids[0]} 0 R /Last {outline_ids[-1]} 0 R "
            f"/Count {len(outline)} >>") if outline else "<< >>",
    }
    font = "<< /Font << /F1 << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> >> >>"
    for i, lines in enumerate(pages):
        objs[page_ids[i]] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
                             f"/Resources {font} /Contents {content_ids[i]} 0 R >>")
        ops = "".join(f"({l}) Tj 0 -14 Td " for l in lines)
        stream = f"BT /F1 11 Tf 72 740 Td {ops}ET"
        objs[content_ids[i]] = f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream"
    for k, (title, page) in enumerate(outline):
        links = ""
        if k > 0:
            links += f" /Prev {outline_ids[k - 1]} 0 R"
        if k + 1 < len(outline):
            links += f" /Next {outline_ids[k + 1]} 0 R"
        objs[outline_ids[k]] = (f"<< /Title ({title}) /Parent 3 0 R /Dest [{page_ids[page]} 0 R /Fit]"
                                f"{links} >>")
    out = bytearray(b"%PDF-1.4\n")
    offsets = {}
    for num in sorted(objs):
        offsets[num] = len(out)
        out += f"{num} 0 obj\n{objs[num]}\nendobj\n".encode("latin-1")
    xref = len(out)
    size = max(objs) + 1
    out += f"xref\n0 {size}\n0000000000 65535 f \n".encode()
    for num in range(1, size):
        out += f"{offsets[num]:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {size} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    pathlib.Path(path).write_bytes(bytes(out))


FILLER = "The goblins of the marsh keep their treasure in a hollow tree near the old road."


@unittest.skipUnless(HAVE_PYPDF, "pypdf not installed")
class ExtractPdf(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.tmp = pathlib.Path(self.tmp_dir.name)
        self.out = self.tmp / "out"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def run_script(self, pdf, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(pdf), str(self.out), *args],
                              capture_output=True, text=True, encoding="utf-8")

    def page(self, n, *extra):
        # body lines differ on every page, as in a real book, so only header and footer repeat
        word = ["alpha", "beta", "gamma", "delta", "epsilon"][n - 1]
        return ["Marsh Module", *extra, f"The {word} room.", FILLER, FILLER, f"End of {word}.", str(n)]

    def test_single_file_with_page_markers_and_headings(self):
        pdf = self.tmp / "module.pdf"
        make_pdf(pdf, [self.page(1), self.page(2, "The Hollow Tree"), self.page(3)],
                 outline=[("Introduction", 0), ("The Hollow Tree", 1)])
        result = self.run_script(pdf, "--title", "Marsh Module")
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (self.out / "marsh-module.md").read_text(encoding="utf-8")
        for marker in ("<!-- p.1 -->", "<!-- p.2 -->", "<!-- p.3 -->", "## Introduction",
                       "## The Hollow Tree"):
            self.assertIn(marker, text)
        self.assertIn(FILLER, text)
        # running header "Marsh Module" and footer page numbers removed from the pages
        body = text.split("<!-- p.1 -->", 1)[1]
        self.assertNotIn("Marsh Module", body)

    def test_split_by_top_level_bookmarks(self):
        pdf = self.tmp / "book.pdf"
        make_pdf(pdf, [self.page(i) for i in range(1, 5)],
                 outline=[("Chapter One", 1), ("Chapter Two", 3)])
        result = self.run_script(pdf, "--title", "Book", "--split-pages", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        names = sorted(p.name for p in self.out.iterdir())
        self.assertEqual(names, ["book-01-front-matter.md", "book-02-chapter-one.md",
                                 "book-03-chapter-two.md"])
        two = (self.out / "book-02-chapter-one.md").read_text(encoding="utf-8")
        self.assertIn("pages 2–3", two)
        self.assertIn("<!-- p.3 -->", two)
        self.assertNotIn("<!-- p.4 -->", two)

    def test_page_number_under_running_header_removed(self):
        words = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
        pages = [f"Book Title\n{n}\nBody {w} starts.\nBody {w} ends." for n, w in enumerate(words, 1)]
        self.assertEqual(ex.strip_edges(pages)[0], "Body alpha starts.\nBody alpha ends.")

    def test_lone_root_bookmark_is_not_a_chapter(self):
        self.assertEqual(ex.chapter_level([(0, 0, "Book"), (1, 1, "One"), (3, 1, "Two"),
                                           (3, 2, "Sub")]), 1)
        self.assertEqual(ex.chapter_level([(1, 0, "One"), (3, 0, "Two")]), 0)
        self.assertEqual(ex.chapter_level([]), 0)

    def test_dehyphenation(self):
        pdf = self.tmp / "hyph.pdf"
        make_pdf(pdf, [["The wizard can tele-", "port twice a day.", FILLER, FILLER, FILLER]])
        self.run_script(pdf)
        text = (self.out / "hyph.md").read_text(encoding="utf-8")
        self.assertIn("teleport", text)

    def test_scanned_pdf_exit_2(self):
        pdf = self.tmp / "scan.pdf"
        make_pdf(pdf, [[], [], ["x"]])
        result = self.run_script(pdf)
        self.assertEqual(result.returncode, 2)
        self.assertIn("scanned PDF, OCR needed", result.stderr)
        self.assertFalse(self.out.exists())

    def test_not_a_pdf_exit_2(self):
        bad = self.tmp / "bad.pdf"
        bad.write_text("not a pdf", encoding="utf-8")
        self.assertEqual(self.run_script(bad).returncode, 2)


if __name__ == "__main__":
    unittest.main()
