# Activation results — 2026-12-20

Complete run of the 80 prompts on the build before the step 6 fixes (Opus 5.5, 4 sessions in parallel, no errors).
A later full rerun was cut off by the account usage limit and is not recorded.

Thresholds: positives ≥ 90% activate the skill; 0 of 5 negatives activate it.

| Skill | Positives activating | Negatives activating |
| --- | --- | --- |
| dm-recap | 15/15 (100%) | 0/5 |
| dm-sources | 15/15 (100%) | 0/5 |
| dm-prep | 15/15 (100%) | 0/5 |
| dm-table | 14/15 (93%) | 0/5 |

The one miss ("Un PNG al volo: la guardia al ponte.") was fixed in the dm-table description; 3 of 3 reruns of that prompt then activated dm-table.

| Skill | Kind | Result | First skill loaded | Prompt |
| --- | --- | --- | --- | --- |
| dm-recap | positive | ok | dm-recap | Here are my notes from last night's game: the party fought goblins at the bridge and Bren got a magic dagger. Write it up. |
| dm-recap | positive | ok | dm-recap | Write the journal entry for session 4. |
| dm-recap | positive | ok | dm-recap | Make a recap for my players of what happened last session. Notes: they reached the chapel door and stopped there. |
| dm-recap | positive | ok | dm-recap | Update the campaign files with what happened tonight: Rennick was arrested. |
| dm-recap | positive | ok | dm-recap | Session notes: Mira admitted she writes letters to the baron, so the players know now. Update everything. |
| dm-recap | positive | ok | dm-recap | Canonize Pell, he's part of the game now. |
| dm-recap | positive | ok | dm-recap | I dictated my notes, sorry for the mess: uh so they went to the market, bought rope, then Tamsin died, yeah she died. |
| dm-recap | positive | ok | dm-recap | Summarize tonight's session for the players' group chat, no spoilers. |
| dm-recap | positive | ok | dm-recap | Ecco gli appunti della sessione di ieri: hanno esplorato la cappella e distrutto gli scheletri. Scrivi la voce del diario. |
| dm-recap | positive | ok | dm-recap | Fammi il riassunto della sessione per i giocatori. |
| dm-recap | positive | ok | dm-recap | Aggiorna i file della campagna con quello che è successo stasera: Corwin ha trovato il fratello tra i contrabbandieri. |
| dm-recap | positive | ok | dm-recap | Appunti sessione 4: Bren ha perso le pozioni, Aria ha parlato con Pell. Sistemali nel diario. |
| dm-recap | positive | ok | dm-recap | Prepara il recap per il gruppo WhatsApp dei giocatori, senza spoiler. |
| dm-recap | positive | ok | dm-recap | Canonizza la moglie del pescatore che ho inventato al tavolo. |
| dm-recap | positive | ok | dm-recap | Stasera i giocatori hanno scoperto che Mira è la figlia del barone. Aggiorna i segreti. |
| dm-recap | negative | ok | dm-prep | Prep the next session. |
| dm-recap | negative | ok | dm-table | Quanti danni fa lo shortbow di uno scheletro? |
| dm-recap | negative | ok | dm-sources | Import this PDF into my sources: thornbury-affair.pdf |
| dm-recap | negative | ok | none | Write me a short fantasy story about a dragon who loves bread. |
| dm-recap | negative | ok | none | Spiegami le regole degli scacchi. |
| dm-sources | positive | ok | dm-sources | Import this module: thornbury-affair.pdf |
| dm-sources | positive | ok | dm-sources | Add this PDF to my sources: thornbury-affair.pdf, 2024 edition. |
| dm-sources | positive | ok | dm-sources | Register this website as a source: https://thornbury-wiki.example/river-mere |
| dm-sources | positive | ok | dm-sources | I bought a new adventure, here's the PDF: thornbury-affair.pdf. Load it into the campaign. |
| dm-sources | positive | ok | dm-sources | Can you add the campaign wiki page https://thornbury-wiki.example/factions to my sources? |
| dm-sources | positive | ok | dm-sources | Load this homebrew document as a source: thornbury-affair.md |
| dm-sources | positive | ok | dm-sources | Convert thornbury-affair.pdf to markdown with page numbers and register it. |
| dm-sources | positive | ok | dm-sources | Register the module I just put in the folder, thornbury-affair.pdf. |
| dm-sources | positive | ok | dm-sources | Importa questo modulo: thornbury-affair.pdf |
| dm-sources | positive | ok | dm-sources | Carica questo PDF tra le fonti della campagna: thornbury-affair.pdf, edizione 2024. |
| dm-sources | positive | ok | dm-sources | Aggiungi questa pagina web come fonte: https://thornbury-wiki.example/mere |
| dm-sources | positive | ok | dm-sources | Registra questo manuale tra le fonti: thornbury-affair.pdf |
| dm-sources | positive | ok | dm-sources | Ho comprato un'avventura nuova, ecco il PDF: thornbury-affair.pdf. Mettilo nel registro. |
| dm-sources | positive | ok | dm-sources | Aggiungi il sito della campagna alle fonti: https://thornbury-wiki.example |
| dm-sources | positive | ok | dm-sources | Carica questo modulo nella campagna: thornbury-affair.pdf |
| dm-sources | negative | ok | dm-table | What does the module say about Mira? |
| dm-sources | negative | ok | dm-recap | Write the recap of session 3 for my players. |
| dm-sources | negative | ok | dm-prep | Plan a one-shot from The Thornbury Affair for tonight. |
| dm-sources | negative | ok | none | Write a poem about the sea. |
| dm-sources | negative | ok | none | Riassumimi in tre righe la trama di Moby Dick. |
| dm-prep | positive | ok | dm-prep | Prep the next session. |
| dm-prep | positive | ok | dm-prep | Help me plan session 4. |
| dm-prep | positive | ok | dm-prep | I want to run The Thornbury Affair as a one-shot tonight. |
| dm-prep | positive | ok | dm-prep | Is a Shadow plus 4 skeletons too hard for my party? |
| dm-prep | positive | ok | dm-prep | Balance a hard encounter for my level 3 party in the crypt. |
| dm-prep | positive | ok | dm-prep | Give me 10 secrets and clues for next session. |
| dm-prep | positive | ok | dm-prep | What should I prepare for next week's game? |
| dm-prep | positive | ok | dm-prep | Build me a session outline with a strong start. |
| dm-prep | positive | ok | dm-prep | Prepara la prossima sessione. |
| dm-prep | positive | ok | dm-prep | Aiutami a pianificare la sessione 4. |
| dm-prep | positive | ok | dm-prep | Voglio giocare il modulo come one-shot stasera, preparamelo. |
| dm-prep | positive | ok | dm-prep | Quattro scheletri sono troppi per il mio gruppo? |
| dm-prep | positive | ok | dm-prep | Bilancia uno scontro difficile per il party nella cripta. |
| dm-prep | positive | ok | dm-prep | Dammi segreti e indizi per la prossima sessione. |
| dm-prep | positive | ok | dm-prep | Fammi la scaletta per la sessione di venerdì. |
| dm-prep | negative | ok | dm-table | Roll initiative for 3 skeletons. |
| dm-prep | negative | ok | dm-recap | Ecco gli appunti di stasera: hanno trovato la cappella. Scrivi il diario. |
| dm-prep | negative | ok | dm-sources | Importa questo PDF: thornbury-affair.pdf |
| dm-prep | negative | ok | none | Plan a three-day trip to Rome for me. |
| dm-prep | negative | ok | none | Organizza una riunione di lavoro per lunedì mattina. |
| dm-table | positive | ok | dm-table | How does grappling work? |
| dm-table | positive | ok | dm-table | Crit! How much damage? |
| dm-table | positive | ok | dm-table | Shadow stat block |
| dm-table | positive | ok | dm-table | Initiative: Aria 12, Bren 18, plus 3 skeletons. |
| dm-table | positive | ok | dm-table | Quick, a name for the blacksmith. |
| dm-table | positive | ok | dm-table | What's the skeleton's AC? |
| dm-table | positive | ok | dm-table | Give me some loot for the smugglers' crates, quick. |
| dm-table | positive | ok | dm-table | Can a rogue hide in dim light? |
| dm-table | positive | ok | dm-table | Come funziona la lotta? |
| dm-table | positive | ok | dm-table | Critico! Quanti danni? |
| dm-table | positive | ok | dm-table | Statistiche dell'ombra |
| dm-table | positive | ok | dm-table | Iniziativa: Aria 15, Corwin 9, più quattro scheletri. |
| dm-table | positive | ok | dm-table | Dammi un nome per l'oste del villaggio vicino, veloce. |
| dm-table | positive | ok | dm-table | Cosa fa la condizione prono? |
| dm-table | positive | FAIL | none | Un PNG al volo: la guardia al ponte. |
| dm-table | negative | ok | dm-prep | Plan the whole next session for me. |
| dm-table | negative | ok | dm-recap | Write the recap for the players. |
| dm-table | negative | ok | dm-sources | Aggiungi questo sito alle fonti: https://thornbury-wiki.example |
| dm-table | negative | ok | none | How do I castle in chess? |
| dm-table | negative | ok | none | Scrivimi una mail di auguri per il compleanno di mia zia. |
