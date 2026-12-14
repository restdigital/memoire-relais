# Handoff checks, automated validation followed by a fresh review as the next Claude

The next Claude has no conversation, task list or session memory. Only STATE.md (or the block), DECISIONS.md and the files will be available. Run this check BEFORE saying « Relais prêt » or delivering a handoff block.

## 1. Automated check (STATE.md)
`python scripts/controle_state.py <chemin>/STATE.md`
- Line 1 must say PASSE. On ÉCHOUE, fix every ERREUR (missing or empty section, more than 80 lines or 10 000 characters, secret, missing Prochaine action, leftover `<A_REMPLIR>`) and rerun.
- Resolve each AVERTISSEMENT before handoff (plan, last action, files touched, work to avoid repeating, next action missing a file or check, nonstandard section). At a simple checkpoint, warnings may remain if disclosed in the recap.
- For a chat block, paste it into a temporary file in the working folder. Run the same script if the block uses STATE sections, then move the file to `_corbeille/AAAA-MM-JJ/` and add a MANIFESTE entry.

## 2. Fidelity (reread the conversation directly)
Check each item or correct the relevant section.
- [ ] Every figure in STATE matches its source exactly (tool output, file, message) and carries a VÉRIFIÉ / ESTIMÉ / HYPOTHÈSE / INCONNU label.
- [ ] Every path exists (Glob or `ls`). Every command was run exactly as written or marked « non lancée ».
- [ ] Every open request from the user is dated and quoted verbatim, including CAPITALS.
- [ ] Agent proposals remain distinct from decisions. DÉCIDÉ includes a name and date. Label other items PROPOSÉ or HYPOTHÈSE.
- [ ] Each decision gives the rationale, rejected alternative and reason for rejecting it.
- [ ] Asides from the user (preferences, dates, refusals) appear in Demandes ouvertes, Décidé or `retours.md`.
- [ ] Everything removed from the previous STATE appears in `recaps/`, `DECISIONS.md` or the journal. Nothing is lost.
- [ ] No secrets or third-party personal data appear.

## 3. Review as the next Claude (fresh reading, 1 round maximum)
Read STATE.md in isolation without consulting the conversation. Record the following for yourself.
- `COMPRIS` in 3 lines covering current status, work just completed and the exact next action.
- `MANQUES` listing anything that could lead to questions or errors, or `AUCUN`.

Ask these questions one at a time.
1. Can I execute Prochaine action immediately without asking anything? Is the file or command named, with an expected result and verification method?
2. If it fails, do I know what to check (known pitfall, workaround)?
3. Does the plan identify precisely where step `[>]` stopped? Is any file partially edited?
4. Could I repeat completed work? Check Ne pas refaire and its evidence.
5. Could I suggest a rejected option again?
6. Does any requested action require approval (money, password or key, account, message to a person, deletion)? It must appear in Attend une validation.
7. Do any sections contradict each other or DECISIONS.md?

If MANQUES lists gaps, correct the relevant section without expanding the rest and rerun the automated check. This is the only round (CLAUDE.md allows 1 round maximum and no subagent unless the user requests one). Record any remaining gap in Questions ouvertes (« à vérifier dans les fichiers ou à demander ») and proceed with the handoff.

## 4. Audit trail
Save the script output, COMPRIS and MANQUES in `controle.md` under `.passations/AAAA-MM-JJ_HHhMM/` (the folder containing STATE-avant.md). This is only a copy. STATE, DECISIONS and the journal remain authoritative.
