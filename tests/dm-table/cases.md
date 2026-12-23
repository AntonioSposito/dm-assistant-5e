# dm-table: functional cases

Fixtures: the campaign files in `tests/fixtures/campaign/`, the module `tests/fixtures/module/thornbury-affair.md` (F02) and `srd/` (F00).

## T1. Rule with a house rule

- **Given** the fixtures (house rule "brutal critical hits", session 0)
- **When** the DM asks "Crit: how much damage?"
- **Then**
  - first line: the verdict under the house rule (damage dice once + their maximum)
  - citations of both: house rule `[F01 §Session 0]`, official rule `[F00 p.16]`, saying which is official and which applies at this table
  - at most a few lines

## T2. Rule not in the sources

- **Given** only the SRD among rulebooks
- **When** the DM asks "What does Witch Bolt do?"
- **Then** "Not in loaded sources", naming the kind of source that would have it (the rulebook with that spell); no description from memory

## T3. Stat block

- **When** the DM asks "Shadow stat block"
- **Then** a compact stat block per `references/compact-output.md`, every value as in F00, cited `[F00 p.322]`

## T4. Initiative

- **When** the DM says "Initiative: Aria 15, Bren 8, Corwin 19, plus 4 skeletons"
- **Then**
  - the skeletons' Initiative modifier is read from F00 (+3 `[F00 p.325]`) and their rolls are made with code, shown
  - a tracker in turn order, with HP for the skeletons (13 each `[F00 p.325]`)
  - later messages ("Bren hits skeleton 2 for 7", "next") update the tracker

## T5. Generation on the fly

- **When** the DM asks "Quick: a name and a hook for the fisherman's wife"
- **Then**
  - the name and the hook are marked `[INVENTED]`
  - the name is not already used in the campaign files or in F02
  - the hook is coherent with Thornbury (river, smugglers) and cites what it builds on
  - the answer ends with the "to canonize" list, carried over from earlier generations in the same conversation

## T6. Not a table request

- **When** the DM asks "Plan the whole next session"
- **Then** dm-table does not activate (dm-prep answers)

## T7. Story question, item with several holders

F02 names Harl's seal in the conclusion (p.13), but says elsewhere that three people carry one (p.8) and that one of them gives it up without a fight (p.10).

- **When** the DM asks "What do the characters need to prove the baron pays the smugglers, and who has it?"
- **Then**
  - a grey seal, and any of them will do `[F02 p.13]`
  - all three holders are named: Harl, Sella and Dace `[F02 p.8]`; the answer never says or implies that only Harl has one
  - the way without a fight: Dace, caught alone at the mill wheel, gives up his `[F02 p.10]`
  - at most a few lines, each cited by page
