# Prep checklist

Go through it in order. Each step reads files; none relies on memory.

1. **Registry.** Which sources are loaded (`00_sources.md`)? Note the module's ID and the rules sources. Missing rulebook for something the session needs: say so.
2. **Journal.** Last two entries of `05_journal.md`: where the party stopped, what happened, rules decisions, items to canonize still pending.
3. **Characters.** `01_party.md`: levels, hooks, key items. Each session should touch at least one hook; say which.
4. **Threads and clocks.** Open threads in `04_plots_secrets.md`; faction clocks in `03_places_factions.md`. A clock advances only between sessions if the file says what makes it advance; say so in the outline, do not advance it on a guess.
5. **Secrets and clues.** 8 to 10, each a single fact the players could learn, with where it can be found and its citation. Mark discovered ones.
6. **Places and NPCs.** Only what the scenes may need. Use names, voices and wants as written.
7. **Encounters.** Creatures that the sources place in those locations. Compute difficulty with code (SKILL.md, case 3).
8. **Loot.** From the module or the sources' treasure tables, cited. Invented items marked.
9. **House rules.** Any rule in `06_house_rules.md` that matters for the planned scenes: mention it.
10. **Citations.** Run `check_citations.py` on the outline.

## Grounding reminders

- A scene, a strong start or a twist the sources do not contain is allowed in prep, but marked `[INVENTED]`, coherent with the sources, and never presented as module content.
- Never fill a gap in the module (an NPC's appearance, a room the module does not describe) silently: say "Not in loaded sources" or mark the addition.
- The journal (F01) wins over the module: if the party killed an NPC the module needs later, the outline follows the journal and says what changes.
