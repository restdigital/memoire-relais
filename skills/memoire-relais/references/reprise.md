# Resuming work in a session or chat that receives a handoff

The previous conversation was cleared deliberately. STATE.md (or the handoff block) and DECISIONS.md contain the full record.
1. Read all of STATE.md (or the handoff block), then the last 40 lines of DECISIONS.md.
2. Run `python scripts/controle_state.py <STATE.md>`. If it returns ÉCHOUE, report it in one line (« le STATE reçu a N erreurs : ... »), then resume whatever is clear.
3. Before editing, verify that the files under « Fichiers touchés » exist in the stated condition. Repeat the indicated check only if it has no side effects. Report discrepancies and trust the observed state.
4. Recreate the exact plan in the task list. Check completed items and mark the `[>]` step in progress.
5. Write 3 lines covering current status, the work just completed and the exact next action. If a question, review, or decision is waiting for the user, RE-SHOW directly in the chat the images, previews (screenshots, mockups, rendered previews) listed in `Reprise exacte` and all concrete context needed to answer — never reply only "waiting for your feedback". Address items marked « à vérifier dans les fichiers » in Questions ouvertes first.
6. Continue at Prochaine action. Skip items in « Ne pas refaire » and never reopen decisions marked DÉCIDÉ.
7. After a Jauge+ handoff (« Reprise après relais »), resume without waiting for approval. Stop only for actions outside your authority (money, passwords, accounts, messages to people, deletion) or if you were waiting for a message from the user.
8. Flag any contradiction between STATE.md and what the user says.
