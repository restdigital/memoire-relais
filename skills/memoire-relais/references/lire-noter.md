# Lire et noter : le détail

## Lire (début de session)
1. `CLAUDE.md`, `INDEX.md`, `04-second-cerveau/Toi.md`, les notes d'`Erreurs/` liées au sujet, le `CLAUDE.md` et le `STATE.md` du projet (« Reprise exacte » d'abord), la dernière note de `Sessions/`, la mémoire de l'agent (`_agents/<nom>/MEMOIRE.md` et `LECONS.md`) et sa boîte `_boite/<nom>.md`.
2. Vérifier l'état réel des « Fichiers touchés » avant de modifier. Si STATE.md contredit l'état réel ou ce que dit l'utilisateur, le dire et se fier à l'état réel.
3. Import : sections « À importer dans le cerveau » (suivi du soir, revue du mardi), lignes Notion « À importer : oui », vidéos et articles Utile ou Important pas encore importés : une note par élément, puis cocher « importé ».
4. Sur « vas-y », « reprends », « où j'en suis » : 5 lignes (où on en est, décidé, reste, prochaine action proposée), puis attendre l'accord. Exception : la reprise après relais n'attend pas.

Chercher avant de demander, dans cet ordre : Smart Connections (`search_by_text`, `search_similar`, `get_note`), mot exact (Omnisearch ou Grep), `python scripts/rappels.py mot1 mot2 --aios "<AIOS>"` (citer en une ligne « Rappel : ... »), puis journal, STATE des projets, boîtes, `_registre/passages.md`. Seulement ensuite, poser la question (chef direct d'abord).

## Noter (au moment où ça arrive)
Une note = une idée, courte, datée, reliée (`↑ [[note parente]]`). Mettre à jour plutôt que dupliquer. Capture d'écran reçue : la décrire et noter le fait.

| Ce qui arrive | Où (dans 04-second-cerveau sauf mention) |
|---|---|
| Décision | `DECISIONS.md` du projet (`AAAA-MM-JJ — décision — pourquoi`) et `Décisions/` si elle est durable |
| Erreur ou piège | `Erreurs/` (ce qui s'est passé + règle) et `_agents/<agent>/LECONS.md` (`ERREUR : ... -> RÈGLE : ...`) |
| Réussite validée | `LECONS.md` (`BIEN : ... -> À REFAIRE : ...`) |
| Correction ou refus de l'utilisateur | `retours.md` du projet (mots exacts) et `Toi/Ce que Claude a appris de toi.md` |
| Idée | `Idées/` |
| Vidéo, article, livre | `Connaissances/Sources/` (auteur, lien, idées clés) puis la synthèse du sujet |
| Habitude, demande répétée | `Habitudes/` (proposer un modèle ou un skill) |
| Skill créé, modifié, supprimé | `Skills/` (une note par skill, historique daté) |
| Outil, piège d'outil | fiche de l'outil depuis `Connaissances/INDEX-OUTILS.md` (section « Ajouts ») |

Journal, DECISIONS et INDEX passent par le script (plusieurs sessions les écrivent ; à la main ils s'abîment) :
- `python scripts/journal.py journal <date> <projet> <fait> <décisions> <prochaine étape> <bloqué par>` : une seule ligne par projet et par jour ; si elle existe, elle est remplacée : relire l'ancienne et passer la ligne complète.
- `python scripts/journal.py decision <DECISIONS.md> "<décision> — <pourquoi>"`.
- `python scripts/journal.py index-date INDEX.md` ; `python scripts/journal.py verifier` (lecture seule).

Après chaque série d'écritures : `python scripts/verifier_liens.py "<AIOS>"` doit afficher 1 groupe ; sinon relier à la main, ou pour les notes de plus de 5 h `python scripts/relier_orphelins.py "<AIOS>" --appliquer`.

## Point d'étape et fin de travail (sans « Relais prêt »)
- Point d'étape (livrable terminé ou changement de sujet) : STATE.md du projet (gabarit) + ligne du journal, version courte.
- Fin de travail ou plus d'1 h sans échange : STATE.md, ligne du projet dans `INDEX.md`, note `Sessions/AAAA-MM-JJ`, notes durables, ligne du journal.

