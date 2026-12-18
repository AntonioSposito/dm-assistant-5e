# Campaign file updates

Claude cannot rewrite the files of a Claude Project by itself: the DM downloads the new versions and replaces the old ones. The output must make that quick and safe.

## Output structure

1. **Questions**, if any: canonization of `[INVENTED]` elements, rulings that may be standing house rules. Ask them before the files, and give the files only after the answers or after the DM says to proceed without them.
2. **Change list**: one line per change, grouped by file.

   ```markdown
   ### Changes
   - 04_plots_secrets.md: chapel entrance discovered (marker removed, Discovered: Session 3)
   - 04_plots_secrets.md: "What the players know" + chapel entrance
   - 05_journal.md: + Session 3
   ```

3. **Each changed file in full**, in its own code block or as a downloadable file, with the file name as title. Unchanged files are not repeated. When the files are on disk (Claude Code, a local folder), edit them in place instead: the change list is then the whole output.

## Rules

- **Change only what the session changed.** Keep every other line exactly as it is, including citations, order and formatting.
- **Cite.** Each new or changed entry ends with `[F01 §Session N]`. Keep existing citations; add the new one next to them when an entry gains information.
- **Status changes.** Update fields like "Status" or "Relationship with the party" in place and cite the session.
- **Discovered secrets.** Remove `[DM SECRET]` only from the part the players learned. Split a line if needed: the learned part becomes public, the rest stays marked. In `04_plots_secrets.md` set "Discovered" to "Session N" and add the fact to "What the players know".
- **Threads.** New threads go to "Open threads". A thread the notes say is resolved moves to "Closed threads" with how it closed.
- **Faction clocks.** Advance a clock only when the notes say so or an event in the notes matches the clock's trigger in the file; say which in the change list.
- **Canonization.** An `[INVENTED]` element enters the files only after the DM confirms it. Then it loses the marker and cites the session it was introduced in. Unconfirmed elements stay only in the journal list.
- **House rules.** A ruling enters `06_house_rules.md` only if the DM confirms it is a standing rule; it cites the session and the official rule it replaces.
- **New entries** follow the template of their file: same fields, same order.
