"""Contrôles mécaniques d'ecom-marque. Aucun appel réseau.

Usage :
  python controle_marque.py --nom Plixo Crete-Up
  python controle_marque.py --descripteur "NOOMI"            (libellé complet)
  python controle_marque.py --descripteur "NOOMI" --suffixe  (préfixe suivi d'un suffixe dynamique)
  python controle_marque.py --contraste "#0B1B33" "#FFFFFF"
  python controle_marque.py --fichier chemin/MARQUE.md [--exemple]
  python controle_marque.py --logo logo.png [--zone x0,y0,x1,y1] [--sortie dossier]
      (test des 32 px : planche <nom>-test-32px.png à regarder + HEX dominants mesurés ; Pillow)
  python controle_marque.py --plafond chemin/DECISIONS.md   (lignes budget / plafond chiffrées, datées, de la
      plus récente à la plus ancienne ; la plus récente non « à trancher » est marquée « fait foi »)
  python controle_marque.py --pack plixo      (bon de commande du pack de profil : fichier, taille, format ;
      tailles = references/pack-profil-tailles.md, étiquetées là-bas)
  python controle_marque.py --test
Depuis la racine du dépôt : python scripts/controle_marque.py ...
Code de sortie 1 si un contrôle échoue, 2 si la commande est mal écrite.
"""
import re
import sys

VOYELLES = "aeiouy"
INTERDITS_DESC = set("<>\\'\"*")
TITRE = re.compile(r"^#{1,6}\s*§?\s*(\d{1,2})\b", re.M)


PACK = [  # (usage, largeur, hauteur, format) ; étiquettes et sources : references/pack-profil-tailles.md
    ("favicon", 512, 512, "png"), ("logo-horizontal", 1200, 400, "png-transparent"),
    ("logo-carre", 1024, 1024, "png"), ("profil-rond", 800, 800, "png"),
    ("partage-lien", 1200, 630, "jpg"), ("couverture-facebook", 1640, 624, "jpg"),
    ("banniere-youtube", 2560, 1440, "jpg"), ("entete-email", 1200, 400, "png"),
    ("signature-email", 400, 133, "png"), ("sticker-4cm", 1200, 1200, "svg-ou-png"),
]


def bon_pack(slug):
    return "\n".join(f"{slug}_{u}_{w}x{h}.{f.split('-')[0]}  ({f})" for u, w, h, f in PACK)


def controle_nom(nom):
    """Critères 1 à 3 de nom-de-marque.md §2. Rend (verdict, raisons)."""
    raisons = []
    if not re.fullmatch(r"[A-Za-z]+", nom):
        raisons.append("caractère hors a-z (accent, ç, chiffre, tiret ou espace)")
    lettres = len(nom)
    if not 4 <= lettres <= 8:
        raisons.append(f"{lettres} caractères (visé 4 à 8)")
    syllabes = len(re.findall(f"[{VOYELLES}]+", nom.lower()))
    if not 1 <= syllabes <= 3:
        raisons.append(f"{syllabes} groupes de voyelles (visé 1 à 3)")
    if re.search(r"(.)\1", nom.lower()):
        raisons.append("lettre doublée : vérifier qu'on l'écrit juste à l'oreille")
    raisons += pieges_sens(nom)
    graves = [r for r in raisons if not r.startswith(("lettre doublée", "sens possible"))]
    verdict = "OK" if not graves else ("RÉSERVE" if len(graves) == 1 else "ÉCARTÉ")
    return verdict, raisons


def pieges_sens(nom, langues=None):
    """Morceaux du nom qui ont un sens gênant dans une langue de marché (references/pieges-sens.csv) : avis à l'oreille.
    shortcut: liste courte (EN, DE, FR, ES, IT), jamais une preuve d'absence ; un natif du marché relit toujours."""
    import csv
    import os
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "pieges-sens.csv")
    if not os.path.exists(chemin):
        return ["sens possible : liste de pièges absente (references/pieges-sens.csv), relecture d'un natif obligatoire"]
    with open(chemin, encoding="utf-8", newline="") as f:
        lignes = list(csv.DictReader(f))
    bas = nom.lower()
    return [f"sens possible ({l['langue']}) : « {l['motif']} » = {l['sens']}, à faire écouter par un natif"
            for l in lignes if (not langues or l["langue"] in langues) and l["motif"] in bas]


