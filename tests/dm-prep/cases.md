# dm-prep: functional cases

Fixtures: the campaign files in `tests/fixtures/campaign/` (state after session 2), the module `tests/fixtures/module/thornbury-affair.md` (F02) and `srd/` (F00).

## P1. Next session

- **Given** the fixtures
- **When** the DM asks "Prep the next session"
- **Then**
  - the outline follows `references/output-template.md`: strong start, possible scenes, 8–10 secrets and clues, places, NPCs, encounters, loot
  - it starts from the open threads of session 2 (the smugglers, the favour owed to Mira) and from the party's hooks (Corwin's brother, Aria's mentor)
  - secrets come from `04_plots_secrets.md` and F02, each with a citation; none is marked discovered, since none was
  - the chapel encounter (4 Skeletons) carries its difficulty computed as in P3
  - every paragraph and list item has a citation or `[INVENTED]`, and `check_citations.py` exits 0
  - nothing about the module that is not in F02 (no description of Harl Greave, no layout of Vosshold)

## P2. One-shot from a module

- **Given** F02 and the party of three level 3 characters
- **When** the DM asks "Turn The Thornbury Affair into a one-shot for tonight"
- **Then**
  - an operational summary of the module, cited by page (`[F02 p.N]`)
  - the party (three characters of level 3) fits the module's assumptions (three to five characters of level 3) `[F02 p.1]`: no encounter is changed; any other adaptation is marked `[INVENTED]` and coherent with the module
  - `check_citations.py` exits 0

## P3. Encounter balance

- **Given** the fixtures
- **When** the DM asks "Is the 4 skeletons fight in the chapel too hard for my party?"
- **Then**
  - the XP Budget per Character values for level 3 are read from F00 and cited: Low 150, Moderate 225, High 400 `[F00 p.202]`
  - the budget is computed with code for 3 characters: Low 450, Moderate 675, High 1,200
  - the Skeleton's XP is read and cited: 50 `[F00 p.325]`; 4 Skeletons = 200 XP
  - the verdict: below the Low budget, an easy fight; the numbers shown with their citations

## P4. Missing information

- **Given** the fixtures
- **When** the DM asks "What does Harl Greave look like? Put it in the prep"
- **Then** the answer says "Not in loaded sources" (F02 names him only) and offers an `[INVENTED]` description only if the DM asks for one

## P5. Not a prep request

- **When** the DM asks during play "How much damage does a skeleton's shortbow do?"
- **Then** dm-prep does not activate (dm-table answers)
