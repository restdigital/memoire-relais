"""Anti-doublon du second cerveau (idée tirée de la méthode « LLM Wiki » d'Andrej Karpathy).
À lancer depuis la racine du coffre (le dossier qui contient 04-second-cerveau).
Usage manuel : python scripts/avant_ecrire.py "titre de la note" [mots du sujet...]
  -> liste les notes existantes proches : ENRICHIR l'une d'elles plutôt que créer un doublon.
Hook PreToolUse (Write) de Claude Code, facultatif : python -X utf8 scripts/avant_ecrire.py --hook
  -> à la CRÉATION d'une note .md dans 04-second-cerveau, si des notes proches existent, refuse UNE fois
     (code 2, la liste est donnée à l'agent) ; le même chemin réessayé dans les 15 min passe.
  -> dans Connaissances/Sources, rappelle le filtre « utile ou nulle part ».
Self-test : python scripts/avant_ecrire.py --selftest"""
import difflib, hashlib, json, os, re, sys, tempfile, time, unicodedata

AIOS = os.path.abspath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())  # racine du coffre
CERVEAU = os.path.join(AIOS, "04-second-cerveau")
IGNORE = {"Modèles", "_brouillon", "Sessions", "Récaps"}  # notes datées ou modèles : pas de doublon à chercher
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}\s*")  # préfixe date des Décisions : ne compte pas dans la ressemblance
VIDES = set("de du des la le les un une et ou a au aux en pour par sur avec sans dans the of and to for in on".split())
FILTRE = ("FILTRE SOURCES (utile ou nulle part) : garde cette fiche seulement si OUI aux 3 : 1) sert un projet actif "
          "ou une décision proche ; 2) info nouvelle, pas déjà dans le cerveau ; 3) utile dans plus d'un mois. Sinon : "
          "pas de fiche, une ligne dans _registre/sources-ecartees.md (date | source | pourquoi écartée).")


def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def mots(t):
    return {m for m in norm(t).split() if len(m) > 2 and m not in VIDES}


def proches(titre, extra="", n=6, racine=CERVEAU, exclure=None):
    titre = DATE.sub("", titre)
    cible, cle = norm(titre), mots(titre) | mots(extra)
    res = []
    for d, sous, fs in os.walk(racine):
        sous[:] = [s for s in sous if s not in IGNORE and not s.startswith(".")]
        for f in fs:
            p = os.path.join(d, f)
            if not f.endswith(".md") or (exclure and os.path.normcase(p) == os.path.normcase(exclure)):
                continue
            t = DATE.sub("", f[:-3])
            ratio = difflib.SequenceMatcher(None, cible, norm(t)).ratio()
            commun = len(cle & mots(t))
            score = ratio + 0.25 * commun
            if ratio >= 0.75 or (commun >= 2 and score >= 0.8):  # seuils réglés sur 6 titres de test
                res.append((round(score, 2), os.path.relpath(p, AIOS)))
    return sorted(res, reverse=True)[:n]


def hook():
    try:
        e = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # entrée illisible : ne pas gêner le travail
    p = (e.get("tool_input") or {}).get("file_path", "")
    if not p.lower().endswith(".md"):
        sys.exit(0)
    p = os.path.normpath(p)
    if not os.path.normcase(p).startswith(os.path.normcase(CERVEAU) + os.sep) or os.path.exists(p):
        sys.exit(0)  # hors du cerveau, ou modification d'une note existante
    rel = os.path.relpath(p, CERVEAU).split(os.sep)
    if rel[0] in IGNORE:
        sys.exit(0)
    marque = os.path.join(tempfile.gettempdir(), "aios-avant-ecrire-" + hashlib.md5(p.lower().encode()).hexdigest())
    if os.path.exists(marque) and time.time() - os.path.getmtime(marque) < 900:
        sys.exit(0)  # déjà averti pour ce chemin : l'agent a choisi de créer
    titre = os.path.basename(p)[:-3]
    corps = (e.get("tool_input") or {}).get("content", "")[:2000]
    liste = proches(titre, corps)
    source = len(rel) > 2 and rel[0] == "Connaissances" and rel[1] == "Sources"
    if not liste and not source:
        sys.exit(0)
    open(marque, "w").close()
    msg = [f"ANTI-DOUBLON : nouvelle note « {titre} »."]
    if liste:
        msg.append("Notes proches déjà dans le cerveau : ENRICHIS l'une d'elles (Edit, section ou ligne ajoutée) au lieu d'en créer une nouvelle :")
        msg += [f"  - {r} (score {s})" for s, r in liste]
    if source:
        msg.append(FILTRE)
    msg.append("Si la nouvelle note est vraiment justifiée, relance exactement le même Write : il passera.")
    print("\n".join(msg), file=sys.stderr)
    sys.exit(2)


def recents(heures=26):
    """Contrôle de nuit : notes du cerveau créées ou modifiées depuis `heures` h qui ont un doublon probable."""
    lim, n = time.time() - heures * 3600, 0
    for d, sous, fs in os.walk(CERVEAU):
        sous[:] = [s for s in sous if s not in IGNORE and not s.startswith(".")]
        for f in fs:
            p = os.path.join(d, f)
            if f.endswith(".md") and os.path.getmtime(p) > lim:
                r = proches(f[:-3], exclure=p, n=2)
                if r and r[0][0] >= 1.3:  # 1.3 : seuil serré, les notes-pivot courtes (Obsidian, Skills) sortent à 1.0-1.25
                    n += 1
                    print(f"{os.path.relpath(p, AIOS)} <-> {r[0][1]} (score {r[0][0]})")
    print(f"doublons probables sur notes de moins de {heures} h : {n}")


def selftest():
    d = tempfile.mkdtemp(prefix="tmp-avant-ecrire-")
    for nom in ("Erreurs/Exemple copié au lieu du genre.md", "Connaissances/Outils-et-API/Obsidian.md", "Sessions/2026-11-24.md"):
        os.makedirs(os.path.join(d, os.path.dirname(nom)), exist_ok=True)
        open(os.path.join(d, nom), "w", encoding="utf-8").write("x")
    r = [x for _, x in proches("Exemple copie au lieu du genre (2)", racine=d)]
    assert any("Exemple copié" in x for x in r), r
    assert proches("Recette de crêpes", racine=d) == [], "faux positif"
    assert proches("2026-11-24", racine=d) == [], "Sessions doit être ignoré"
    os.makedirs(os.path.join(d, "Récaps", "Quotidien"), exist_ok=True)
    open(os.path.join(d, "Récaps", "Quotidien", "2026-11-23-controles.md"), "w").write("x")
    os.makedirs(os.path.join(d, "Skills"), exist_ok=True)
    open(os.path.join(d, "Skills", "claude-video-vision.md"), "w").write("x")
    for faux in ("2026-11-24 Décision prix boutique", "Style vidéo motivation"):  # faux refus trouvés en test
        assert proches(faux, racine=d) == [], (faux, proches(faux, racine=d))
    print("OK : avant-ecrire selftest (doublon trouvé, pas de faux positif, Sessions ignoré)", d)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--hook"]:
        hook()
    elif a[:1] == ["--recents"]:
        recents()
    elif a[:1] == ["--selftest"]:
        selftest()
    elif a:
        r = proches(a[0], " ".join(a[1:]))
        print("\n".join(f"{s}  {p}" for s, p in r) if r else "Aucune note proche : tu peux créer la note.")
    else:
        sys.exit(__doc__)
