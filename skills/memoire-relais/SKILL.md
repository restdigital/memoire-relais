---
name: memoire-relais
description: "Memory and lossless handoff for AI agents: read project memory, record decisions, hand over a session or chat, or build your own AI operating system by answering questions. Use on: resume, where are we, note this, handoff, new chat, build my second brain. French triggers: « reprends », « où j'en suis », « note ça », « relais », « crée mon second cerveau »"
---
Answer in the user's language.


# Memory and handoff

The next Claude has no memory of the session and rereads the exact text. This skill ensures the text is sufficient to resume at the exact line.

## Rules for all modes
- The folder's `CLAUDE.md` takes precedence. The complete handoff rule, word for word, is in `references/regle-relais-aios.md`.
- Record things as they happen, without waiting until the end of the session.
- Fidelity. Copy figures, paths, commands, links, and the user's exact words verbatim. Keep DECIDED (by whom and when), PROPOSED (unapproved), and HYPOTHÈSE separate. Label figures VÉRIFIÉ, ESTIMÉ, HYPOTHESIS, or INCONNU.
- Never include secrets or a third party's personal data. Write “[secret retiré]” and say where to find it.
- Delete nothing. Move to `_archives/AAAA-MM/` (and log in `_registre/ARCHIVES.md`) or `_corbeille/AAAA-MM-JJ/` (with `MANIFESTE.md`). End each note with `↑ [[note parente]]`.
- Never use emojis.

## Established cases (do not guess)
- If two “Prochaine action” entries conflict, the user's latest request wins (use the message date and time). Move the other into the next 2 actions with its date. Put required approval alongside the action (“first: ask the user for X”) and keep the action itself.
- If “Prochaine action” requires more than one command, use numbered substeps (1. command, 2. expected result, 3. how to verify).
- Put `.passations/` in the project folder next to its STATE.md. Put `_archives/AAAA-MM/`, `_backup/AAAA-MM-JJ/`, and `_corbeille/` at the AIOS root, preserving the original path underneath.
- Read the system clock when writing the date and time (`date` or `Get-Date`). Never guess. If the session date was not recorded, write “AAAA-MM-JJ (date of writing, session date unrecorded).”
- If an old STATE contains a secret, put “[secret retiré]” in the `STATE-avant.md` copy as well (exception to verbatim copying, since AIOS stores no plaintext secrets). Tell the user to change the password or revoke the token.
- If a real link contains `<A_REMPLIR>`, copy it verbatim inside backticks (the check accepts it). If a price, term, or date is absent, use `<A_REMPLIR>` and never invent it.
- Checkpoint = “Reprise exacte” and the affected STATE sections + journal entry. A backup and `controle_state.py` are recommended. Do not write `controle.md` or “Relais prêt.” If a checkpoint follows a 1 h closure, back up and rewrite only once.
- When the user approves a deliverable, move it from `a_valider/` to `fiches/` or the final folder (project rule) and add a line in `_registre/ARCHIVES.md`.
- Include only what is in the session. A handoff copies information without inventing calculations, approvals, or new notes.

`scripts/` is this skill's directory. The same scripts are also in `02-skills/memoire-aios/scripts/` (paths cited by CLAUDE.md), except `controle_state.py`, which is specific to this skill.

## Choose the mode
| Situation | Mode |
|---|---|
| Session start, « vas-y », « reprends », « où j'en suis » | 1. READ |
| A decision, error, idea, fact, or « note ça » | 2. RECORD |
| Completed deliverable or change of subject | 2. RECORD (short checkpoint without “Relais prêt”) |
| More than 1 h since the user's last message | 3. SESSION HANDOFF, steps 1 to 5 WITHOUT step 6. State it in one line, then handle the message |
| Claude Code: gauge at 60% (Jauge+), or the user writes « relais », « passation », « context transfer », « fin de session » | 3. SESSION HANDOFF |
| claude.ai chat or chat without files: « relais », « /relais », or long context | 4. CHAT HANDOFF |
| “Reprise après relais” message, or receipt of a STATE or handoff block | RESUME: `references/reprise.md` |
| Tuesday or « fais le ménage du cerveau » | MAINTENANCE (end of this file) |
| « crée mon second cerveau », « crée mon AIOS » | `references/creation.md` |

## 1. READ
Read `CLAUDE.md`, `INDEX.md`, `04-second-cerveau/Toi.md`, relevant mistakes, project `CLAUDE.md` and `STATE.md` (“Reprise exacte” first), `MEMOIRE.md`, `LECONS.md`, and the agent's inbox. Check the actual state of affected files and report any discrepancy. Search before asking, by area. For knowledge, start with `04-second-cerveau` (Smart Connections `search_by_text` restricted to that folder, exact word, `rappels.py`). For operations, search STATE, inboxes, and the journal. Always look in the second brain before searching the web. On « vas-y », give 5 lines and wait for approval. Details: `references/lire-noter.md`.

