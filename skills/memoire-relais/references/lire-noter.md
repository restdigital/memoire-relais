# Reading and recording information in detail

## Reading at session startup
1. Read `CLAUDE.md`, `INDEX.md`, `04-second-cerveau/Toi.md`, relevant notes in `Erreurs/`, the project's `CLAUDE.md` and `STATE.md` (« Reprise exacte » first), the latest note in `Sessions/`, agent memory (`_agents/<nom>/MEMOIRE.md` and `LECONS.md`) and the agent's inbox `_boite/<nom>.md`.
2. Verify the actual state of « Fichiers touchés » before editing. If STATE.md conflicts with reality or what the user says, report the discrepancy and trust the observed state.
3. Import items from « À importer dans le cerveau » sections (evening follow-up, Tuesday review), Notion rows marked « À importer : oui » and videos or articles marked Utile or Important that have yet to be imported. Create one note per item, then check « importé ».
4. For « vas-y », « reprends » or « où j'en suis », give 5 lines covering status, decisions, remaining work and the proposed next action. Then wait for approval. Resume immediately after a handoff.

Search before asking, in this order. Start with Smart Connections (`search_by_text`, `search_similar`, `get_note`), then exact terms (Omnisearch or Grep). Run `python scripts/rappels.py mot1 mot2 --aios "<AIOS>"` (cite in one line as « Rappel : ... »), then check the journal, project STATE files, inboxes and `_registre/passages.md`. Only then ask, starting with the direct supervisor.

## Recording information as it arises
Keep each note short, dated and linked (`↑ [[note parente]]`). Cover one idea per note. Update existing notes to avoid duplicates. Describe incoming screenshots and record the facts they establish.

| Event | Destination (under 04-second-cerveau unless specified) |
|---|---|
| Decision | Project `DECISIONS.md` (`AAAA-MM-JJ — décision — pourquoi`) and `Décisions/` for lasting decisions |
| Error or pitfall | `Erreurs/` (incident + rule) and `_agents/<agent>/LECONS.md` (`ERREUR : ... -> RÈGLE : ...`) |
| Confirmed success | `LECONS.md` (`BIEN : ... -> À REFAIRE : ...`) |
| Correction or rejection by the user | Project `retours.md` (exact words) and `Toi/Ce que Claude a appris de toi.md` |
| Idea | `Idées/` |
| Video, article, book | `Connaissances/Sources/` (author, link, key ideas), then the topic summary |
| Habit or recurring request | `Habitudes/` (suggest a template or skill) |
| Skill created, changed or removed | `Skills/` (one note per skill, dated history) |
| Tool or tool-specific pitfall | Tool record linked from `Connaissances/INDEX-OUTILS.md` (« Ajouts » section) |

Use the script for the journal, DECISIONS and INDEX. Concurrent manual edits across sessions can corrupt them.
- `python scripts/journal.py journal <date> <projet> <fait> <décisions> <prochaine étape> <bloqué par>` keeps one line per project per day. It replaces an existing line, so reread that line and supply the complete entry.
- `python scripts/journal.py decision <DECISIONS.md> "<décision> — <pourquoi>"`.
- `python scripts/journal.py index-date INDEX.md` and `python scripts/journal.py verifier` (read-only verification).

After each batch of writes, `python scripts/verifier_liens.py "<AIOS>"` must show 1 group. Otherwise link notes manually or, for notes older than 5 h, run `python scripts/relier_orphelins.py "<AIOS>" --appliquer`.

## Checkpoints and closing work (without « Relais prêt »)
- At a checkpoint (completed deliverable or topic change), update the project's STATE.md using the template and add a short journal entry.
- When work ends or after more than 1 h without an exchange, update STATE.md, the project row in `INDEX.md`, the `Sessions/AAAA-MM-JJ` note, lasting notes and the journal entry.
