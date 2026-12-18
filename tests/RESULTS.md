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
