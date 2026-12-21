# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-21

First release.

- Four skills: `dm-sources` (import PDFs, web pages and notes into a source registry), `dm-prep` (session prep, encounter budgets, one-shots from modules), `dm-table` (fast answers and generation at the table), `dm-recap` (session notes into journal, canon patch and player recap).
- Shared grounding rules: every claim cited by page or section, `[INVENTED]` for invented content, "Not in loaded sources" for gaps, `[DM SECRET]` kept out of player texts.
- Scripts: `extract_pdf.py`, `register_source.py`, `check_citations.py`, `check_leaks.py`.
- SRD 5.2.1 converted to markdown with page markers, ready to load as source F00.
- Demo one-shot in `examples/`, using only the SRD.
- Claude Code plugin marketplace, CI and release workflow.
