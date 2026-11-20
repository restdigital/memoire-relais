# Création d'un second cerveau (débutant ou avancé)

Repris tel quel de memoire-aios 2.3.0. Chemins relatifs à ce dossier `references/`. Après la création, revenir au SKILL.md (Lire, Noter, Passer la main).

## Création : la première question

Pose cette seule question, puis attends la réponse :

> « On va créer ton second cerveau. Tu préfères la version **débutant** (quelques dossiers de notes, rien de technique) ou **avancé** (un système complet avec projets, agents et scripts) ? Si tu hésites, prends débutant : on pourra passer à l'avancé plus tard. »

Réponse « débutant », « simple », « je ne sais pas » ou aucune préférence : **mode débutant**. Réponse « avancé » : **mode avancé**.

---

## Mode débutant

Pas d'agents, pas de boîtes de messages, pas de Git, pas de mods, pas de scripts obligatoires. Vocabulaire simple : « coffre » pour le dossier, « note » pour un fichier. Une question à la fois, avec une proposition par défaut que l'utilisateur peut accepter d'un mot.

### 1. Vérifier l'accès au dossier
- Dans Cowork : l'utilisateur a choisi un dossier (« travailler dans un dossier »). Ce dossier est le coffre. S'il n'en a pas choisi, dis-lui : « Crée un dossier vide, par exemple Mon coffre dans Documents, puis choisis-le sous la zone de message. Un dossier dédié, jamais tout Documents ni le Bureau. »
- Sans accès aux fichiers (chat simple) : dis-le en une phrase, puis donne chaque note dans un bloc à copier, avec son nom de fichier. N'affirme jamais qu'une note est enregistrée si elle ne l'est pas.

### 2. Les questions, une à la fois
1. « Comment tu t'appelles, et que fais-tu dans la vie, en une ou deux phrases ? »
2. « Qu'est-ce que tu veux réussir dans les prochains mois ? Deux ou trois choses suffisent. »
3. « Comment tu aimes travailler avec moi ? Par exemple : réponses courtes, tutoiement, me demander avant de modifier un texte. »
4. « Quels grands thèmes veux-tu ranger ? Je te propose : Activité, Communication, Admin, Formations. Tu gardes, tu enlèves ou tu ajoutes. »
5. « Y a-t-il des mots ou des choses que je ne dois jamais écrire pour toi ? » (facultatif)

Une réponse manque : écris « À compléter » et continue. On n'invente rien.

### 3. Créer les notes avec l'outil d'écriture de fichiers
Aucun script n'est nécessaire : crée chaque fichier directement. Ne remplace jamais un fichier qui existe déjà : complète-le.

```
<coffre>/
├── CLAUDE.md                        les règles pour Claude (modèle ci-dessous)
├── Accueil.md                       la page d'ouverture, centre du graphe
├── Journal.md                       une ligne par séance
├── Moi/
│   ├── Identité.md
│   ├── Façon de travailler.md
│   ├── Objectifs.md
│   ├── Compétences.md
│   ├── Ce que Claude a appris de moi.md
│   └── Mes décisions.md
├── <Thème>/<Thème>.md               un dossier et une page par thème choisi
├── Notes en vrac/Notes en vrac.md
├── Plus tard/Plus tard.md
└── Archives/Archives.md
```

