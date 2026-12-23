# DM Assistant 5E

Skills that help a game master run a 5E compatible campaign with Claude, grounded in the game master's own books and notes. Every answer cites the page or section it comes from, says "Not in loaded sources" instead of guessing, and keeps secrets out of what the players read.

## Choose where to play

The skills are the same in both places. What changes is where the campaign lives.

| | Claude app (claude.ai, desktop) | Claude Code |
| --- | --- | --- |
| A campaign is | a Claude Project | a folder on your computer |
| At the table | also from your phone | only on your computer |
| Files the skills change (registry, campaign files) | written to the Project where the app allows it, otherwise you upload what Claude gives back | written directly in the folder |
| Best for | most game masters | those comfortable with a terminal or the desktop app's Code tab |

The two do not sync: keep each campaign in one place only.

## Quick start: Claude app

About ten minutes:

1. From the [latest release](https://github.com/AntonioSposito/dm-assistant-5e/releases/latest), download the four skill zips and `campaign-starter`.
2. Turn on code execution (**Settings > Capabilities**), then upload each skill zip: **Plugins > Add > Upload plugin**.
3. Create a Claude Project. Paste `project-instructions.txt` from the starter kit into the Project instructions, then upload all the files in its `project-files/` folder at once.
4. Add your books and pages in one request: "Import these sources: [attach PDFs, paste URLs]." Claude saves the imports and the new `00_sources.md` in the Project; if your app does not let it, upload what it gives back and replace `00_sources.md`.

## Quick start: Claude Code

1. Install the plugin, in a terminal:

   ```
   claude plugin marketplace add AntonioSposito/dm-assistant-5e
   claude plugin install dm-assistant-5e@dm-assistant-5e
   ```

2. Download `campaign-starter` from the [latest release](https://github.com/AntonioSposito/dm-assistant-5e/releases/latest) and unzip it. Make a folder for the campaign, copy into it the files of `project-files/`, and copy `project-instructions.txt` as `CLAUDE.md`, with your campaign's name in place of `CAMPAIGN NAME`.
3. Open Claude Code in that folder: `claude` in a terminal, or the desktop app's Code tab.
4. Put your PDFs in the folder and ask: "Import these sources: book.pdf, https://...". The registry is updated in place.

If you also uploaded the skills to the Claude app, they sync to Claude Code too and you get each skill twice. To use only the plugin in a campaign folder, add `.claude/settings.local.json` with `{"syncClaudeAiPlugins": false, "syncClaudeAiSkills": false}`.

Then, in either place: prepare a session, ask at the table, paste your notes after the game. The rest of this page explains each step.

## What it does

The four skills follow the life of a campaign:

1. **Import your sources** (`dm-sources`). Turn your purchased PDFs, campaign web pages and homebrew documents into markdown with page markers, and list them in a source registry with a priority each.
2. **Prepare the session** (`dm-prep`). Get an outline for the next session: strong start, scenes, secrets and clues, NPCs, locations, encounters checked against the XP budget. Or turn a module into a one-shot adapted to your party. Every line is cited.
3. **Run the table** (`dm-table`). Ask during play and get a short answer you can read on a phone: a rule with its page, a stat block, a point of the plot, a quick NPC, a name, some loot. Invented content is marked `[INVENTED]` and listed for later.
4. **Recap** (`dm-recap`). Paste your session notes, even messy or dictated, and get the journal entry, the updates to your campaign files and a recap for the players. A check makes sure no `[DM SECRET]` reaches the player recap.

### See it

On the demo one-shot, in a Claude Project:

**Import a source.** The module is registered as F02 and the skill hands back the updated registry.

![dm-sources registers the demo module as F02](docs/images/01-sources.png)

**Prepare.** Encounters are checked against the XP budget; the prep stays private because it holds the DM's secrets.

![dm-prep prepares The Silent Mill](docs/images/02-prep.png)

**At the table.** A compact stat block, cited by page, plus what the module says about this NPC.

![dm-table answers with the Goblin Boss stat block](docs/images/03-table.png)

**Recap.** Messy notes become a spoiler-free player recap, a journal entry and updated campaign files. What the notes leave open is flagged and asked, never invented.

![dm-recap turns session notes into a recap](docs/images/04-recap.png)

The campaign itself lives in a Claude Project (or a folder): a few markdown files for the party, NPCs, places, plots and secrets, and the session journal. The skills read them; only dm-sources and dm-recap change them, and say what they changed.

## Install

### Claude apps (claude.ai, desktop)

1. Turn on code execution: **Settings > Capabilities**, enable **Code execution and file creation** (called **Create and edit files** in newer layouts). On Enterprise plans an owner enables it, and skills, for the organization.
2. Download the four zips from the [latest release](https://github.com/AntonioSposito/dm-assistant-5e/releases/latest): `dm-sources`, `dm-prep`, `dm-table`, `dm-recap`. Optionally check them against `SHA256SUMS`.
3. Upload each zip: **Plugins** in the sidebar, **Add**, **Upload plugin**. If your sidebar shows **Customize** instead: **Customize > Skills**, **+**, **Create skill**, **Upload a skill**.

### Claude Code

```
/plugin marketplace add AntonioSposito/dm-assistant-5e
/plugin install dm-assistant-5e@dm-assistant-5e
```

### Other agents

The skills follow the open [Agent Skills](https://agentskills.io) format. Copy the folders in [`plugins/dm-assistant-5e/skills/`](plugins/dm-assistant-5e/skills) into your agent's skills directory. The scripts need Python 3; `extract_pdf.py` also needs `pip install pypdf`.

## Update

Installed skills do not update themselves. Each [release](https://github.com/AntonioSposito/dm-assistant-5e/releases) lists what changed in its notes.

- **Claude apps:** download the new skill zips, delete the old skills (**Plugins**, or **Customize > Skills**), then upload the new ones. Your Projects and campaign files are not touched.
- **Claude Code:** update the catalog, update the plugin, then restart Claude Code:

  ```
  claude plugin marketplace update dm-assistant-5e
  claude plugin update dm-assistant-5e@dm-assistant-5e
  ```

- **Other agents:** replace the skill folders with the new ones.

The campaign starter kit is only for new campaigns: an existing Project keeps its files.

## Set up a campaign

The `campaign-starter` zip of each release holds steps 2 to 4 ready to use. By hand, in the Claude app (in Claude Code, the same files go in the campaign folder and the instructions in `CLAUDE.md`):

1. Create a Claude Project for the campaign.
2. Paste the text of [`templates/project_instructions.md`](templates/project_instructions.md) into the Project instructions, with your campaign's name.
3. Upload the campaign files from [`templates/`](templates): `00_bible.md`, `00_sources.md`, `01_party.md` to `06_house_rules.md`. Fill them in, in any language, or let the skills fill them over time.
4. Load the SRD as source F00: upload the files in [`srd/`](srd) to the Project. The registry template already lists it.
5. Add your own books and pages with `dm-sources`: "Import this PDF as a source."

## Try it

[`examples/the-silent-mill.md`](examples/the-silent-mill.md) is a short one-shot for four level 1 characters that uses only the SRD. Upload it to the Project with the SRD, then try:

- "Import the-silent-mill.md as a homebrew source, priority 2." Check that `00_sources.md` in the Project now lists it (if Claude could not save it there, replace the file with the one it gives back), so the other skills can cite the module.
- "Prepare The Silent Mill for my four level 1 players: outline, encounters checked against the budget."
- "Stats of the Goblin Boss?" and "Quick name for the Willow Inn's innkeeper."
- Paste [`examples/session-notes.md`](examples/session-notes.md): "Here are my notes from session 1, make the recap."

Claude answers in the language you write in.

## Your material stays yours

Purchased PDFs, their conversions, web copies and your campaign files are for your personal use, in your own Project or folder. They are never added to this repository. Only the SRD, which is licensed for redistribution, ships with it.

## Security

See [SECURITY.md](SECURITY.md): what each script reads and writes, how the skills treat text addressed to an AI inside sources, and how to report a vulnerability.

## License

Code and project texts: [MIT](LICENSE). The SRD in `srd/` is licensed under CC-BY-4.0, see [NOTICE](NOTICE).

This work includes material from the System Reference Document 5.2.1 (“SRD 5.2.1”) by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at https://creativecommons.org/licenses/by/4.0/legalcode.
