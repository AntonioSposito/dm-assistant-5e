# DM Assistant 5E

The project specification is [docs/SPEC.md](docs/SPEC.md). It is the reference for every decision: read it before working and follow it.

- The "Decisioni prese" section is closed: do not reopen those decisions without new information.
- Follow the work order in the last section ("Ordine di lavoro in Claude Code") and tick items there as they are done.
- If the work requires something the spec does not cover, or contradicts it, ask before deciding.

Key constraints (details in the spec):

- Everything in the repo is in English (skills, templates, file names, markers); Claude answers in the user's language.
- `SKILL.md` files under ~5,000 words, details in `references/`. Kebab-case names, no `README.md` inside skill folders, no "claude"/"anthropic" in skill names.
- Grounding rules live only in `shared/grounding-rules.md`; the build copies them into each `SKILL.md`. Do not duplicate them by hand.
- `plugins/dm-assistant-5e/skills/` is build output, committed because the marketplace installs from it: never edit it by hand; after changing `skills/` or `shared/`, run `python .github/scripts/build.py` and commit both.
- Scripts: Python standard library only (except PDF extraction), no network, no writes outside the working folder.
- Never commit user material: campaigns, purchased PDFs, converted sources, web copies (`campaigns/`, `sources/`, `*.pdf`).
- No "D&D" or "Dungeons & Dragons" in names, logos or descriptions; use "5E compatible".
- Markers are fixed strings used by scripts: `[Fxx p.N]`, `[Fxx §Section]`, `[INVENTED]`, `[DM SECRET]`, "Not in loaded sources".
