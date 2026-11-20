# Règle de relais de l'AIOS (copie mot pour mot de CLAUDE.md, section « Relais de session »)

Le CLAUDE.md racine prime : s'il change, recopier ici le jour même et noter la version dans CHANGELOG.md. Seul le lien Notion privé est remplacé par un repère.

- Déclencheurs (je n'ai PAS besoin de dire « fin de session ») :
  a) Écart de plus d'1 h entre mon dernier message et celui-ci (regarde l'heure d'envoi) : avant de répondre, clôture la session précédente (étapes 1 à 4), dis-le en une ligne, puis traite mon message.
  b) Point d'étape : à chaque livrable terminé ou changement de sujet, applique les étapes 1 à 4 en version courte (STATE.md + ligne du jour), sans attendre. Une seule ligne de journal par projet et par jour : si elle existe déjà, mets-la à jour au lieu d'en ajouter une.
  c) Mots explicites toujours valables : « fin de session », « context transfer », « passation », « relais ».
  Pendant la clôture, n'avance PAS la tâche : écris seulement la passation.
- Procédure :
  1. Sauvegarde l'ancien STATE.md dans `.passations/AAAA-MM-JJ_HHhMM/STATE-avant.md` (jamais d'écrasement).
  2. RÉÉCRIS STATE.md (80 lignes max, 10 000 caractères, on remplace, on n'empile pas). Sections dans cet ordre, aucune vide :
     - `## Reprise exacte` : tâche en cours (et pour quelle demande) ; plan ([x] fait, [>] en cours, [ ] à faire) ; dernière action + résultat exact (réussite, ou erreur + message) ; fichiers touchés (chemin — fait — reste à faire, signale les fichiers à moitié modifiés) ; UNE prochaine action concrète (fichier/commande, résultat attendu, comment vérifier) puis les 2 suivantes ; « Ne pas refaire » (déjà fait et vérifié).
     - `## Objectif` (2-3 phrases) · `## Décidé` (décision + pourquoi + choix écartés et pourquoi) · `## Demandes ouvertes` (mes mots exacts entre guillemets) · `## Pièges déjà rencontrés` (+ contournement) · `## Fichiers, liens et chiffres clés` · `## Outils et connecteurs` (fait / reste à faire, sans identifiants) · `## Attend une validation` · `## Questions ouvertes`.
  3. Contrôle : sections présentes, taille, aucun secret (écris « [secret retiré] » + où le retrouver). Puis relis STATE.md en jouant le prochain Claude : la prochaine action est-elle exécutable sans poser de question ? Sinon corrige à la bonne section (1 tour max, pas de sous-agent sauf si je le demande).
  4. Ajoute UNE ligne à AIOS/JOURNAL_DE_BORD.md (date | projet | fait | décisions | prochaine étape | bloqué par), jamais de secret. Si Notion est disponible, la même ligne dans la base « Journal de bord » (<A_REMPLIR : lien de la base, noté dans le CLAUDE.md racine>) avec Outil = Claude Code : c'est elle que lisent le suivi du soir (23 h) et la revue du mardi.
  5. Termine par `Relais prêt` en début de ligne + une ligne : comment reprendre. Dans Claude Code, le mod Jauge+ voit ce « Relais prêt », contrôle la passation, vide le chat et relance la reprise tout seul : pas de bouton à recliquer. RÈGLE STRICTE (l'utilisateur, 15/11) : « Relais prêt » UNIQUEMENT quand la jauge atteint le seuil (60 %) et que Jauge+ demande le relais, ou quand j'écris moi-même « relais », « passation », « context transfer » ou « fin de session ». JAMAIS après un point d'étape (b), une clôture pour écart d'1 h (a) ou un livrable terminé : là tu fais les étapes 1 à 4 SANS étape 5 et tu continues dans le même chat. N'écris « Relais prêt » en début de ligne que pour une vraie passation complète.
  6. Reprise après relais (message « Reprise après relais » de Jauge+) : continue la tâche directement, sans attendre mon OK ni me demander s'il faut continuer. Arrête-toi seulement pour un interdit d'autonomie (argent, mot de passe, compte, message à des personnes, suppression) ou si on attendait un message de ma part.
- Fidélité : reprends à l'identique chiffres, chemins, commandes, liens et mes mots exacts. Sépare DÉCIDÉ par moi / PROPOSÉ non validé / HYPOTHÈSE. Supprime politesses, répétitions et essais ratés sans enseignement.
- Sans accès fichiers (chat) : même contenu dans UN bloc de code à copier-coller, terminé par « Lis cette passation, résume-la en 3 lignes, puis continue à Prochaine action. Ne refais pas "Ne pas refaire". »