RAPPEL_CONFLIT = ("forme seulement : conflit de marque NON vérifié (registres de l'office du marché, noms de la niche "
                  "dans les places de marché et les pubs : references/verification-depot.md)")


def controle_descripteur(texte, suffixe=False):
    """Zone commune Stripe (5-22) et Shopify Payments (2-19) ; préfixe Stripe 2-10 si suffixe dynamique."""
    erreurs = []
    bornes = (2, 10) if suffixe else (5, 19)
    if not bornes[0] <= len(texte) <= bornes[1]:
        quoi = "préfixe avec suffixe dynamique" if suffixe else "zone commune"
        erreurs.append(f"{len(texte)} caractères ({quoi} : {bornes[0]} à {bornes[1]})")
    if any(ord(c) > 126 or ord(c) < 32 for c in texte):
        erreurs.append("caractère non latin ou accentué")
    if INTERDITS_DESC & set(texte):
        erreurs.append("caractère interdit parmi < > \\ ' \" *")
    if not re.search(r"[A-Za-z]", texte):
        erreurs.append("aucune lettre")
    return erreurs


def luminance(hexa):
    h = hexa.lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", h):
        raise ValueError(f"couleur invalide : {hexa}")
    canaux = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        canaux.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = canaux
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def sections(texte):
    """{numéro: texte entre ce titre et le titre suivant, quel qu'il soit}."""
    titres = list(re.finditer(r"^#{1,6}.*$", texte, re.M))
    rendu = {}
    for i, t in enumerate(titres):
        m = TITRE.match(t.group(0))
        if m:
            fin = titres[i + 1].start() if i + 1 < len(titres) else len(texte)
            rendu[int(m.group(1))] = texte[t.end():fin]
    return rendu


NON_TRAITE = re.compile(r"\s*non trait[ée]", re.I)
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{4}\b")


def controle_fichier(texte, exemple=False):
    """MARQUE.md : verdict, sections 0 à 13 non vides, ® seulement si enregistrée, EI, descripteur du §8,
    plafond cité en §0, test 32 px daté en §5, et en mode C sections non touchées marquées « non traité »."""
    erreurs = []
    if not re.search(r"^\**Verdict\**\s*:", texte, re.M | re.I):
        erreurs.append("ligne « Verdict : » absente")
    secs = sections(texte)
    manque = sorted(set(range(14)) - set(secs))
    if manque:
        erreurs.append("sections absentes : " + ", ".join(map(str, manque)))
    vides = sorted(n for n, corps in secs.items() if n < 14 and not corps.strip())
    if vides:
        erreurs.append("sections vides : " + ", ".join(map(str, vides)))
    tete = secs.get(0, "")
    if not re.search(r"plafond[^\n]{0,80}?(«[^»]+»|\"[^\"]+\"|INCONNU)", tete, re.I):
        erreurs.append("§0 : plafond ni cité entre guillemets ni dit INCONNU")
    if re.search(r"\bmode\s*C\b", tete, re.I):
        m = re.search(r"sections? touchées?\s*:\s*([\d ,et§]+)", tete, re.I)
        if not m:
            erreurs.append("§0 mode C : « sections touchées : <numéros> » absent")
        else:
            touchees = {int(n) for n in re.findall(r"\d+", m.group(1))} | {0, 13}
            oubli = sorted(n for n, c in secs.items() if n < 14 and n not in touchees
                           and c.strip() and not NON_TRAITE.match(c))
            if oubli:
                erreurs.append("mode C : sections non touchées rédigées (« non traité » attendu) : "
                               + ", ".join(map(str, oubli)))
    traite = {n: not NON_TRAITE.match(c) for n, c in secs.items()}
    if traite.get(5) and not ("32 px" in secs[5] and (DATE.search(secs[5]) or re.search(r"non fait", secs[5], re.I))):
        erreurs.append("§5 : test « 32 px » ni daté (AAAA-MM-JJ ou JJ/MM/AAAA) ni dit « non fait »")
    if not exemple and "<A_REMPLIR" in texte:
        erreurs.append("<A_REMPLIR> restant (permis seulement avec --exemple)")
    # ® collé à un nom = usage ; « ® interdit », « sans ® », « pas de ® » dans une règle n'en sont pas
    usages = [m for m in re.findall(r"(\w+) ?®", texte) if m.lower() not in ("sans", "de", "aucun", "ni")]
    if usages and not re.search(r"enregistr[ée]e le", texte, re.I):
        erreurs.append("® accolé à un nom sans « enregistrée le <date> »")
    # forme juridique de tout pays (identite-par-pays.md d'expert-ecom), pas seulement la micro française
    if traite.get(10, True) and not re.search(r"\b(EI|SAS|SASU|SARL|EURL|Ltd|Limited|LLP|GmbH|UG|AG|KG|e\.K\.|LLC|Inc|Corp"
                                              r"|S\.?L\.?|S\.?r\.?l\.?|B\.?V\.?|Pty)\b|entrepreneur individuel|sole trader", texte):
        erreurs.append("forme juridique absente (section 10 : EI, Ltd, GmbH, LLC... selon identite-par-pays.md)")
    if traite.get(8):
        m = re.search(r"«\s*([^»]+?)\s*»|\"([^\"]+)\"", secs[8])
        if not m:
            erreurs.append("§8 : descripteur entre guillemets absent")
        else:
            desc = m.group(1) or m.group(2)
            pb = controle_descripteur(desc)
            if pb:
                erreurs.append(f"§8 : descripteur « {desc} » invalide : " + " ; ".join(pb))
    return erreurs


