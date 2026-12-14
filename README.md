<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-light.svg">
    <img src="assets/logo-dark.svg" width="240" alt="Memoire Relais">
  </picture>
</p>

<p align="center">
  <img alt="Licence MIT" src="https://img.shields.io/badge/licence-MIT-ffffff?style=flat-square&labelColor=151515">
  <img alt="Skill Claude" src="https://img.shields.io/badge/Claude-skill-ffffff?style=flat-square&labelColor=151515">
  <img alt="Version 2.4.0" src="https://img.shields.io/badge/version-2.4.0-ffffff?style=flat-square&labelColor=151515">
</p>

# memoire-relais — Memoire Relais

**Un second cerveau qui se lit au début de chaque session, s'écrit au moment où ça arrive, et une passation qui ne perd rien d'un chat ou d'une session à l'autre.**
*Memory and lossless handoff between sessions and chats.*

## ✦ Ce que fait le skill

| | |
|---|---|
| **Lire** | Au début de la session : index, profil, STATE, erreurs. |
| **Noter** | Décision, erreur, idée, source : une ligne tout de suite, sans doublon (`avant_ecrire.py`), graphe Obsidian en un seul groupe. |
| **Relais session** | STATE.md réécrit sur gabarit, contrôlé par script, relais sur place (`/clear`) avec déclencheurs étendus (60 % contexte, ressources, grosse demande, 20 messages) et réaffichage des images/aperçus et du contexte dès la reprise. |
| **Relais chat** | Mémoire du chat + prompt d'ouverture, ou bloc de passation sans fichiers. |
| **Création** | Mode débutant ou avancé pour créer son AIOS (`creer_aios.py`). |

## ✦ Installation

**Télécharger** : bouton vert **Code → Download ZIP**, ou :

```bash
git clone https://github.com/restdigital/memoire-relais.git
```

**Claude Code** (pour tous tes projets) :

```bash
cp -r memoire-relais/skills/memoire-relais ~/.claude/skills/
```

**Claude (app et web)** : importe le fichier [`memoire-relais.zip`](memoire-relais.zip) dans les réglages des skills de Claude.

## ✦ Utilisation

- « Reprends où on en était. »
- « Relais. »
- « Note ça. »

## ✦ Créer ton propre système · Build your own AI system

Dis « crée mon second cerveau ». L'agent pose ses questions une à une, puis construit le dossier, les règles et la mémoire.
*Say "build my second brain": the agent asks a few questions, then creates the folder, rules and memory.*

| Mode | Ce que tu obtiens |
|:---|:---|
| **Débutant** | Un coffre de notes reliées, aucun code |
| **Avancé** | Projets, agents, scripts d'entretien et relais |

## ✦ Structure

```
memoire-relais/
├── skills/memoire-relais/
│   ├── SKILL.md
│   ├── CHANGELOG.md
│   ├── references/   règle de relais, gabarit STATE, lire et noter, reprise, passation de chat, création
│   ├── exemples/     STATE d'exemple, arborescence, réponses
│   └── scripts/      journal, avant_ecrire, controle_state, controle_aios, rappels, consolider, creer_aios...
├── memoire-relais.zip
└── assets/             bannière
```

## ✦ Voir aussi

[clearmind](https://github.com/restdigital/clearmind) · [ecom-advanced](https://github.com/restdigital/ecom-advanced) · [design-horizon](https://github.com/restdigital/design-horizon) · [publication-check](https://github.com/restdigital/publication-check) · [memoire-relais](https://github.com/restdigital/memoire-relais)

## ✦ Licence

[MIT](LICENSE). Historique des versions : [CHANGELOG](CHANGELOG.md).
