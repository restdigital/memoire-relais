# Gabarit STATE.md (relais ultra précis)

À copier entre les deux lignes `---8<---`, puis remplacer chaque `<A_REMPLIR : ...>`. Tant qu'il en reste un, `scripts/controle_state.py` rend ÉCHOUE.
Limites : 80 lignes, 10 000 caractères, aucune section vide (écrire « aucun » si rien), on remplace, on n'empile pas. Ce qui sort du STATE va dans `recaps/` ou `DECISIONS.md` du projet, jamais à la poubelle.

## Règles d'écriture, ligne par ligne
- Une ligne = un fait. Phrases courtes. Chemins plutôt que contenu, pas de code recopié.
- Fidélité : chiffres, chemins, commandes, liens, noms et identifiants recopiés à l'identique ; les demandes de l'utilisateur entre guillemets, avec ses mots exacts (MAJUSCULES comprises) et la date.
- Statut de chaque affirmation qui n'est pas un fait vérifié : préfixe `DÉCIDÉ (l'utilisateur, date)`, `PROPOSÉ (non validé)` ou `HYPOTHÈSE`. Chiffre important : `VÉRIFIÉ (source, date)`, `ESTIMÉ`, `HYPOTHÈSE` ou `INCONNU`.
- Dernière action : le résultat EXACT. Réussite = ce qui le prouve (sortie, compte, test). Échec = commande + message d'erreur recopié.
- Prochaine action : exécutable sans poser de question. Elle nomme le fichier ou la commande, le résultat attendu et la façon de vérifier. Si elle dépend de l'utilisateur : « l'utilisateur : <geste exact> », et une action que l'agent peut faire en attendant.
- Plan : une seule étape `[>]`. Les étapes `[x]` gardent leur preuve en quelques mots.
- Fichier à moitié modifié : l'écrire en clair (`À MOITIÉ : lignes 40-80 pas encore reprises`).
- Secret : jamais. Écrire « [secret retiré] » + où le retrouver (« gestionnaire de mots de passe », « .env du projet, non lu »).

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

Exemple rempli qui passe le contrôle sans avertissement : [[02-skills/memoire-relais/exemples/state-exemple|exemples/state-exemple.md]].

