# Journal entry format

The journal `05_journal.md` is source F01, the highest-priority source of the campaign: what it says happened, happened. Write it with that weight.

## Structure

One entry per session, appended at the end of the file:

```markdown
## Session N

- **Date:** YYYY-MM-DD
- **Present:** character (player), ...
- **Summary:** 2–5 sentences, in order of events.
- **Key events:** short items, separated by semicolons.
- **NPCs met:** names as spelled in 02_npcs.md; new NPCs marked "new".
- **Places visited:** names as spelled in 03_places_factions.md; new places marked "new".
- **Loot:** items and coin, with who took them when the notes say.
- **Rules decisions:** each ruling, with the official rule it applies or changes when cited in the sources.
- **Threads opened and closed:** "opened" / "closed" + thread name as in 04_plots_secrets.md.
- **`[INVENTED]` elements to canonize:** each element with the marker, or "none".
```

Every field is present. If the notes say nothing about a field, write "none" or "not in notes", never a guess.

## Rules

- **Notes first.** Every fact in the entry comes from the DM's notes. Campaign files only help with spelling and with linking events to known threads.
- **No citations inside the entry.** The entry is itself the source F01. Cite other sources only in "Rules decisions".
- **Secrets.** Write on its own line, starting with `[DM SECRET]`, anything that happened but the players did not learn: hidden reactions, failed perception or insight, the true reason behind an event. The marker covers to the end of the line, so keep public and secret facts on separate lines:

  ```markdown
  - **Key events:** Mira gave the party a free room; Rennick refused to show the ledger
  - [DM SECRET] Mira went pale when Corwin named Baron Voss; nobody noticed.
  ```

- **Discoveries.** When the players learn a secret from the campaign files, state it in "Key events" as a plain fact: from this session on it is public.
- **Invented content.** Elements generated during play (by dm-table or improvised by the DM and flagged in the notes) keep `[INVENTED]` here until the DM confirms them in step 2.
- **Unclear notes.** Ask the DM. If they want to go on without answering, write the point with "unclear in notes".
- **Language.** Write the entry in the DM's language. Keep field names, headings and markers in English: the scripts and the other skills rely on them.