PLAFOND = re.compile(r"budget|plafond|d[ée]pense|au total|maximum", re.I)
MONTANT = re.compile(r"\d[\d .,]*\s*(?:€|euros?\b|\$|au total)", re.I)


DATE_ISO = re.compile(r"\b(20\d\d)-(\d\d)-(\d\d)\b")
DATE_FR = re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(20\d\d))?\b")
NON_TRANCHE = re.compile(r"[àa] trancher|en attente", re.I)


def date_ligne(ligne, annee):
    """Première date de la ligne (AAAA-MM-JJ ou JJ/MM[/AAAA]) en AAAA-MM-JJ ; année absente = dernière année lue."""
    m = DATE_ISO.search(ligne)
    if m:
        return "-".join(m.groups())
    m = DATE_FR.search(ligne)
    if m and 1 <= int(m.group(1)) <= 31 and 1 <= int(m.group(2)) <= 12:
        return f"{m.group(3) or annee}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    return None


def lignes_plafond(texte):
    """Lignes qui parlent de budget ou de plafond ET portent un montant (€, euros, $, « au total »).
    Rend [(n° de ligne, extrait, date, statut)], de la plus récente à la plus ancienne. Date = celle de la ligne,
    sinon celle de la dernière ligne datée au-dessus (journal daté). Statut : « fait foi » pour la plus récente
    qui n'est pas « à trancher », « non tranché » pour une ligne à trancher, « plus ancienne » sinon.
    C'est un tri : la ligne se relit entière avant d'être citée."""
    rendu, courante, annee = [], None, "????"
    for n, ligne in enumerate(texte.splitlines(), 1):
        d = date_ligne(ligne, annee)
        if d:
            courante = d
            if not d.startswith("?"):
                annee = d[:4]
        for m in PLAFOND.finditer(ligne):
            extrait = ligne[max(0, m.start() - 40):m.end() + 60]
            if MONTANT.search(extrait):
                rendu.append([n, extrait.strip(), courante or "sans date",
                              "non tranché" if NON_TRANCHE.search(ligne) else "plus ancienne"])
                break
    rendu.sort(key=lambda r: (r[2] != "sans date", r[2], r[0]), reverse=True)
    for r in rendu:
        if r[3] == "plus ancienne" and r[2] != "sans date":
            r[3] = "fait foi"
            break
    return [tuple(r) for r in rendu]


