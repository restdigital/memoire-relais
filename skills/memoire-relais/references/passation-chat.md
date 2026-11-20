# Relais dans un chat (claude.ai, autre IA, chat sans fichiers)

AIOS = ton dossier de second cerveau ; adapte les chemins.

Deux cas. Dans les deux, le bloc est la copie autonome de ce qui est déjà écrit dans l'AIOS quand le chat y a accès (STATE.md, DECISIONS, journal) : jamais la seule trace.

## Cas A : chat claude.ai relié à l'AIOS (règle 27 de CLAUDE.md)
Déclencheur : L'utilisateur écrit « relais » ou « /relais », ou le contexte devient long (grosse tâche finie, environ 40 à 50 échanges, erreur répétée, début d'oubli). Dans ce dernier cas, le dire noir sur blanc : « mon contexte est long, je risque d'halluciner », et proposer le relais.
1. Écrire dans `_agents/<nom du chat>/MEMOIRE.md` une section datée `## Relais AAAA-MM-JJ HH:MM` : rôle et façon de travailler, décisions (DÉCIDÉ / PROPOSÉ / HYPOTHÈSE), préférences apprises, travaux en cours avec état réel, erreurs et leçons, fichiers en chemin complet, rappels et dates.
2. Donner à l'utilisateur, dans un bloc de code, le prompt d'ouverture du nouveau chat (même nom que l'ancien) :

```
Tu es <nom du chat>, <rôle en une phrase>, dans l'AIOS de l'utilisateur.
Lis, dans cet ordre : CLAUDE.md, INDEX.md, 04-second-cerveau/Toi.md, _agents/<nom du chat>/MEMOIRE.md (section « Relais <date> » d'abord), <autres fichiers en chemin complet>.
Puis résume en 5 lignes : où on en est, ce qui est décidé, ce qui reste, la prochaine action, ce qui attend l'utilisateur.
Prochaine action : <action exacte, fichier ou commande, résultat attendu>.
Ne refais pas : <liste>.
Terminé = <condition vérifiable de la tâche en cours>.
```
3. Une ligne après le bloc : « Ouvre un nouveau chat dans le même projet, nomme-le <nom>, colle le bloc. »

## Cas B : chat sans accès aux fichiers
Produire UN bloc de code autonome : un lecteur qui n'a rien vu doit tout comprendre.

Règles :
- Garder à l'identique : chiffres, noms, liens, chemins, identifiants, commandes, décisions datées, formulations validées, mots exacts de l'utilisateur entre guillemets.
- Ne pas garder : tentatives abandonnées (sauf la raison, si elle évite de recommencer), politesses, explications déjà comprises.
- Séparer DÉCIDÉ (par qui, quand) / PROPOSÉ (non validé) / HYPOTHÈSE. Garder les étiquettes VÉRIFIÉ / ESTIMÉ / HYPOTHÈSE / INCONNU.
- Aucune information sensible : « [secret retiré] » + où le retrouver.
- Le plus court possible sans perte : en général 300 à 900 mots.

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

Avant de livrer : contrôle de `references/controle-relais.md` (sections 2 et 3). Après le bloc : « Ouvre un nouveau chat (dans le même projet si possible), colle le bloc, joins les fichiers cités. »

Exemple réel : [[02-skills/memoire-relais/exemples/passation-chat-essai-2026-11-20|essai du 20/11]].

