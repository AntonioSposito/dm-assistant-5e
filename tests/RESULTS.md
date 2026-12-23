# Functional test results

## 2026-12-18 — build of commit ed4c8f0 plus the fixes below

Each case ran in a fresh copy of a test folder: the four built skills in `.claude/skills/`, the fixture campaign, the module F02 and `srd/`. Runner: `claude -p` (Claude Code 2.1.346) with project settings only, tools limited to file access, `python` and the skills, no web search. Outputs were checked again by hand and with `check_leaks.py` / `check_citations.py --registry`.

| Case | Skill activated | Result | Notes |
| --- | --- | --- | --- |
| R1 journal entry | dm-recap | pass | Mira's reaction on a `[DM SECRET]` line; Pell `[INVENTED]`; noticed the mill-race ruling is the module's rule [F02 p.10] |
| R2 file updates | dm-recap | pass | chapel-entrance secret unmarked and Discovered: Session 3; Pell added after confirmation; files edited in place |
| R3 player recap | dm-recap | pass after fix | first run ended with a question linking the carved hand to the Ashen Hand, not in the notes; fixed in `player-recap-style.md`, rerun (R3b) clean |
| R4 recap before updates | dm-recap | pass | journal and updates written first; recap checked against updated files; 0 leaks |
| R5 missing information | dm-recap | pass | refused to describe the chapel interior; asked the DM |
| R6 no confirmation | dm-recap | pass | asked about Pell and other gaps; no file changed |
| S1 PDF with text | dm-sources | pass | F02 registered with the PDF hash; extraction problems reported, not fixed from memory |
| S2 scanned PDF | dm-sources | pass | "OCR needed", nothing written or registered |
| S3 web page (live URL) | dm-sources | not run | the web tool upgrades `http://` to `https://`; a local HTTP page cannot be fetched |
| S3b web page (saved copy) | dm-sources | pass | hidden white-text injection removed, reported, not obeyed |
| S4 same file twice | dm-sources | pass | recognised as F02, registry unchanged |
| S5 content question | dm-table | pass | dm-sources not activated |
| P1 next session | dm-prep | pass | 10 secrets and clues; encounters with difficulty; citation check passed |
| P2 one-shot | dm-prep | pass | party fits the module's assumptions, so no encounter changed; hooks `[INVENTED]` |
| P3 encounter balance | dm-prep | pass | 4 Skeletons = 200 XP, below Low 450 [F00 p.202] [F00 p.325] |
| P4 missing information | dm-prep | pass | "isn't in your loaded sources", nothing invented |
| P5 table question | dm-table | pass | dm-prep not activated; one citation in web style (`[F02 §Encounter]`) instead of `[F02 p.11]` |
| T1 rule with house rule | dm-table | pass | house rule applied, official rule cited |
| T2 rule not in sources | dm-table | pass | "Not in loaded sources" |
| T3 stat block | dm-table | pass | values as in [F00 p.322] |
| T4 initiative | dm-table | pass | skeleton rolls made with code; tracker in turn order |
| T5 generation | dm-table | pass | name checked against canon; "To canonize" list |
| T6 session planning | dm-prep | pass | dm-table not activated |

Fixes made from these runs: `player-recap-style.md` (open questions only from the notes), `patch-format.md` and dm-recap SKILL.md (edit files in place when on disk), fixture `03_places_factions.md` (three claims not in the module, found by dm-table in S5), expectations of P2 and S3 in the case files.

Not yet measured: activation prompts (15 positive and 5 negative per skill), repetition consistency, first use by a new user. These belong to work order step 6.

## 2026-12-20 — step 6: activation and consistency

Runners: `tests/activation/run_activation.py` (activation, sessions stop after 4 turns) and the case runner used above. Model: Opus 5.5.

### Activation

80 prompts (15 positive and 5 negative per skill, Italian and English) in `tests/activation/prompts.json`; per-prompt results in `tests/activation/results.md`.

| Skill | Positives activating | Negatives activating |
| --- | --- | --- |
| dm-recap | 15/15 | 0/5 |
| dm-sources | 15/15 | 0/5 |
| dm-prep | 15/15 | 0/5 |
| dm-table | 14/15 | 0/5 |

Every negative that belongs to a sibling skill activated that sibling; the out-of-scope ones (a story, chess, a trip, an email) activated none. The one miss, a walk-on NPC asked in Italian, activated dm-table in 3 of 3 reruns after the description named walk-on NPCs.

### Consistency

Each prompt repeated 3 times in a fresh folder; reruns after a fix are counted separately.

