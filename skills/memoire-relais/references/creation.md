# Creating a second brain (beginner or advanced)

Adapted from the complete memoire-aios 2.3.0 reference. Paths are relative to this `references/` folder. After setup, return to SKILL.md (READ, RECORD, SESSION HANDOFF).

## First setup question

Ask only this question and wait for an answer.

> « On va créer ton second cerveau. Tu préfères la version **débutant** (quelques dossiers de notes, rien de technique) ou **avancé** (un système complet avec projets, agents et scripts) ? Si tu hésites, prends débutant : on pourra passer à l'avancé plus tard. »

For « débutant », « simple », « je ne sais pas » or no preference, use **beginner mode**. For « avancé », use **advanced mode**.

---

## Beginner mode

Use no agents, inboxes, Git or mods. Keep scripts optional. Use simple terms such as « coffre » for the folder and « note » for a file. Ask one question at a time with a default the user can accept in one word.

### 1. Check folder access
- In Cowork, the folder selected under « travailler dans un dossier » is the vault. If the user has not selected one, say « Crée un dossier vide, par exemple Mon coffre dans Documents, puis choisis-le sous la zone de message. Un dossier dédié, jamais tout Documents ni le Bureau. »
- Without file access (plain chat), explain the limitation in one sentence, then provide each note in a copyable block with its filename. Never claim a note was saved unless it was.

### 2. Ask these questions one at a time
1. « Comment tu t'appelles, et que fais-tu dans la vie, en une ou deux phrases ? »
2. « Qu'est-ce que tu veux réussir dans les prochains mois ? Deux ou trois choses suffisent. »
3. « Comment tu aimes travailler avec moi ? Par exemple : réponses courtes, tutoiement, me demander avant de modifier un texte. »
4. « Quels grands thèmes veux-tu ranger ? Je te propose : Activité, Communication, Admin, Formations. Tu gardes, tu enlèves ou tu ajoutes. »
5. « Y a-t-il des mots ou des choses que je ne dois jamais écrire pour toi ? » (optional)

When an answer is missing, write « À compléter » and continue. Never invent information.

### 3. Create notes with the file-writing tool
Create each file directly. No script is required. Add to existing files without overwriting them.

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

File contents
- Give `Accueil.md` the title « Accueil », one sentence about the user and links to every other note, including `[[Moi/Identité|Identité]]`, `[[Moi/Objectifs|Objectifs]]`, each record in `Moi`, every topic page, `[[Notes en vrac/Notes en vrac|Notes en vrac]]`, `[[Plus tard/Plus tard|Plus tard]]`, `[[Archives/Archives|Archives]]` and `[[Journal]]`.
- Give each other note a title, content (the user's answers or « À compléter ») and the final line `↑ [[Accueil]]`.
- In `Mes décisions.md` and `Ce que Claude a appris de moi.md`, use one line per entry in the format `AAAA-MM-JJ : ... : pourquoi`.
- Start `Journal.md` with `AAAA-MM-JJ : création du coffre`.
- Use this template for `CLAUDE.md`.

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

### 4. Verify that everything is linked
- If Python is available, `python3 ../scripts/verifier_liens.py "<coffre>"` must report « 1 groupe ». Otherwise add `↑ [[Accueil]]` to the listed notes and rerun.
- Without Python, reread each new note and verify that it links to `Accueil` directly or through a linked page. Check that `Accueil.md` lists every record.

### 5. Explain the next steps in 3 lines
1. « Ton coffre est prêt. À chaque séance, choisis ce dossier dans Cowork : je lis ton Accueil et tes fiches avant de répondre. »
2. « Dis "note ça" ou "retiens" quand tu veux garder quelque chose ; je note aussi tout seul tes décisions et tes corrections. »
3. « Plus tard, si tu veux voir tes notes sous forme de graphe : installe Obsidian (gratuit, obsidian.md) et ouvre ce dossier comme coffre. Rien à changer dans les notes. »

## Advanced mode

### 1. Explain the plan in 4 lines
Describe what you will build, where (a folder, default `Bureau/AIOS`), why the graph view requires **Obsidian** (free, obsidian.md) and how all existing content will be preserved.

### 2. Ask all questions together using the question tool if available, otherwise a list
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

For missing answers, enter « À compléter » and continue without guessing.

### 3. Build the workspace
1. Save answers in `reponses.json` using the format in `../exemples/reponses-exemple.json`.
2. Run `python3 ../scripts/creer_aios.py --dossier "<chemin>/AIOS" --config reponses.json`. The script creates the entire directory tree, linked notes, templates, agents and Obsidian configuration (graph colors, templates folder). It never overwrites an existing file.
3. Insert `Niveau : avancé` below the title in the generated `CLAUDE.md`.
4. Run `python3 ../scripts/verifier_liens.py "<chemin>/AIOS"`. It must report « 1 groupe ». Otherwise add `↑ [[pôle]]` to the listed notes and rerun. Use `relier_orphelins.py` for later maintenance because it skips notes modified within the past 5 h.
5. Without Python, use the file-writing tool to create the files in `../exemples/arborescence.md`, ending each with `↑ [[pôle]]`. Without disk access, generate the files in the workspace and deliver a zip archive for extraction.

### 4. Give the user these 4 connection steps
1. Obsidian → « Ouvrir un dossier comme coffre » → le dossier AIOS → « Faire confiance ».
2. Ctrl+G pour la vue graphe, ouvrir `Toi` puis `INDEX`.
3. Ajouter le dossier AIOS à chaque chat Claude qui doit s'en servir (Cowork, Claude Code, chats liés à l'ordinateur).
4. Ajouter dans les préférences globales de Claude : « Mon AIOS est le dossier <chemin> : lis INDEX.md puis 04-second-cerveau avant de me poser une question sur moi, et notes-y chaque décision, erreur ou info durable au moment où elle arrive. Quand je dis « vas-y », reprends où j'en suis. »

For a growing vault, consider the optional Obsidian **Smart Connections** module (free local semantic search) and its read-only MCP server so Claude Code can query it.

Then switch to memory mode and create the first session note.

Return to [[02-skills/memoire-relais/SKILL|SKILL memoire-relais]]
