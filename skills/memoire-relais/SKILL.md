---
name: memoire-relais
description: Mémoire de l'AIOS et relais sans perte, en quatre modes. LIRE le second cerveau au début de chaque session (INDEX, Toi, STATE, erreurs). NOTER tout de suite chaque décision, erreur, idée, source ou info durable (journal, DECISIONS, INDEX par script, graphe Obsidian en un seul groupe). RELAIS SESSION dans Claude Code (STATE.md réécrit sur gabarit, contrôlé par script et par une lecture « jouer le prochain Claude », « Relais prêt » seulement pour un vrai relais). RELAIS CHAT claude.ai ou sans fichiers (MEMOIRE.md + prompt d'ouverture, ou bloc de passation). À utiliser au début de toute session reliée à l'AIOS, sur « vas-y », « reprends », « où j'en suis », « note ça », « retiens », « relais », « /relais », « passation », « context transfer », « fin de session », « nouveau chat », « la conversation est trop longue », à la reprise après relais, pour contrôler un STATE.md, et pour « crée mon second cerveau ».
---

# Mémoire et relais

Le prochain Claude ne se souvient de rien : il relit le texte exact. Ce skill fait en sorte que ce texte suffise pour reprendre à la ligne près.

## Règles qui valent pour tous les modes
- Le `CLAUDE.md` du dossier prime. Règle de relais complète, mot pour mot : `references/regle-relais-aios.md`.
- Tout s'écrit au moment où ça arrive, pas en fin de séance.
- Fidélité : chiffres, chemins, commandes, liens et mots exacts de l'utilisateur recopiés à l'identique ; DÉCIDÉ (par qui, quand) / PROPOSÉ (non validé) / HYPOTHÈSE séparés ; chiffres étiquetés VÉRIFIÉ / ESTIMÉ / HYPOTHÈSE / INCONNU.
- Jamais de secret ni de donnée personnelle d'un tiers : « [secret retiré] » + où le retrouver.
- Rien ne se supprime : `_archives/AAAA-MM/` (+ `_registre/ARCHIVES.md`) ou `_corbeille/AAAA-MM-JJ/` (+ `MANIFESTE.md`). Chaque note finit par `↑ [[note parente]]`.
- Jamais d'emojis.

