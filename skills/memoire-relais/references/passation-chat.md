# Chat handoff (claude.ai, another AI or a chat without files)

There are two cases. In both, when the chat has AIOS access, the handoff block must be a self-contained copy of information already recorded there (STATE.md, DECISIONS, journal). Never leave it as the only record.

AIOS is your second-brain folder. Adapt the paths accordingly.

## Case A, claude.ai chat connected to AIOS (rule 27 of CLAUDE.md)
Start when the user writes « relais » or « /relais », or when context gets long (a major task ends, roughly 40 to 50 exchanges, repeated errors or early signs of forgetting). In the latter case, explicitly say « mon contexte est long, je risque d'halluciner » and propose a handoff.
1. In `_agents/<nom du chat>/MEMOIRE.md`, add a dated section `## Relais AAAA-MM-JJ HH:MM` covering role and working methods, decisions (DÉCIDÉ / PROPOSÉ / HYPOTHÈSE), learned preferences, actual progress on current work, errors and lessons, full file paths, reminders and dates.
2. Give the user the opening prompt for the new chat in a code block. Reuse the previous chat's name.

```
Tu es <nom du chat>, <rôle en une phrase>, dans l'AIOS de l'utilisateur.
Lis, dans cet ordre : CLAUDE.md, INDEX.md, 04-second-cerveau/Toi.md, _agents/<nom du chat>/MEMOIRE.md (section « Relais <date> » d'abord), <autres fichiers en chemin complet>.
Puis résume en 5 lignes : où on en est, ce qui est décidé, ce qui reste, la prochaine action, ce qui attend l'utilisateur.
Prochaine action : <action exacte, fichier ou commande, résultat attendu>.
Ne refais pas : <liste>.
Terminé = <condition vérifiable de la tâche en cours>.
```
3. Follow the block with one line « Ouvre un nouveau chat dans le même projet, nomme-le <nom>, colle le bloc. »

## Case B, chat without file access
Produce ONE self-contained code block that a reader with no prior context can understand.

Rules
- Preserve figures, names, links, paths, identifiers, commands, dated decisions and approved wording exactly. Quote the user's exact words.
- Omit abandoned attempts (retain the reason if it prevents repetition), pleasantries and explanations already understood.
- Distinguish DÉCIDÉ (by whom and when), PROPOSÉ (unapproved) and HYPOTHÈSE. Retain VÉRIFIÉ / ESTIMÉ / HYPOTHÈSE / INCONNU labels.
- Exclude sensitive information. Use « [secret retiré] » and indicate where to find it.
- Keep the block as short as possible without losing information, usually 300 to 900 words.

```
# PASSATION : [projet] : [date heure]

## 1. Objectif (et ce que « terminé » veut dire)
## 2. Décisions (DÉCIDÉ par qui et quand + pourquoi + écarté ; PROPOSÉ ; HYPOTHÈSE)
## 3. État : [x] terminé (preuve) / [>] en cours (où exactement) / [ ] pas commencé
## 4. Fichiers, liens, chiffres (étiquetés) et détails critiques
## 5. Contexte : contraintes, préférences, demandes ouvertes (mots exacts), pièges + contournement, idées écartées
## 6. Point d'arrêt : dernière action + résultat exact ; prochaine action (quoi, où, résultat attendu, comment vérifier) ; ne pas refaire ; attend une validation ; questions ouvertes

## Consigne pour le nouveau chat
Lis cette passation, résume-la en 3 lignes, puis continue à Prochaine action. Ne refais pas "Ne pas refaire".
```

Before delivery, run the checks in sections 2 and 3 of `references/controle-relais.md`. After the block, write « Ouvre un nouveau chat (dans le même projet si possible), colle le bloc, joins les fichiers cités. »

Real example — [[02-skills/memoire-relais/exemples/passation-chat-essai-2026-11-20|essai du 20/11]].