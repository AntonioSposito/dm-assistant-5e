# Source registry specification

`00_sources.md` lists every source the skills may use. A fact from a source not in the registry cannot be cited, so it cannot be used.

## Columns

The table is the last element of the file; `register_source.py` appends rows to it.

| Column | Content | Example |
| --- | --- | --- |
| ID | `F` + two digits, unique, never reused | F02 |
| Type | `PDF`, `Web` or `Notes` | PDF |
| Title | title as printed on the source | The Thornbury Affair |
| File / URL | markdown file in the Project for PDFs and notes; URL for web pages | `thornbury-affair.md` |
| Edition | `2014`, `2024` or `—` when not tied to an edition | 2024 |
| Acquired | date of import, YYYY-MM-DD | 2026-12-18 |
| SHA-256 | hash of the original PDF or of the web copy; `—` for living files | 3f5a… |
| Priority | 1 = highest | 2 |

## IDs

- **F00** is the SRD 5.2.1, shipped with the package in `srd/`.
- **F01** is the session journal `05_journal.md`. It always has priority 1: what happened at the table is canon.
- Other sources start at **F02**, in order of import.
- An ID is never reused, even after the source is removed.

## Priority

Used when two sources disagree: show both with their citations, then apply the one with the lower number. Suggested values:

| Priority | Sources |
| --- | --- |
| 1 | session journal (always) |
| 2 | campaign or adventure material: the module being played, the campaign website, homebrew documents |
| 3 | rulebooks and supplements |
| 4 | SRD |

The DM may choose other values; two sources may share a priority. If two sources with the same priority disagree, show both and ask the DM.

## Updates

- A changed source (new printing, edited web page) is a new import: new ID, new hash, new date. Tell the DM to remove the old files and row from the Project if the new version replaces it.
- Never edit an existing row by hand to "refresh" it: the hash and date would no longer describe the file.
- The hash lets the DM check later that a file is the one that was imported: same file, same hash.

## Citations

- PDFs: `[Fxx p.N]`, where N is the page marker `<!-- p.N -->` in the markdown, matching the page the PDF viewer shows.
- Web pages and markdown without pages: `[Fxx §Heading]`, with the nearest heading above the cited text.
- Session journal: `[F01 §Session N]`.
