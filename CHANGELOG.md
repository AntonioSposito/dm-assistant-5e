# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.1.4] - 2026-12-23

Fewer answers that cite the right passage but misreport it.

- Grounding rule 8: read cited sections in full, search each person, item and place under all its names, never narrow or widen what the text says. Also in the Project instructions template: existing Projects need it pasted into their instructions by hand.
- dm-table answers questions about the story and the module (what the party needs, who has an item, why), with its own layout.

## [0.1.3] - 2026-12-21

Claude writes the campaign files itself where it can.

- dm-sources and dm-recap write imports, `00_sources.md` and changed campaign files straight into the Claude Project when the app allows it, as they already did in a Claude Code folder, and list what changed. Downloading and uploading by hand is now only the fallback.
- Project instructions template, campaign starter kit and README updated to match.

## [0.1.2] - 2026-12-21

Clearer choice between the Claude app and Claude Code.

- README: "Choose where to play" table, a quick start for the Claude app and one for Claude Code, an Update section.
- Campaign starter kit: `START-HERE.txt` also explains the Claude Code setup (campaign folder with `CLAUDE.md`).
- No change to the skills' behavior.

## [0.1.1] - 2026-12-21

Easier setup in the Claude app.

- Release asset `campaign-starter-<version>.zip`: campaign templates and SRD in one folder to upload at once, the Project instructions to paste, setup steps and NOTICE.
- `dm-sources` imports several sources in one request and returns a single updated `00_sources.md`.
- README: Quick start in four steps, screenshots of the four skills.
- Registry template: the SRD row names its files instead of a `srd/` folder, which a Project does not have.

## [0.1.0] - 2026-12-21

First release.

- Four skills: `dm-sources` (import PDFs, web pages and notes into a source registry), `dm-prep` (session prep, encounter budgets, one-shots from modules), `dm-table` (fast answers and generation at the table), `dm-recap` (session notes into journal, canon patch and player recap).
- Shared grounding rules: every claim cited by page or section, `[INVENTED]` for invented content, "Not in loaded sources" for gaps, `[DM SECRET]` kept out of player texts.
- Scripts: `extract_pdf.py`, `register_source.py`, `check_citations.py`, `check_leaks.py`.
- SRD 5.2.1 converted to markdown with page markers, ready to load as source F00.
- Demo one-shot in `examples/`, using only the SRD.
- Claude Code plugin marketplace, CI and release workflow.