Contenu :
- `Accueil.md` : titre « Accueil », une phrase sur l'utilisateur, puis une liste de liens vers toutes les autres notes : `[[Moi/Identité|Identité]]`, `[[Moi/Objectifs|Objectifs]]`, chaque fiche de `Moi`, chaque page de thème, `[[Notes en vrac/Notes en vrac|Notes en vrac]]`, `[[Plus tard/Plus tard|Plus tard]]`, `[[Archives/Archives|Archives]]`, `[[Journal]]`.
- Chaque autre note : un titre, son contenu (les réponses de l'utilisateur, ou « À compléter »), et en dernière ligne `↑ [[Accueil]]`.
- `Mes décisions.md` et `Ce que Claude a appris de moi.md` : une ligne par entrée, `AAAA-MM-JJ : ... : pourquoi`.
- `Journal.md` : une première ligne `AAAA-MM-JJ : création du coffre`.
- `CLAUDE.md` :

```
# Règles pour Claude dans ce coffre
Niveau : débutant

## Au début de chaque séance
Lis Accueil.md puis les notes du dossier Moi. Ne me pose pas une question dont la réponse est déjà dans le coffre.

## Pendant
- Écris au moment où ça arrive : une décision dans Moi/Mes décisions.md, une correction de ma part dans Moi/Ce que Claude a appris de moi.md (avec mes mots), une idée pour plus tard dans Plus tard, le reste dans la page du bon thème.
- Une note = une idée, courte et datée. Complète une note qui existe plutôt que d'en créer une deuxième.
- Chaque nouvelle note se termine par ↑ [[Accueil]] ou par un lien vers la page de son thème.
- Ajouter une ligne : fais-le et dis-le en une phrase. Déplacer, renommer ou ranger plusieurs notes : montre ton plan et attends mon accord.
- Rien ne s'efface : ce qui ne sert plus va dans Archives.
- Jamais de mot de passe, de code, de numéro de carte ni de données personnelles de mes clients ou de mes proches.

## À la fin de la séance
Une ligne dans Journal.md : date, ce qu'on a fait, la prochaine étape.
```

### 4. Vérifier que tout est relié
- Si Python est disponible : `python3 ../scripts/verifier_liens.py "<coffre>"` doit afficher « 1 groupe ». Sinon, ajoute `↑ [[Accueil]]` aux notes listées et relance.
- Sans Python : relis chaque note créée et vérifie qu'elle contient un lien vers `Accueil` ou vers une page reliée à `Accueil`, et qu'`Accueil.md` cite chaque fiche.

### 5. Expliquer la suite en 3 lignes
1. « Ton coffre est prêt. À chaque séance, choisis ce dossier dans Cowork : je lis ton Accueil et tes fiches avant de répondre. »
2. « Dis "note ça" ou "retiens" quand tu veux garder quelque chose ; je note aussi tout seul tes décisions et tes corrections. »
3. « Plus tard, si tu veux voir tes notes sous forme de graphe : installe Obsidian (gratuit, obsidian.md) et ouvre ce dossier comme coffre. Rien à changer dans les notes. »

## Mode avancé

### 1. Expliquer en 4 lignes
Ce qu'on va construire, où (un dossier, par défaut `Bureau/AIOS`), qu'il faut **Obsidian** (gratuit, obsidian.md) pour la vue graphe, et que rien d'existant ne sera supprimé.

### 2. Poser les questions (en une fois, avec l'outil de questions s'il existe, sinon en liste)
1. Ton prénom ou ta marque, et ce que tu fais en une phrase.
2. Tes objectifs des 3 à 12 prochains mois.
3. Ta situation (statut, pays, contraintes).
4. Tes projets (nom + mission en une phrase chacun) et lequel est prioritaire.
5. Ta façon de travailler (horaires, dictée, ce qui t'agace, ce que tu refais souvent).
6. Ton style : ton d'écriture, style visuel.
7. Tes règles pour Claude (exemples : « tu prépares, je valide », « chiffres étiquetés », « pas d'emojis »).
8. Les sujets que tu veux apprendre ou suivre (pour classer tes résumés de vidéos et d'articles).
9. Tes outils (Claude chat, Cowork, Claude Code, Notion, Gmail, GitHub…).
10. Où créer le dossier.

Si une réponse manque, mets « À compléter » et continue : on n'invente rien.

### 3. Construire
1. Écris les réponses dans `reponses.json` (format : `../exemples/reponses-exemple.json`).
2. Lance `python3 ../scripts/creer_aios.py --dossier "<chemin>/AIOS" --config reponses.json`. Le script crée toute l'arborescence, les notes reliées, les modèles, les agents et la configuration Obsidian (couleurs du graphe, dossier des modèles). Il n'écrase jamais un fichier existant.
3. Ajoute la ligne `Niveau : avancé` sous le titre du `CLAUDE.md` créé.
4. Lance `python3 ../scripts/verifier_liens.py "<chemin>/AIOS"` : il doit afficher « 1 groupe ». Sinon, ajoute `↑ [[pôle]]` aux notes listées et relance. (`relier_orphelins.py` ne touche pas une note modifiée depuis moins de 5 h : il sert à l'entretien, pas juste après la création.)
5. Sans Python : crée les fichiers de `../exemples/arborescence.md` avec l'outil d'écriture, chacun terminé par `↑ [[pôle]]`. Sans accès au disque : génère les fichiers dans l'espace de travail et livre un zip à décompresser.

### 4. Brancher, en 4 étapes pour l'utilisateur
1. Obsidian → « Ouvrir un dossier comme coffre » → le dossier AIOS → « Faire confiance ».
2. Ctrl+G pour la vue graphe, ouvrir `Toi` puis `INDEX`.
3. Ajouter le dossier AIOS à chaque chat Claude qui doit s'en servir (Cowork, Claude Code, chats liés à l'ordinateur).
4. Ajouter dans les préférences globales de Claude : « Mon AIOS est le dossier <chemin> : lis INDEX.md puis 04-second-cerveau avant de me poser une question sur moi, et notes-y chaque décision, erreur ou info durable au moment où elle arrive. Quand je dis « vas-y », reprends où j'en suis. »

Facultatif, pour un coffre qui grossit : le module Obsidian **Smart Connections** (recherche par le sens, gratuit, local), et son serveur MCP en lecture seule pour que Claude Code l'interroge.

Puis passe en mode mémoire et crée la première note de session.

Retour : [[02-skills/memoire-relais/SKILL|SKILL memoire-relais]]
