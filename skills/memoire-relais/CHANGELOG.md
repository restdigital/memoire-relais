# Changelog memoire-relais

## 2.4.0 (2026-12-14)
- Continuité visuelle après relais : `gabarit-state.md` ajoute le champ « À remontrer à l'utilisateur dès la reprise » dans `## Reprise exacte`, et `reprise.md` / `SKILL.md` imposent de réafficher directement dans le chat les images, aperçus et le contexte nécessaires pour toute question en attente.
- Passation sur place dans le même fil (`/clear`, y compris sur bascule de modèle/fournisseur) et déclencheurs étendus (60 % contexte, 80 ressources, grosse demande à venir, ~20 messages enchaînés).

## 1.0.0 (2026-11-20)
- Création par le CTO sur décision de l'utilisateur (tri des skills du 20/11) : fusion de memoire-aios 2.3.0 (lire, noter, scripts) et context-transfer (relais, mode bloc, mode reprise).
- Règle de relais de CLAUDE.md recopiée mot pour mot (60 % via Jauge+ ou mot de l'utilisateur, « Relais prêt » seulement pour une vraie passation, étapes 1 à 6).
- Création débutant / avancé déplacée dans references/creation.md (SKILL.md plus court : 81 lignes).
- Scripts copiés de memoire-aios (verifier_liens.py, journal.py, rappels.py, consolider.py, controle_aios.py, relier_orphelins.py, creer_aios.py).
- Essai réel (20/11 02:15) : `python scripts/verifier_liens.py .` sur l AIOS -> 1243 notes, 5 groupes (les 4 nouvelles notes des skills du jour non reliées) ; après liens ajoutés dans les README -> 1245 notes, 1 groupe. `journal.py --selftest` : OK.


## 1.1.0 (2026-11-20, super-skills)
- passation-conversation intégré : format du bloc pour un chat (6 sections, 300 à 900 mots, rappel nouveau chat) dans references/passation-chat.md, appelé depuis la section 3.

## 1.2.0 (2026-11-20, skill-booster)
- Fusion de passation-conversation terminée par skill-booster : contenu repris à 18/19 lignes, la 19e (description) ajoutée comme déclencheur « la conversation est trop longue ». Original archivé dans _archives/2026-11/02-skills/passation-conversation.
- Lien Notion privé retiré de SKILL.md (repère <A_REMPLIR>), trouvé par scripts/analyser.py de skill-booster.

## 2.0.0 (2026-11-20, CTO, demande de l'utilisateur : « super bien structuré et surpuissant », relais « incroyable, super précis »)
- SKILL.md réécrit : 82 -> 60 lignes, table « Choisir le mode » (LIRE, NOTER, RELAIS SESSION, RELAIS CHAT, REPRISE, ENTRETIEN, création) ; le détail part dans references/.
- Nouveaux : references/regle-relais-aios.md (règle de CLAUDE.md mot pour mot, seul le lien Notion remplacé par un repère ; vérifié ligne à ligne), references/gabarit-state.md (gabarit 80 lignes avec <A_REMPLIR>, règles d'écriture ligne par ligne), references/controle-relais.md (contrôle machine, checklist de fidélité en 8 points, « jouer le prochain Claude » en 7 questions, 1 tour max), references/lire-noter.md, references/reprise.md, exemples/state-exemple.md.
- references/passation-chat.md : cas A claude.ai (règle 27 : MEMOIRE.md + prompt d'ouverture prêt à remplir) et cas B bloc sans fichiers (sections plan [x][>][ ], DÉCIDÉ / PROPOSÉ / HYPOTHÈSE).
- Repris de l'ancien context-transfer (meilleur que 1.x) : lecture à froid COMPRIS / MANQUES, trace controle.md dans .passations, fichier à moitié modifié signalé, choix écartés gardés.
- scripts/controle_state.py (nouveau) : sections et ordre, sections vides ou en double, 80 lignes, 10 000 caractères, secrets (9 motifs + carte par Luhn, jamais affichés), Prochaine action bloquante, plan / dernière action / fichiers touchés / ne pas refaire, prochaine action sans fichier ou sans vérification, sections hors gabarit (empilement), <A_REMPLIR> restant. `--selftest` : OK.
- Essai réel (20/11) sur les 10 STATE.md de 01-projets + STATE.md racine : 10 PASSE, 1 ÉCHOUE (09-montage : 81 lignes, 11 903 caractères, 3 sections « Mise à jour » empilées) ; avertissements fréquents : plan, dernière action et fichiers touchés absents (format d'avant le 15/11). Exemple rempli : PASSE, 0 avertissement ; gabarit vide : ÉCHOUE (<A_REMPLIR>).
- « Relais prêt » : seulement Jauge+ à 60 % ou mot de l'utilisateur ; écart d'1 h = étapes 1 à 5 sans l'étape 6 (règle CLAUDE.md inchangée).
- Sauvegarde 1.2.0 : _backup/2026-11-20/02-skills/memoire-relais-1.2.0 (+ .zip).

## 2.1.0 (2026-11-20, corrections après le banc : 5 cas joués, moyenne 8,4)
- controle_state.py : « mot de passe admin Shopify : <valeur> » détecté (jusqu'à 40 caractères entre le mot et « : », mot « jeton » ajouté) sans faux positif sur « [secret retiré] », « à révoquer », une date ; `<A_REMPLIR>` entre backticks accepté (lien réel recopié tel quel) ; nouveau `--bloc` pour le bloc de passation sans fichiers (6 sections, 300 à 900 mots, secrets). Tests ajoutés à `--selftest` ; 10 STATE réels de 01-projets : 10 PASSE, 0 faux secret ; exemple de bloc : PASSE.
- verifier_liens.py : `_backup`, `_corbeille`, `_archives`, `node_modules` hors graphe même sans `.obsidian/app.json`. Test : dossier avec une copie dans _backup : avant 2 groupes, après 1 ; AIOS réel : 1 057 notes, 1 groupe.
- journal.py : DECISIONS.md neuf créé avec `↑ [[CLAUDE]]` ; dossier créé avant le verrou (plantait : FileNotFoundError sur un projet neuf, trouvé par le nouveau test).
- SKILL.md : section « Cas tranchés » (Prochaine action contradictoire, sous-étapes, emplacement de .passations et _archives, horloge et date inconnue, secret dans STATE-avant, <A_REMPLIR> en backticks, contenu d'un point d'étape, clôture + point d'étape, livrable validé, rien d'inventé) ; étape 5 cite la ligne INDEX.
- Copies : memoire-aios/scripts reçoit les mêmes verifier_liens.py et journal.py (CLAUDE.md appelle ces chemins).
- Non corrigé : `journal.py --selftest` écrit dans le dossier temporaire du système (mineur, signalé par le juge).

## 2.2.0 (2026-11-28)
- LIRE cherche par zone : connaissances dans `04-second-cerveau` d'abord (Smart Connections limité au dossier, mot exact, `rappels.py`), opérations dans STATE, boîtes et journal ; pas de recherche web avant le cerveau.
- NOTER sans doublon : nouveau `scripts/avant_ecrire.py` (notes proches par titre, `--hook` facultatif pour Claude Code, `--selftest`) ; filtre des sources extérieures « utile ou nulle part » avec `_registre/sources-ecartees.md`.
- Idée tirée de la méthode « LLM Wiki » d'Andrej Karpathy.