## 2. RECORD
One note = one short, dated, linked fact in the right place (table in `references/lire-noter.md`). To avoid duplicates, run `python scripts/avant_ecrire.py "titre"` before a new second-brain note. If a similar note exists, enrich it instead of creating one. Record an external source (video, article, monitoring) as a note only if it serves an active project, adds new information, and will still be useful in more than a month. Otherwise add a line in `_registre/sources-ecartees.md`. Always keep the user's words, decisions, feedback, and sources they ask to retain. Update the journal, DECISIONS, and INDEX via `scripts/journal.py`. After a series of writes, `scripts/verifier_liens.py` must show 1 group. A checkpoint updates STATE.md (template) and adds a journal entry. Continue in the same chat WITHOUT “Relais prêt.”

## 3. SESSION HANDOFF (Claude Code)
During handoff, write the handoff only. Pause work on the task itself.
1. Back up the old STATE.md to `.passations/AAAA-MM-JJ_HHhMM/STATE-avant.md`. Never overwrite it.
2. Rewrite STATE.md using `references/gabarit-state.md`: 80 lines, 10,000 characters, all 9 sections in order and nonempty. Move material that drops out to `recaps/` or `DECISIONS.md`.
3. DECISIONS.md: one line per session decision (`journal.py decision`).
4. Check that `python scripts/controle_state.py <STATE.md>` prints PASSE, then use the checklist in `references/controle-relais.md` (fidelity, then “act as the next Claude,” at most 1 turn and no subagent). Record the check in `.passations/.../controle.md`.
5. Add one journal entry (`journal.py journal`) and update the project line in `INDEX.md`, and update the Notion work log if available.
6. Only for a genuine handoff trigger (Jauge+ at 60% or a keyword from the user), end with `Relais prêt` at the start of a line plus one line on how to resume. Never use it after a checkpoint, a closure due to a 1 h gap, or a finished deliverable.

## 4. CHAT HANDOFF (claude.ai or without files)
- Chat connected to AIOS: write a dated “Relais” section in `_agents/<nom du chat>/MEMOIRE.md`, then provide the prompt to open the new chat in a block (same name, files to read, 5-line summary, “Done =”). Mention long context (“my context is long and I may hallucinate”).
- Chat without files: produce one self-contained code block (6 sections, 300 to 900 words) ending with the instruction for resuming.
- Exact format for both cases: `references/passation-chat.md`. Before delivery, check `references/controle-relais.md`, sections 2 and 3. For a block without files, run `python scripts/controle_state.py --bloc <bloc.md>` (6 sections, 300 to 900 words, secret check) if a temporary file is possible. Otherwise use only the checklist.

## MAINTENANCE (every Tuesday)
1. `python scripts/controle_aios.py "<AIOS>"`: read-only health check. Fix listed issues.
2. `python scripts/controle_state.py <AIOS>/01-projets/*/STATE.md`: the STATE owner fixes every ÉCHOUE (move history into `recaps/`).
3. `python scripts/consolider.py "<AIOS>"`: summaries, duplicates, and thin notes. Merge and never delete.
4. `python scripts/journal.py verifier`, then `python scripts/verifier_liens.py "<AIOS>"`: 1 group.

## If the folder cannot be accessed
Say so in one sentence and supply notes ready to paste. Claim a note was saved only if it was.

## Visual and context continuity after handoff
- Before handing off, list in `STATE.md` (`## Reprise exacte`) the exact paths of any images, previews (`html_render`, screenshots, mockups), and concrete context the user needs to answer a pending question.
- On the first message after a handoff or `/clear`, RE-SHOW those images/previews and the concrete context directly in the chat — never reply only "waiting for your feedback" without what the user is being asked to judge.

## In-place handoff (same thread, multi-engine)
- Prefer an in-place reset (`/clear` / `freshContext=true`) inside the **same thread** rather than opening a new thread, including when switching model or provider on quota limits, so the user keeps their conversation list clean.
- Trigger a handoff proactively, not only at 60% context: >= 80 touched resources/attachments, a large incoming request on an already loaded thread (reset first for a clean context), a long chain of ~20+ messages or multiple accumulated topics, >1 h gap, a finished deliverable, or an explicit user request.
- Subagents/workers never create top-level handoff threads: they write their result to disk or return it to the orchestrator.