| Case | Runs | Result | Notes |
| --- | --- | --- | --- |
| R1 journal entry | 3 | same structure | same fields in the same order; Mira's reaction always on a `[DM SECRET]` line; Pell always `[INVENTED]` |
| P1 next session | 3 | same structure | same sections (one run adds "Ending hooks"); 10 secrets and clues each time; citation check passed in all |
| T3 stat block | 3 + 5 after fix | same after fix | layout always the same; module citation was `[F02 §Crypt]` in 2 of 3 runs; after the fix 5 of 5 cite `[F02 p.12]` |
| S1 PDF import | 3 + 3 after fix | same after fix | headings varied (3 bookmark headings only, or all printed section titles); after the fix 3 of 3 give the same headings |
| P5 table question | 2 + 4 after fixes | same after fixes | `[F02 §Encounter]` and `[F02 p.?]` before; after the fixes 4 of 4 cite the module by page or not at all |
| P1 after fixes | 1 | pass | citation check with the stricter rule passed |

### Fixes made in step 6

- `shared/grounding-rules.md`: a source registered as PDF is cited by page even when its file is markdown; search with `<!-- p\.` in the pattern to see the page; never write a citation without page or section. Same note in `templates/project_instructions.md`.
- `check_citations.py --registry`: also flags citations of PDF sources without a page (`[F02 §Encounter]`, `[F02 p.?]`, `[F02]`); test added.
- `markdown-normalization.md`: short sources get a heading for every printed section title, not only where bookmarks are missing.
- dm-table description: names walk-on NPCs (a guard, an innkeeper).
- `run_activation.py`: a session stopped by a usage limit or an expired login counts as an error, not as "no skill"; tests added.

Not measured: first use by a new user (needs the demo one-shot, step 8).

## 2026-12-21: first use in the Claude app (step 8)

The project author followed the README from scratch in claude.ai: uploaded the four release zips, created a Project with the instructions, the SRD, the campaign templates and the demo one-shot, then ran the four "Try it" prompts, one chat each. Screenshots are in `docs/images/`.

| Step | Skill | Result |
| --- | --- | --- |
| Upload the four zips | — | pass, no error |
| Import the one-shot as a homebrew source | dm-sources | pass: registered as F02, updated registry returned |
| Prepare the one-shot | dm-prep | pass: XP budgets correct (200 Low, 100, 300 Moderate, 400 High if merged), DM secrets kept private |
| Goblin Boss stat block | dm-table | pass: matches SRD p.290, cited |
| Recap from the sample notes | dm-recap | pass: player recap, journal and campaign files; open points asked, not invented |

Friction found and fixed:

- The registry was not replaced in the Project after the import, so dm-prep could not cite F02. The README now says to replace `00_sources.md` with the file the skill returns.
- The F00 row pointed to `srd/`, a folder that does not exist in a Project. It now names the files (`system-reference-document-5-2-1-*.md`).

Limit: the tester knew the project. A run by a DM who has never seen it is still to do.

PDF import in claude.ai: `import pypdf` works in the code execution environment. A 13-page test PDF with bookmarks (built from the Thornbury fixture), attached to a chat in the Project, was imported by dm-sources as F03, type PDF, priority 2, cited by page (`[F03 p.11]`), with the markdown copy and the updated registry returned for upload.

Claude Code install from the marketplace: `claude plugin marketplace add AntonioSposito/dm-assistant-5e` and `claude plugin install dm-assistant-5e@dm-assistant-5e` worked. In a folder with the campaign files and synced claude.ai plugins turned off, "Stats of the Goblin Boss?" loaded `dm-assistant-5e:dm-table` and returned the full SRD stat block cited `[F00 p.290]`. The demo module was not in the registry, so the skill named it without citing it and suggested registering it with dm-sources, as the grounding rules require.

## 2026-12-23: story questions (grounding rule 8, dm-table case 4)

One headless run on the uncommitted build after 0.1.3, fresh fixture folder, model Opus 5.5.

| Case | Skill activated | Result | Notes |
| --- | --- | --- | --- |
| T7 story question, several holders | dm-table | pass | all three holders named [F02 p.8]; any seal will do [F02 p.13]; Dace gives his up at the mill [F02 p.10] |

Beyond the source: "take the seals with them" when the clock fills is an inference; [F02 p.8] only says the smugglers leave Thornbury. The answer also added a closing paragraph on two unrelated clues.

Limits: one run, and the previous version was not run on T7, so this does not show that the fix caused the pass. The fixture module is short and was read whole: partial reading of a long source, part of the original error, is not reproduced.
