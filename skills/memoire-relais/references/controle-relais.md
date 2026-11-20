# Contrôle du relais : machine, puis « jouer le prochain Claude »

Le prochain Claude n'aura NI la conversation, NI la liste de tâches, NI la mémoire de session. Il n'a que STATE.md (ou le bloc), DECISIONS.md et les fichiers. Ce contrôle se fait AVANT « Relais prêt » et avant de livrer un bloc.

## 1. Contrôle machine (STATE.md)
`python scripts/controle_state.py <chemin>/STATE.md`
- 1re ligne PASSE obligatoire. ÉCHOUE = corriger chaque ERREUR (section manquante ou vide, plus de 80 lignes ou de 10 000 caractères, secret, Prochaine action absente, `<A_REMPLIR>` restant), relancer.
- AVERTISSEMENT = à corriger pour un relais (plan, dernière action, fichiers touchés, ne pas refaire, prochaine action sans fichier ou sans vérification, section hors gabarit). Pour un simple point d'étape, ils peuvent rester ; les dire dans le récap.
- Mode bloc (chat) : coller le bloc dans un fichier temporaire du dossier de travail, lancer le même script si le bloc reprend les sections du STATE, puis mettre le fichier dans `_corbeille/AAAA-MM-JJ/` avec sa ligne de MANIFESTE.

## 2. Fidélité (relire la conversation, pas sa mémoire)
Pour chaque point : coché, ou corrigé à la bonne section.
- [ ] Chaque chiffre du STATE est recopié tel quel depuis sa source (sortie d'outil, fichier, message), avec son étiquette VÉRIFIÉ / ESTIMÉ / HYPOTHÈSE / INCONNU.
- [ ] Chaque chemin existe (Glob ou `ls`) ; chaque commande citée a été lancée telle qu'écrite, ou porte « non lancée ».
- [ ] Chaque demande de l'utilisateur encore ouverte est entre guillemets, mots exacts, datée ; les MAJUSCULES sont gardées.
- [ ] Aucune proposition de l'agent n'apparaît comme une décision : DÉCIDÉ porte un nom et une date ; le reste est PROPOSÉ ou HYPOTHÈSE.
- [ ] Chaque décision a son pourquoi et l'option écartée avec sa raison.
- [ ] Les choses dites en passant par l'utilisateur (préférence, date, refus) sont dans Demandes ouvertes, Décidé ou `retours.md`.
- [ ] Ce qui sort de l'ancien STATE est dans `recaps/`, `DECISIONS.md` ou le journal (rien ne disparaît).
- [ ] Aucun secret ; aucune donnée personnelle d'un tiers.

## 3. Jouer le prochain Claude (lecture à froid, 1 tour max)
Relire STATE.md seul, sans regarder la conversation, et écrire pour soi :
- `COMPRIS` en 3 lignes : où on en est ; ce qui vient d'être fait ; la prochaine action exacte.
- `MANQUES` : ce qui ferait poser une question ou se tromper, ou `AUCUN`.

Questions à se poser, une par une :
1. Puis-je lancer la Prochaine action tout de suite, sans rien demander ? (fichier ou commande nommé, résultat attendu, façon de vérifier)
2. Si elle échoue, sais-je quoi regarder ? (piège connu, contournement)
3. Le plan dit-il où exactement s'est arrêtée l'étape `[>]` ? Y a-t-il un fichier à moitié modifié ?
4. Risque-t-on de refaire quelque chose ? (Ne pas refaire, avec la preuve)
5. Risque-t-on de reproposer une option écartée ?
6. Une action demandée relève-t-elle d'un interdit (argent, mot de passe ou clé, compte, message à une personne, suppression) ? Elle doit être dans Attend une validation.
7. Une contradiction entre deux sections, ou avec DECISIONS.md ?

MANQUES non vide : corriger à la bonne section sans rallonger le reste, relancer le contrôle machine. C'est le seul tour (CLAUDE.md : 1 tour max, pas de sous-agent sauf demande de l'utilisateur). S'il reste un manque, l'écrire dans Questions ouvertes (« à vérifier dans les fichiers ou à demander ») et passer quand même le relais.

## 4. Trace
Dans `.passations/AAAA-MM-JJ_HHhMM/` (le dossier de STATE-avant.md) : `controle.md` avec la sortie du script, COMPRIS et MANQUES. Copie seulement : l'information vit dans STATE, DECISIONS et le journal.

