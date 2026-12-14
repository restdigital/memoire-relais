# STATE.md template for a precise handoff

Copy the content between the two `---8<---` lines and replace every `<A_REMPLIR : ...>` placeholder. Any remaining placeholder causes `scripts/controle_state.py` to return ÉCHOUE.
Limits are 80 lines and 10 000 characters. Fill every section (write « aucun » if empty). Replace the previous content without stacking versions. Move displaced material to the project's `recaps/` or `DECISIONS.md`. Never discard it.

## Line-by-line writing rules
- State one fact per line. Use short sentences and file paths instead of copied content or code.
- Copy figures, paths, commands, links, names and identifiers exactly. Quote requests from the user verbatim, including CAPITALS, and date them.
- Prefix every statement that is not a verified fact with `DÉCIDÉ (l'utilisateur, date)`, `PROPOSÉ (non validé)` or `HYPOTHÈSE`. Label material figures `VÉRIFIÉ (source, date)`, `ESTIMÉ`, `HYPOTHÈSE` or `INCONNU`.
- For Dernière action, give the EXACT result. Supply evidence of success (output, count, test) or the command and verbatim error message for a failure.
- Make Prochaine action executable without questions. Name the file or command, expected result and verification method. If the user must act, write « l'utilisateur : <geste exact> » and name something the agent can do meanwhile.
- Mark only one plan step `[>]`. Keep brief evidence alongside each `[x]` step.
- Flag partially edited files explicitly (`À MOITIÉ : lignes 40-80 pas encore reprises`).
- Never include secrets. Write « [secret retiré] » and where to find the secret (« gestionnaire de mots de passe », « .env du projet, non lu »).

---8<---
# STATE — <A_REMPLIR : projet>
Dernière mise à jour : <A_REMPLIR : AAAA-MM-JJ HH:MM> | Par : <A_REMPLIR : agent> | Ancienne version : .passations/<A_REMPLIR : AAAA-MM-JJ_HHhMM>/STATE-avant.md

## Reprise exacte
- Tâche en cours : <A_REMPLIR : ce qu'on fait> — demande : « <A_REMPLIR : mots exacts de l'utilisateur> » (<A_REMPLIR : date>)
- Plan :
  - [x] <A_REMPLIR : étape faite> — preuve : <A_REMPLIR : test, fichier, sortie>
  - [>] <A_REMPLIR : étape en cours, où exactement>
  - [ ] <A_REMPLIR : étape à faire>
- Dernière action : <A_REMPLIR : commande ou fichier> -> <A_REMPLIR : résultat exact ou message d'erreur recopié>
- Fichiers touchés :
  - <A_REMPLIR : chemin> — fait : <A_REMPLIR> — reste : <A_REMPLIR : rien, ou À MOITIÉ + quoi>
- Prochaine action : <A_REMPLIR : fichier ou commande> ; attendu : <A_REMPLIR : résultat> ; vérifier : <A_REMPLIR : comment>
- À remontrer à l'utilisateur dès la reprise : <A_REMPLIR : chemins des images, aperçus, maquettes et contexte exact nécessaires pour répondre à toute question en attente, sinon « aucun »>
- Ensuite : 1) <A_REMPLIR> 2) <A_REMPLIR>
- Ne pas refaire : <A_REMPLIR : déjà fait ET vérifié, avec la preuve>

## Objectif
<A_REMPLIR : 2 ou 3 phrases : but du projet, but de la session, ce que « terminé » veut dire>

## Décidé
- DÉCIDÉ (<A_REMPLIR : qui, date>) : <A_REMPLIR : décision> — pourquoi : <A_REMPLIR> — écarté : <A_REMPLIR : option + raison, pour ne pas la reproposer>
- PROPOSÉ (non validé) : <A_REMPLIR ou « aucun »>
- HYPOTHÈSE : <A_REMPLIR ou « aucune »>

## Demandes ouvertes
- « <A_REMPLIR : mots exacts de l'utilisateur> » (<A_REMPLIR : date>) — état : <A_REMPLIR>

## Pièges déjà rencontrés
- <A_REMPLIR : piège> -> contournement : <A_REMPLIR>

## Fichiers, liens et chiffres clés
- <A_REMPLIR : chemin ou lien> — <A_REMPLIR : à quoi il sert>
- <A_REMPLIR : chiffre> — <A_REMPLIR : VÉRIFIÉ (source, date) / ESTIMÉ / HYPOTHÈSE / INCONNU>

## Outils et connecteurs
- <A_REMPLIR : outil> — fait : <A_REMPLIR> — reste : <A_REMPLIR> (aucun identifiant)

## Attend une validation
- <A_REMPLIR : seulement les interdits (argent, mot de passe ou clé, compte, message à une personne, suppression) et ce que l'utilisateur a demandé de valider ; sinon « aucun »>

## Questions ouvertes
- <A_REMPLIR : question> — à qui : <A_REMPLIR : chef direct, agent-chef, l'utilisateur>

↑ [[<A_REMPLIR : CLAUDE du projet>]]
---8<---

Completed example that passes without warnings — [[02-skills/memoire-relais/exemples/state-exemple|exemples/state-exemple.md]].