## Cas tranchés (ne pas deviner)
- Deux « Prochaine action » qui se contredisent : la demande la plus récente de l'utilisateur (date et heure du message) gagne ; l'autre passe dans les 2 suivantes avec sa date. Une validation nécessaire s'écrit à côté (« avant : demander X à l'utilisateur »), jamais à la place de l'action.
- Prochaine action de plus d'une commande : sous-étapes numérotées (1. commande, 2. résultat attendu, 3. comment vérifier).
- Où : `.passations/` dans le dossier du projet, à côté de son STATE.md ; `_archives/AAAA-MM/`, `_backup/AAAA-MM-JJ/` et `_corbeille/` à la racine de l'AIOS, chemin d'origine gardé dessous.
- Heure et date : celles de l'horloge du système au moment d'écrire (`date` ou `Get-Date`), jamais devinées. Jour de session non noté : « AAAA-MM-JJ (date d'écriture, jour de la session non noté) ».
- Secret trouvé dans l'ancien STATE : la copie `STATE-avant.md` reçoit aussi « [secret retiré] » (exception à la copie brute : aucun secret en clair dans l'AIOS), et on dit à l'utilisateur de changer le mot de passe ou de révoquer le jeton.
- Lien réel qui contient `<A_REMPLIR>` : entre backticks, recopié tel quel (le contrôle l'accepte). Info absente (prix, conditions, date) : `<A_REMPLIR>`, jamais rédigée par l'agent.
- Point d'étape = Reprise exacte et sections touchées du STATE + ligne du journal. Sauvegarde et `controle_state.py` conseillés ; pas de `controle.md`, pas de « Relais prêt ». Clôture d'1 h suivie d'un point d'étape : une seule sauvegarde, une seule réécriture.
- Livrable validé par l'utilisateur : sort de `a_valider/` vers `fiches/` ou le dossier final (règle du projet), ligne dans `_registre/ARCHIVES.md`.
- Ne rien ajouter au relais qui n'est pas dans la session (calcul, « validé », nouvelle note) : le relais recopie, il n'invente pas.

`scripts/` = dossier de ce skill ; les mêmes scripts existent dans `02-skills/memoire-aios/scripts/` (chemins cités par CLAUDE.md), sauf `controle_state.py`, propre à ce skill.

## Choisir le mode
| Situation | Mode |
|---|---|
| Début de session, « vas-y », « reprends », « où j'en suis » | 1. LIRE |
| Une décision, une erreur, une idée, une info, « note ça » | 2. NOTER |
| Livrable fini, changement de sujet | 2. NOTER (point d'étape court, sans « Relais prêt ») |
| Plus d'1 h depuis le dernier message de l'utilisateur | 3. RELAIS SESSION étapes 1 à 5 SANS l'étape 6, le dire en une ligne, puis traiter le message |
| Claude Code : jauge à 60 % (Jauge+), ou l'utilisateur écrit « relais », « passation », « context transfer », « fin de session » | 3. RELAIS SESSION |
| Chat claude.ai ou chat sans fichiers : « relais », « /relais », contexte long | 4. RELAIS CHAT |
| Message « Reprise après relais », ou on reçoit un STATE ou un bloc | REPRISE : `references/reprise.md` |
| Mardi, « fais le ménage du cerveau » | ENTRETIEN (fin de ce fichier) |
| « crée mon second cerveau », « crée mon AIOS » | `references/creation.md` |

## 1. LIRE
`CLAUDE.md`, `INDEX.md`, `04-second-cerveau/Toi.md`, erreurs liées, `CLAUDE.md` et `STATE.md` du projet (« Reprise exacte » d'abord), `MEMOIRE.md`, `LECONS.md` et boîte de l'agent. Vérifier l'état réel des fichiers touchés ; signaler tout écart. Chercher avant de demander, par zone : question de connaissance = `04-second-cerveau` d'abord (Smart Connections `search_by_text` limité à ce dossier, mot exact, `rappels.py`), question d'opérations = STATE, boîtes, journal ; jamais de recherche web avant d'avoir regardé le cerveau. Sur « vas-y » : 5 lignes puis attendre l'accord. Détail : `references/lire-noter.md`.

## 2. NOTER
Une note = un fait, court, daté, relié, au bon endroit (table dans `references/lire-noter.md`). Sans doublon : avant toute nouvelle note du cerveau, `python scripts/avant_ecrire.py "titre"` ; une note proche existe = l'enrichir au lieu d'en créer une. Source extérieure (vidéo, article, veille) : fiche seulement si elle sert un projet actif, apporte une info nouvelle et restera utile dans plus d'un mois ; sinon une ligne dans `_registre/sources-ecartees.md`. Jamais filtrés : mots, décisions et retours de l'utilisateur, source qu'il demande de garder. Journal, DECISIONS et INDEX par `scripts/journal.py` ; après une série d'écritures, `scripts/verifier_liens.py` = 1 groupe. Point d'étape : STATE.md (gabarit) + ligne du journal, SANS « Relais prêt », et on continue dans le même chat.

## 3. RELAIS SESSION (Claude Code)
Pendant le relais, on n'avance PAS la tâche : on écrit seulement la passation.
1. Sauvegarder l'ancien STATE.md : `.passations/AAAA-MM-JJ_HHhMM/STATE-avant.md` (jamais d'écrasement).
2. Réécrire STATE.md sur `references/gabarit-state.md` : 80 lignes, 10 000 caractères, 9 sections dans l'ordre, aucune vide. Ce qui sort va dans `recaps/` ou `DECISIONS.md`.
3. DECISIONS.md : une ligne par décision de la session (`journal.py decision`).
4. Contrôler : `python scripts/controle_state.py <STATE.md>` doit afficher PASSE, puis la checklist de `references/controle-relais.md` (fidélité, puis « jouer le prochain Claude », 1 tour max, pas de sous-agent). Trace dans `.passations/.../controle.md`.
5. Une ligne au journal (`journal.py journal`), la ligne du projet dans `INDEX.md`, et dans le Journal de bord Notion si disponible.
6. Seulement si le déclencheur est un vrai relais (Jauge+ à 60 % ou mot de l'utilisateur) : terminer par `Relais prêt` en début de ligne + une ligne pour reprendre. Jamais après un point d'étape, une clôture pour écart d'1 h ou un livrable terminé.

## 4. RELAIS CHAT (claude.ai ou sans fichiers)
- Chat relié à l'AIOS : section datée « Relais » dans `_agents/<nom du chat>/MEMOIRE.md`, puis le prompt d'ouverture du nouveau chat dans un bloc (même nom, fichiers à lire, résumé en 5 lignes, « Terminé = »). Contexte long : le dire (« mon contexte est long, je risque d'halluciner »).
- Chat sans fichiers : un seul bloc de code autonome (6 sections, 300 à 900 mots) terminé par la consigne de reprise.
- Format exact des deux cas : `references/passation-chat.md`. Contrôle avant de livrer : `references/controle-relais.md`, sections 2 et 3 ; bloc sans fichiers : `python scripts/controle_state.py --bloc <bloc.md>` (6 sections, 300 à 900 mots, secrets), si un fichier temporaire est possible, sinon la checklist seule.

## ENTRETIEN (chaque mardi)
1. `python scripts/controle_aios.py "<AIOS>"` : santé, lecture seule ; corriger ce qui est listé.
2. `python scripts/controle_state.py <AIOS>/01-projets/*/STATE.md` : chaque ÉCHOUE est corrigé par le propriétaire du STATE (historique vers `recaps/`).
3. `python scripts/consolider.py "<AIOS>"` : récaps, doublons, notes maigres ; fusionner, jamais supprimer.
4. `python scripts/journal.py verifier`, puis `python scripts/verifier_liens.py "<AIOS>"` : 1 groupe.

## Si le dossier n'est pas accessible
Le dire en une phrase et donner les notes prêtes à coller. Ne jamais affirmer qu'une note est enregistrée si elle ne l'est pas.
