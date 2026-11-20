# Reprise (session ou chat qui reçoit une passation)

La conversation précédente a été vidée volontairement : tout est dans STATE.md (ou le bloc) et DECISIONS.md.
1. Lire STATE.md en entier (ou le bloc), puis les 40 dernières lignes de DECISIONS.md.
2. `python scripts/controle_state.py <STATE.md>` : un ÉCHOUE se signale en une ligne (« le STATE reçu a N erreurs : ... ») puis on reprend quand même avec ce qui est clair.
3. Vérifier l'état réel avant de modifier : les « Fichiers touchés » existent et sont dans l'état décrit ; relancer la vérification indiquée seulement si elle n'a aucun effet de bord. En cas d'écart, le dire et se fier à l'état réel.
4. Recréer le plan à l'identique dans la liste de tâches (faites cochées, l'étape `[>]` en cours).
5. Écrire 3 lignes : où on en est, ce qui vient d'être fait, la prochaine action exacte. Traiter d'abord les Questions ouvertes marquées « à vérifier dans les fichiers ».
6. Continuer à Prochaine action, sans refaire « Ne pas refaire », sans redemander ce qui est DÉCIDÉ.
7. Après un relais Jauge+ (« Reprise après relais ») : pas d'attente d'accord. S'arrêter seulement pour un interdit d'autonomie (argent, mot de passe, compte, message à des personnes, suppression) ou si on attendait un message de l'utilisateur.
8. Si STATE.md contredit ce que dit l'utilisateur : le signaler.

