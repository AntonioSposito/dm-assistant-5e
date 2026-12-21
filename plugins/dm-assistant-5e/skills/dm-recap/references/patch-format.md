# Campaign file updates

Write the changed files where the campaign lives when you can: in place in a folder (Claude Code), or in the Claude Project, replacing the old version, when the app lets Claude add files to it. Otherwise the DM downloads the new versions and replaces the old ones. Either way the output must make the change quick to check and safe.

## Output structure

1. **Questions**, if any: canonization of `[INVENTED]` elements, rulings that may be standing house rules. Ask them before the files, and give the files only after the answers or after the DM says to proceed without them.
2. **Change list**: one line per change, grouped by file.

   ```markdown
   ### Changes
   - 04_plots_secrets.md: chapel entrance discovered (marker removed, Discovered: Session 3)
   - 04_plots_secrets.md: "What the players know" + chapel entrance
   - 05_journal.md: + Session 3
   ```

3. **Each changed file in full**, written where the campaign lives, replacing the old version, with the same name and folder. Then the change list is the whole output. Only when Claude cannot write there: give each changed file in full, in its own code block or as a downloadable file, with the file name as title. Unchanged files are never written or repeated.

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