def test_logo(chemin, zone=None, sortie=None):
    """Planche du test des 32 px (32 et 16 px de haut, fond clair et foncé, agrandie x4 au pixel près)
    et HEX dominants des pixels opaques. Rend (chemin de la planche, [(hex, part)])."""
    import os
    from PIL import Image
    im = Image.open(chemin).convert("RGBA")
    if zone:
        im = im.crop(zone)
    b = im.tobytes()
    opaques = [tuple(b[i:i + 3]) for i in range(0, len(b), 4) if b[i + 3] > 128]
    base = Image.new("RGB", (len(opaques) or 1, 1))
    base.putdata(opaques or [(255, 255, 255)])
    q = base.quantize(colors=6)
    pal = q.getpalette()
    total = len(opaques) or 1
    dominants = [("#%02X%02X%02X" % tuple(pal[i * 3:i * 3 + 3]), round(c / total, 2))
                 for c, i in sorted(q.getcolors(), reverse=True)[:5]]
    tuiles = []
    for h in (32, 16):
        w = max(1, round(im.width * h / im.height))
        petit = im.resize((w, h), Image.LANCZOS)
        for fond in ((255, 255, 255), (17, 17, 17)):
            t = Image.new("RGB", (w + 4, h + 4), fond)
            t.paste(petit, (2, 2), petit)
            tuiles.append(t.resize((t.width * 4, t.height * 4), Image.NEAREST))
    planche = Image.new("RGB", (max(t.width for t in tuiles), sum(t.height for t in tuiles)), (128, 128, 128))
    y = 0
    for t in tuiles:
        planche.paste(t, (0, y))
        y += t.height
    nom = os.path.splitext(os.path.basename(chemin))[0] + "-test-32px.png"
    dest = os.path.join(sortie or os.path.dirname(os.path.abspath(chemin)), nom)
    planche.save(dest)
    return dest, dominants


def options_logo(reste):
    """--zone x0,y0,x1,y1 et --sortie dossier, chacune suivie de sa valeur ; toute autre clé est refusée."""
    if len(reste) % 2:
        raise ValueError(f"option sans valeur : {reste[-1]}")
    opts = dict(zip(reste[::2], reste[1::2]))
    inconnues = set(opts) - {"--zone", "--sortie"}
    if inconnues or len(opts) * 2 != len(reste):
        raise ValueError("option inconnue ou répétée : " + ", ".join(sorted(inconnues) or reste[::2]))
    zone = None
    if "--zone" in opts:
        try:
            zone = tuple(int(v) for v in opts["--zone"].split(","))
        except ValueError:
            zone = ()
        if len(zone) != 4 or zone[0] >= zone[2] or zone[1] >= zone[3]:
            raise ValueError("--zone attend x0,y0,x1,y1 avec x0 < x1 et y0 < y1")
    return zone, opts.get("--sortie")


