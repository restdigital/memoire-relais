"""Contrôle d'un STATE.md avant relais : sections, taille, secrets, prochaine action.

Usage : python controle_state.py <STATE.md> [<STATE.md> ...]
        python controle_state.py --bloc <bloc.md>   (bloc de passation d'un chat sans fichiers, 6 sections)
        python controle_state.py --selftest
Sortie : 1re ligne PASSE ou ÉCHOUE par fichier, puis ERREUR (bloquant) et AVERTISSEMENT.
Code retour 1 si un fichier échoue. Lecture seule ; un secret trouvé n'est jamais affiché.
"""
import re
import sys
import unicodedata

MAX_LIGNES = 80
MAX_CARACTERES = 10_000
SECTIONS = [
    "Reprise exacte", "Objectif", "Décidé", "Demandes ouvertes",
    "Pièges déjà rencontrés", "Fichiers, liens et chiffres clés",
    "Outils et connecteurs", "Attend une validation", "Questions ouvertes",
]
# Éléments de « Reprise exacte » : (libellé cherché sans accents, nom affiché, bloquant)
ELEMENTS = [
    ("prochaine action", "Prochaine action", True),
    ("tache en cours", "Tâche en cours", False),
    ("derniere action", "Dernière action", False),
    ("fichiers touches", "Fichiers touchés", False),
    ("ne pas refaire", "Ne pas refaire", False),
]
SECRETS = [
    ("clé API (sk-)", r"sk-[A-Za-z0-9_-]{20,}"),
    ("jeton GitHub", r"gh[pousr]_[A-Za-z0-9]{30,}"),
    ("clé AWS", r"AKIA[0-9A-Z]{16}"),
    ("jeton Slack", r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    ("clé Google", r"AIza[0-9A-Za-z_-]{35}"),
    ("jeton JWT", r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    ("clé privée", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("ligne .env", r"(?m)^[A-Z][A-Z0-9_]{2,}=\S{8,}"),
    # jusqu'à 40 caractères entre le mot et « : » (« mot de passe admin Shopify : ... ») ; valeur avec un chiffre, pas une date
    ("mot de passe ou clé en clair",
     r"(?i)\b(password|passwd|mot de passe|mdp|api[_ -]?key|secret|token|jeton|cl[ée] api)\b[^:=\n]{0,40}?[:=][ \t]*(?=\S*\d)(?![\[<(])(?!\d{4}-\d\d-\d\d)\S{6,}"),
]
BLOC = ["Objectif", "Décisions", "État", "Fichiers", "Contexte", "Point d'arrêt"]  # passation-chat.md, cas B


def plat(s):
    """Minuscules sans accents, pour comparer les libellés."""
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def luhn(chiffres):
    total = 0
    for i, c in enumerate(reversed(chiffres)):
        n = int(c) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0


def sections(texte):
    """Liste (titre, numéro de ligne, lignes de contenu) des sections de niveau 2."""
    res = []
    for no, ligne in enumerate(texte.splitlines(), 1):
        if ligne.startswith("## "):
            res.append((ligne[3:].strip(), no, []))
        elif res:
            res[-1][2].append(ligne)
    return res


def controler(texte):
    erreurs, avert = [], []
    lignes = texte.splitlines()
    if len(lignes) > MAX_LIGNES:
        erreurs.append(f"{len(lignes)} lignes (max {MAX_LIGNES}) : déplacer l'historique dans recaps/ ou DECISIONS.md")
    if len(texte) > MAX_CARACTERES:
        erreurs.append(f"{len(texte)} caractères (max {MAX_CARACTERES})")

    trouvees = sections(texte)
    rang = {}
    for titre, no, contenu in trouvees:
        attendue = next((s for s in SECTIONS if plat(titre).startswith(plat(s))), None)
        if attendue is None:
            avert.append(f"l.{no} section hors gabarit « {titre} » : la fondre dans une section du gabarit (on remplace, on n'empile pas)")
            continue
        if attendue in rang:
            erreurs.append(f"l.{no} section « {attendue} » en double")
        rang.setdefault(attendue, (len(rang), contenu))
        if not any(l.strip() and not l.startswith("#") for l in contenu):
            erreurs.append(f"l.{no} section « {attendue} » vide (écrire au moins « aucun »)")
    for s in SECTIONS:
        if s not in rang:
            erreurs.append(f"section manquante : ## {s}")
    ordre = [s for s in SECTIONS if s in rang]
    if ordre != sorted(ordre, key=lambda s: rang[s][0]):
        avert.append("sections dans le désordre (ordre du gabarit : " + " · ".join(SECTIONS) + ")")

    if "Reprise exacte" in rang:
        reprise = rang["Reprise exacte"][1]
        bloc = plat("\n".join(reprise))
        for cle, nom, bloquant in ELEMENTS:
            if cle not in bloc:
                (erreurs if bloquant else avert).append(f"Reprise exacte : « {nom} » absent")
        if not re.search(r"\[[x>X ]\]", bloc):
            avert.append("Reprise exacte : pas de plan [x] fait / [>] en cours / [ ] à faire")
        elif bloc.count("[>]") > 1:
            avert.append("Reprise exacte : plusieurs étapes [>] en cours (une seule attendue)")
        prochaine = next((l for l in reprise if "prochaine action" in plat(l)), "")
        if prochaine:
            p = plat(prochaine)
            if not re.search(r"[/\\`]|\.(md|py|ps1|json|txt|html|ts|js)\b|python |npm |git ", p):
                avert.append("Prochaine action : ni fichier ni commande (le prochain Claude devra deviner où agir)")
            if not re.search(r"verif|attendu|controle|doit (afficher|donner|repondre)|test", p):
                avert.append("Prochaine action : pas de résultat attendu ni de façon de vérifier")

    for nom, motif in SECRETS:
        for m in re.finditer(motif, texte):
            no = texte.count("\n", 0, m.start()) + 1
            erreurs.append(f"l.{no} secret probable ({nom}) : remplacer par « [secret retiré] » + où le retrouver")
    for m in re.finditer(r"(?<![\d.])\d(?:[ -]?\d){12,18}(?![\d.])", texte):
        chiffres = re.sub(r"\D", "", m.group())
        if luhn(chiffres):
            no = texte.count("\n", 0, m.start()) + 1
            erreurs.append(f"l.{no} numéro de carte probable : le retirer")
    if re.search(r"(?i)<A_REMPLIR", re.sub(r"`[^`\n]*`", "", texte)):  # entre backticks = recopié tel quel (lien réel)
        erreurs.append("gabarit non rempli : il reste des <A_REMPLIR> hors backticks")
    return erreurs, avert


def controler_bloc(texte):
    """Bloc de passation d'un chat sans fichiers (cas B) : 6 sections numérotées, 300 à 900 mots, secrets."""
    erreurs = []
    titres = [plat(re.sub(r"^\d+\.\s*", "", t)) for t, _, _ in sections(texte)]
    for s in BLOC:
        if not any(t.startswith(plat(s)) for t in titres):
            erreurs.append(f"section manquante : ## {s}")
    mots = len(re.findall(r"\w+", texte))
    if not 300 <= mots <= 900:
        erreurs.append(f"{mots} mots (300 à 900 attendus)")
    if "prochaine action" not in plat(texte):
        erreurs.append("Point d'arrêt : « prochaine action » absente")
    for nom, motif in SECRETS:
        for m in re.finditer(motif, texte):
            erreurs.append(f"l.{texte.count(chr(10), 0, m.start()) + 1} secret probable ({nom})")
    return erreurs, []


def selftest():
    bon = "# STATE\n" + "\n".join(f"## {s}\n- aucun" for s in SECTIONS[1:])
    bon = bon.replace("# STATE\n", "# STATE\n## Reprise exacte\n- Tâche en cours : test\n- [x] a\n- [>] b\n"
                      "- Dernière action : x -> OK\n- Fichiers touchés : a.md — fait — rien\n"
                      "- Prochaine action : `python a.py` ; attendu PASSE ; vérifier la 1re ligne\n- Ne pas refaire : a\n")
    e, a = controler(bon)
    assert e == [] and a == [], (e, a)
    e, _ = controler(bon.replace("Prochaine action", "Suite"))
    assert any("Prochaine action" in x for x in e)
    e, _ = controler(bon.replace("## Objectif\n- aucun", "## Objectif\n"))
    assert any("vide" in x for x in e)
    e, _ = controler(bon.replace("## Questions ouvertes", "## Autre"))
    assert any("manquante : ## Questions ouvertes" in x for x in e)
    e, _ = controler(bon + "\n" * 90)
    assert any("lignes" in x for x in e)
    e, _ = controler(bon + "\ntoken = ghp_" + "a1" * 18)
    assert any("secret" in x for x in e)
    e, _ = controler(bon + "\nmot de passe : [secret retiré] (gestionnaire)\ncarte 4111 1111 1111 1111")
    assert len([x for x in e if "secret" in x]) == 0 and any("carte" in x for x in e), e
    e, _ = controler(bon + "\ndates 2026-11-20 et 20/11/2026, tél 06 12 34 56 78")
    assert e == [], e
    # banc 20/11 : mots entre « mot de passe » et « : » laissaient passer la valeur
    e, _ = controler(bon + "\n- mot de passe admin Shopify : Bougie2026!")
    assert any("secret" in x for x in e), e
    e, _ = controler(bon + "\n- mot de passe admin : [secret retiré] (gestionnaire)\n- jeton GitHub : à révoquer (voir 1Password)\n- secret : 2026-11-20")
    assert e == [], e
    # un lien réel avec <A_REMPLIR> entre backticks est recopié tel quel ; hors backticks il reste un trou
    assert controler(bon + "\n- lien : `https://exemple.fr/<A_REMPLIR>`")[0] == []
    assert controler(bon + "\n- lien : <A_REMPLIR>")[0]
    corps = " ".join(["mot"] * 320)
    blocb = "\n".join(f"## {i}. {s}\n{corps if i == 1 else '- prochaine action : x' if i == 6 else '- aucun'}" for i, s in enumerate(BLOC, 1))
    assert controler_bloc(blocb)[0] == [], controler_bloc(blocb)
    assert controler_bloc(blocb.replace("## 5. Contexte", "## 5. Autre"))[0]
    print("selftest OK")


def main(chemins):
    sys.stdout.reconfigure(encoding="utf-8")
    if chemins == ["--selftest"]:
        return selftest()
    bloc = "--bloc" in chemins
    chemins = [c for c in chemins if c != "--bloc"]
    if not chemins:
        sys.exit(__doc__)
    echec = False
    for chemin in chemins:
        with open(chemin, encoding="utf-8", errors="replace") as f:
            texte = f.read()
        erreurs, avert = (controler_bloc if bloc else controler)(texte)
        echec |= bool(erreurs)
        print(f"{'ÉCHOUE' if erreurs else 'PASSE'} : {chemin} ({len(texte.splitlines())} lignes, {len(texte)} caractères, "
              f"{len(erreurs)} erreur(s), {len(avert)} avertissement(s))")
        for x in erreurs:
            print("  ERREUR :", x)
        for x in avert:
            print("  AVERTISSEMENT :", x)
    sys.exit(1 if echec else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
