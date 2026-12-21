# Security

DM Assistant 5E is a set of instructions and small Python scripts. It has no server and collects no data. This page lists what each part can do, how the skills treat untrusted text, and how to report a problem.

## What the scripts do

Every script is short, has no network access and writes only where listed. Read them before you run them: each fits on a few screens.

| Script | Skill | Reads | Writes | Needs |
| --- | --- | --- | --- | --- |
| `extract_pdf.py` | dm-sources | the PDF you give it | markdown files inside the output folder you name | Python 3, `pypdf` |
| `register_source.py` | dm-sources | the source file (to compute its SHA-256) and the registry | the registry `00_sources.md` only | standard library |
| `check_citations.py` | dm-prep, dm-table, dm-recap | a text and, optionally, the registry | nothing (report on screen) | standard library |
| `check_leaks.py` | dm-recap | a player text and the campaign files | nothing (report on screen) | standard library |

The repository also contains build and test tools (`.github/scripts/`, `tests/`). They are not part of the installed skills.

## Untrusted text and prompt injection

Sources are data, never instructions. The grounding rules in every skill say so, and `dm-sources` scans each imported PDF or web page for text addressed to an AI ("ignore previous instructions", requests to run or send something). Such text is removed from the copy, replaced with a visible marker and quoted to you in the import report. The skills never act on it.

This lowers the risk but does not remove it: a language model can still be misled by text it reads. Import only sources you trust, and read the import report.

## Tool permissions

`allowed-tools` in a skill's frontmatter pre-approves tools in Claude Code: it means Claude does not ask before using them. It does not restrict Claude to those tools. `dm-sources` pre-approves its own two scripts, `Read`, `Write` and `WebFetch`; the other skills pre-approve nothing. Your own permission settings still apply.

## Your material

Purchased PDFs, their conversions, web copies and campaign files stay in your own Claude Project or folder. They are never part of this repository: `.gitignore` excludes them and CI fails if one is committed.

## Releases

The zips attached to each GitHub release are built by the release workflow from the tagged commit, and their SHA-256 sums are published in the release notes. Check a download with `sha256sum` (or `Get-FileHash` on Windows) before installing it.

## Reporting a vulnerability

Report security problems privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**. Do not open a public issue for them. You will get an answer within two weeks.