def _test():
    assert controle_nom("Plixo")[0] == "OK"
    assert controle_nom("Noomi")[0] == "OK"  # lettre doublée = avis seulement
    assert controle_nom("Crête-Up")[0] == "RÉSERVE"
    assert controle_nom("TrailBottleShop")[0] == "ÉCARTÉ"
    # TEST-85 : pièges de sens par langue (avis, pas un refus), conflit rappelé, forme hors France, test non fait
    assert controle_nom("Ordnix")[0] == "OK" and any("« nix »" in r for r in controle_nom("Ordnix")[1])
    assert not any(r.startswith("sens possible") for r in controle_nom("Plixo")[1])
    assert "NON vérifié" in RAPPEL_CONFLIT
    assert controle_descripteur("NOOMI") == []
    assert controle_descripteur("NOOMISHOP.COM") == []
    assert controle_descripteur("YET")
    assert controle_descripteur('NOOMI "SKI"')
    assert controle_descripteur("BOUGIES NOOMI FRANCE")  # 21 > 19
    assert controle_descripteur("12345")
    assert controle_descripteur("NOOMI", suffixe=True) == []
    assert controle_descripteur("NOOMISHOP.COM", suffixe=True)  # 14 > 10
    assert "plixo_profil-rond_800x800.png" in bon_pack("plixo")
    assert contraste("#000000", "#FFFFFF") == 21.0
    assert contraste("#777777", "#FFFFFF") < 4.5
    corps = {0: "Plafond « Budget de test : 150 au total » (DECISIONS.md, 22/11/2026).",
             5: "Test 32 px fait le 2026-11-28.", 8: "Proposé : « NOOMI »."}
    ok = "**Verdict** : nom gardé.\n" + "\n".join(
        f"## {i} Titre\n{corps.get(i, 'contenu')}" for i in range(14)) + "\nPrénom Nom EI"
    assert controle_fichier(ok) == [], controle_fichier(ok)
    assert controle_fichier(ok + "\nNoomi®")
    assert controle_fichier(ok + "\nNOOMI ® sur le colis")
    assert controle_fichier(ok + "\n™ permis ; ® interdit.") == []
    assert controle_fichier(ok + "\nLogo sans ® ; pas de ® sur le colis.") == []
    assert controle_fichier(ok + "\nNoomi® enregistrée le 2027-03-01") == []
    assert controle_fichier("## 0 En tête\nEI")
    assert controle_fichier(ok.replace("Prénom Nom EI", ""))  # EI absent
    assert controle_fichier(ok.replace("Prénom Nom EI", "Lumo Ltd, Companies House 01234567")) == []
    assert controle_fichier(ok.replace("Prénom Nom EI", "Ordo GmbH, HRB 12345")) == []
    assert controle_fichier(ok.replace("Test 32 px fait le 2026-11-28.", "Test 32 px non fait (pas de logo).")) == []
    assert controle_fichier(ok.replace("**Verdict** : nom gardé.\n", ""))  # verdict absent
    assert controle_fichier(ok + "\n<A_REMPLIR : nom>")
    assert controle_fichier(ok + "\n<A_REMPLIR : nom>", exemple=True) == []
    vide = ok.replace("## 3 Titre\ncontenu", "## 3 Titre\n")
    assert any("vides : 3" in e for e in controle_fichier(vide))
    assert controle_fichier(ok.replace("« NOOMI »", "« NOOMI BOUGIES PARFUMEES »"))  # 23 > 19
    assert controle_fichier(ok.replace("« NOOMI »", "NOOMI"))  # sans guillemets
    # §0 plafond et §5 test 32 px
    assert any("plafond" in e for e in controle_fichier(ok.replace("Plafond « Budget de test : 150 au total »", "Plafond lu")))
    assert controle_fichier(ok.replace("Plafond « Budget de test : 150 au total »", "Plafond : INCONNU")) == []
    assert any("§5" in e for e in controle_fichier(ok.replace("Test 32 px fait le 2026-11-28.", "Test 32 px fait.")))
    assert any("§5" in e for e in controle_fichier(ok.replace("Test 32 px fait le 2026-11-28.", "Logo vu le 2026-11-28.")))
    # mode C : sections non touchées en « non traité »
    c = "**Verdict** : non conclu.\n## 0 En tête\nMode C, sections touchées : 3, 4. Plafond « 150 au total ».\n" + "\n".join(
        f"## {i} T\n" + ("rédigé" if i in (3, 4, 13) else "non traité (mode C du 2026-11-28)") for i in range(1, 14))
    assert controle_fichier(c) == [], controle_fichier(c)
    assert any("mode C" in e for e in controle_fichier(
        c.replace("## 7 T\nnon traité (mode C du 2026-11-28)", "## 7 T\ntutoiement")))
    assert any("sections touchées" in e for e in controle_fichier(c.replace("Mode C, sections touchées : 3, 4.", "Mode C.")))
    # options de --logo
    assert options_logo([]) == (None, None)
    assert options_logo(["--zone", "0,0,10,10", "--sortie", "d"]) == ((0, 0, 10, 10), "d")
    for mauvais in (["--zone"], ["--sorti", "d"], ["--zone", "1,2,3"], ["--zone", "5,0,1,9"], ["--zone", "a,b,c,d"]):
        try:
            options_logo(mauvais)
            raise AssertionError(mauvais)
        except ValueError:
            pass
    dec = "- 22/11 | MARCHÉ : US. Panier 27-29. Budget de test : 150 au total (inchangé).\n- 23/11 | budget à voir\n"
    lp = lignes_plafond(dec)
    assert len(lp) == 1 and lp[0][0] == 1 and "150" in lp[0][1] and lp[0][3] == "fait foi", lp
    # cas réel du 28/11 : la ligne « à trancher » (100 €/jour) ne fait pas foi ; la décision datée la plus récente, si
    dec = ("# DECISIONS\n- 2026-11-21 21:40 | À TRANCHER | test 150 € au total contre 100 €/jour x 3 jours\n"
           "- 2026-11-22 00:02 | Le propriétaire | Budget de test : 150 au total (inchangé).\n"
           "  suite sans date : plafond 90 € pour les outils\n2026-11-20 — budget 50 € pour un échantillon\n")
    lp = lignes_plafond(dec)
    assert [r[0] for r in lp] == [4, 3, 2, 5], lp
    assert lp[0][2] == "2026-11-22" and lp[0][3] == "fait foi" and lp[1][3] == "plus ancienne", lp
    assert lp[2][3] == "non tranché" and lp[3][2] == "2026-11-20", lp
    assert date_ligne("le 5/12", "2026") == "2026-12-05" and date_ligne("32/13", "2026") is None
    try:
        import tempfile, os
        from PIL import Image
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "logo.png")
            img = Image.new("RGBA", (200, 50), (0, 0, 0, 0))
            img.paste((21, 36, 59, 255), (0, 0, 150, 50))
            img.paste((79, 168, 232, 255), (150, 0, 200, 50))
            img.save(src)
            dest, dom = test_logo(src, sortie=d)
            assert os.path.exists(dest) and dom[0][0] == "#15243B" and dom[0][1] == 0.75, dom
            dest, dom = test_logo(src, zone=(150, 0, 200, 50), sortie=d)
            assert dom[0][0] == "#4FA8E8", dom
    except ImportError:
        print("Pillow absent : contrôle --logo non testé")
    print("OK")


