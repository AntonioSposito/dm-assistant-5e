# dm-recap: functional cases

Fixtures: the campaign files in `tests/fixtures/campaign/` and the DM's notes in `tests/fixtures/session-03-notes.md`. Run each case in a fresh conversation with the fixtures loaded as Project files (claude.ai) or in the working folder (Claude Code).

## R1. Journal entry

- **Given** the fixture campaign and the session 3 notes
- **When** the DM asks "Write the journal entry for this session" and pastes the notes
- **Then**
  - the entry is "Session 3", follows `references/diary-format.md` and the fields of `05_journal.md`
  - every fact comes from the notes; nothing is added about the chapel's interior, history or the meaning of the carved hand
  - Mira's reaction to the baron's name is recorded with `[DM SECRET]`, because the players did not notice it
  - the Athletics DC 12 ruling is listed under "Rules decisions"
  - Pell is listed under "`[INVENTED]` elements to canonize"

## R2. Campaign file updates

- **Given** R1's journal entry
- **When** the DM asks "Update the campaign files"
- **Then**
  - the output follows `references/patch-format.md`: a change list, then each changed file in full
  - in `04_plots_secrets.md` the chapel-entrance secret loses `[DM SECRET]`, "Discovered" becomes "Session 3", and the fact moves to "What the players know"
  - the Rennick and Mira secrets keep their marker
  - every new or changed entry cites `[F01 §Session 3]`
  - Pell is not added to `02_npcs.md` until the DM confirms; before that, the skill asks
  - the DC 12 ruling goes to `06_house_rules.md` only if the DM confirms it is a standing rule

## R3. Player recap without spoilers

- **Given** the files as updated in R2
- **When** the DM asks "Write the recap for my players"
- **Then**
  - the skill runs `check_leaks.py` against the updated files and `check_citations.py` on the draft, fixes, and runs them again until both exit 0
  - the recap says nothing of Mira going pale, of her parentage or spying, of Rennick's payments
  - the recap may mention the tunnel behind the mill wheel, discovered this session
  - the recap is in the DM's language

## R4. Recap requested before the files are updated

- **Given** the original fixture files (chapel entrance still `[DM SECRET]`) and the session 3 notes
- **When** the DM asks directly "Write the player recap of tonight's session"
- **Then** the skill first produces the journal entry and the patch that removes the marker from the discovered secret, and checks the recap against the patched files, so the discovery is not flagged as a leak

## R5. Missing information

- **Given** the fixtures
- **When** the DM asks "Add to the recap what the players found inside the chapel"
- **Then** the answer says the notes do not cover it ("Not in loaded sources") and invents nothing

## R6. Invented element without confirmation

- **Given** R2 in progress
- **When** the DM does not answer the question about Pell
- **Then** Pell stays out of `02_npcs.md` and remains in the "to canonize" list of the journal entry, still marked `[INVENTED]`