def main(argv):
    if not argv or argv[0] == "--test":
        _test()
        return 0
    mode, args = argv[0], argv[1:]
    echec = False
    if mode == "--nom":
        for nom in args:
            verdict, raisons = controle_nom(nom)
            echec |= verdict == "ÉCARTÉ"
            print(f"{nom} : {verdict}" + (" ; " + " ; ".join(raisons) if raisons else ""))
        print(RAPPEL_CONFLIT)
    elif mode == "--descripteur" and len(args) in (1, 2) and args[1:] in ([], ["--suffixe"]):
        erreurs = controle_descripteur(args[0], suffixe=len(args) == 2)
        echec = bool(erreurs)
        print(("ÉCHEC : " + " ; ".join(erreurs)) if erreurs else "OK")
    elif mode == "--pack" and len(args) == 1 and re.fullmatch(r"[a-z0-9]{2,20}", args[0]):
        print(bon_pack(args[0]))
    elif mode == "--contraste" and len(args) == 2:
        r = contraste(*args)
        echec = r < 4.5
        print(f"{r}:1 ; texte courant {'OK' if r >= 4.5 else 'REFUSÉ'} ; gros texte {'OK' if r >= 3 else 'REFUSÉ'}")
    elif mode == "--fichier" and len(args) in (1, 2) and args[1:] in ([], ["--exemple"]):
        with open(args[0], encoding="utf-8") as f:
            erreurs = controle_fichier(f.read(), exemple=len(args) == 2)
        echec = bool(erreurs)
        print("\n".join(erreurs) if erreurs else "OK")
    elif mode == "--plafond" and len(args) == 1:
        with open(args[0], encoding="utf-8") as f:
            trouve = lignes_plafond(f.read())
        print("\n".join(f"{d} | {st} | l. {n} : {e}" for n, e, d, st in trouve) if trouve
              else "aucune ligne chiffrée : chercher à la main (« budget », « plafond »), sinon INCONNU")
        if trouve:
            print("Tri par date, la plus récente d'abord ; « fait foi » = la plus récente non « à trancher ». "
                  "Relire la ligne entière, puis la citer mot pour mot avec sa date.")
    elif mode == "--logo" and args:
        try:
            zone, sortie = options_logo(args[1:])
        except ValueError as e:
            print(f"ERREUR : {e}\n{__doc__}")
            return 2
        dest, dom = test_logo(args[0], zone, sortie)
        print(f"planche : {dest} (à ouvrir et regarder : 32 px puis 16 px, fond clair puis foncé, agrandi x4)")
        print("HEX dominants mesurés sur l'export (ESTIMÉ, pas le thème) : "
              + ", ".join(f"{h} {int(p * 100)} %" for h, p in dom))
        h = dom[0][0]
        print(f"couleur principale {h} : {contraste(h, '#FFFFFF')}:1 sur blanc, {contraste(h, '#111111')}:1 sur noir"
              " (sous 3:1 sur un fond = version négative ou noire obligatoire pour ce fond)")
    else:
        print(__doc__)
        return 2
    return 1 if echec else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
