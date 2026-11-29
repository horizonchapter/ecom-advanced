"""Recompte une étude de cible à partir de son tableau codage et du fichier d'avis.
Usage : python compter.py <etude.md> <avis-bruts.md> [--sous-chaine]   (code 1 si un compte écrit diffère du recompte)
        python compter.py --test | --version
--sous-chaine : un libellé-mot compte aussi dans les mots composés (allemand, néerlandais, langues nordiques :
  *Plastik* compte « Plastikgeruch » et « Hartplastik ») ; sans l'option, mot entier seulement (codage.md § 2).
Ce que l'étude doit écrire pour être contrôlée (SKILL.md § 2 et § 5) :
- tableau codage : `| CATÉGORIE | scène | « verbatim » [A017] | conscience | note |`. Dans la note :
  `plainte` = avis à note INCONNUE compté négatif ; `groupe=<nom>` = groupe de plaintes du BLOQUANT.
- compte : `*libellé* n/N`, `*libellé* (n/N, dont k fiables)` ou `*libellé* : n/N` ; en plus, facultatif :
  `, dont r à forte valeur` (avis dont une ligne du codage porte `valeur=réachat` ou `valeur=lot`, codage.md § 2). Libellé = une scène
  du codage (avis distincts de la scène) ; sinon un mot (avis dont le texte contient le mot, pluriel s/x compris).
- liste d'ids : `n/N, dont k fiables (A001, A005)` : n ids listés, k fiables parmi eux.
- négatifs : une ligne avec « Négatifs » puis `fiables : A001, ...` et `douteux : ...` (ou `aucun`).
- ratios : `<groupe> a/b négatifs fiables · c/d tous négatifs · e/N tous avis` (e = avis A codés dans le groupe,
  négatifs ou non ; N = tous les avis A). Verdict du groupe (codage.md § 3 bis) : BLOQUANT si a x 4 > b ou c x 4 > d ;
  sous 10 négatifs « non mesurable » ; sous 30 négatifs, sensibilité fixe (retirer 1 plainte du groupe et ajouter
  1 négatif hors groupe ; non bloquant : ajouter 1 négatif dans le groupe) : verdict qui change = « fragile » ;
  BLOQUANT avec e x 20 <= N = « minoritaire ». Chaque qualificatif rendu doit être écrit dans l'étude.
Négatif = note 1 à 3, ou note INCONNUE avec `plainte` dans le codage. Fiable = fiabilité qui commence par « fiable ».
Confiance d'une scène = sites distincts parmi ses avis fiables : 3+ ÉLEVÉE, 2 MOYENNE, 1 FAIBLE, 0 AUCUNE
(AUCUNE = scène tenue seulement par des douteux ou des lignes C : elle ne mène ni avatar ni angle FROID)
(MOYENNE si ce site unique est le formulaire ou le sondage : réponse à une question).
Mentions de confiance écrites à la main : sur une ligne qui porte `*scène* n/N`, le premier mot ÉLEVÉE, MOYENNE, FAIBLE
ou AUCUNE et le nombre de sites écrit (« 3 sites », « un seul site », « deux sites ») sont comparés au calcul.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verifier_verbatims import ID, VERSION, norm  # même normalisation que le contrôle des verbatims

IDS = rf"{ID}(?:\s*,\s*{ID})*"


def lire_avis(texte):
    """id -> {classe, site, note, fiable, texte} pour les lignes A et C (5 champs)."""
    avis = {}
    for ligne in texte.splitlines():
        m = re.match(rf"\[({ID})\]\s*(.*)", ligne)
        if not m or m.group(1)[0] not in "AC":
            continue
        champs = [c.strip() for c in m.group(2).split("|", 4)]
        if len(champs) != 5:
            continue  # verifier_verbatims.py signale déjà la ligne mal formée
        source, note, _, fiab, txt = champs
        n = re.match(r"(\d)(?:[.,]\d)?\s*/\s*5", note)
        avis[m.group(1)] = {
            "classe": m.group(1)[0], "site": source.split()[0].lower() if source else "?",
            "note": int(n.group(1)) if n else None, "fiable": fiab.lower().startswith("fiable"), "texte": norm(txt),
        }
    return avis


def lire_codage(etude):
    """Lignes du tableau codage : (scène, ids, note)."""
    lignes = []
    for l in etude.splitlines():
        cellules = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cellules) < 5 or not re.search(r"[«\"“‹]", cellules[2]):
            continue
        ids = [i for bloc in re.findall(rf"[\[\(]\s*({IDS})\s*[\]\)]", cellules[2]) for i in re.findall(ID, bloc)]
        if ids:
            lignes.append((norm(cellules[1]), ids, cellules[-1].lower()))
    return lignes


def recompter(etude, avis):
    codage = lire_codage(etude)
    a = {i: v for i, v in avis.items() if v["classe"] == "A"}
    forte = {i for _, ids, note in codage if re.search(r"valeur\s*=\s*(?:réachat|reachat|lot)", note) for i in ids}
    plaintes = {i for _, ids, note in codage if "plainte" in note for i in ids}
    neg = {i for i, v in a.items() if (v["note"] is not None and v["note"] <= 3) or (v["note"] is None and i in plaintes)}
    scenes, groupes = {}, {}
    for scene, ids, note in codage:
        scenes.setdefault(scene, set()).update(ids)
        g = re.search(r"groupe\s*=\s*([^;|,]+)", note)
        if g:
            groupes.setdefault(norm(g.group(1)), set()).update(i for i in ids if i in a)
    return codage, a, neg, scenes, groupes, forte


def confiance(ids, avis):
    sites = {avis[i]["site"] for i in ids if i in avis and avis[i]["fiable"]}
    if len(sites) >= 3:
        return len(sites), "ÉLEVÉE"
    if len(sites) == 2 or (sites and sites <= {"formulaire", "sondage"}):
        return len(sites), "MOYENNE"
    return len(sites), "FAIBLE" if sites else "AUCUNE"


def verdict(gf, tf, ga, ta, n):
    """Verdict d'un groupe : seuil du skill (arbitrage RC3 point 5), sensibilité et taux absolu (codage.md § 3 bis)."""
    passe = lambda g, t: g * 4 > t
    b = passe(gf, tf) or passe(ga, ta)
    if ta < 10:
        return ("BLOQUANT non mesurable" if b else "non mesurable") + f" ({ta} négatifs)"
    q = []
    if ta < 30:
        if b and not (passe(max(gf - 1, 0), tf + 1) or passe(max(ga - 1, 0), ta + 1)):
            q.append("fragile")
        if not b and (passe(gf + 1, tf + 1) or passe(ga + 1, ta + 1)):
            q.append("fragile")
    if b and n and ga * 20 <= n:
        q.append("minoritaire")
    return ("BLOQUANT" if b else "non bloquant") + (" " + ", ".join(q) if q else "")


NOMBRES = {"un": 1, "une": 1, "seul": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5}
CONF = r"(ÉLEVÉE|ELEVEE|MOYENNE|FAIBLE|AUCUNE)"


def controler_confiance(etude, avis, scenes):
    """Compare chaque mention de confiance écrite à côté d'une scène comptée au calcul (sites distincts fiables)."""
    erreurs = []
    a = {i for i, v in avis.items() if v["classe"] == "A"}
    for ligne in etude.splitlines():
        for m in re.finditer(r"(?<![*\w])\*(?![\s*])([^*\n]+?)(?<!\s)\*(?!\*)\s*\(?\s*\d+/\d+", ligne):
            if norm(m.group(1)) not in scenes:
                continue
            reste = ligne[m.end():]
            suite = re.search(r"(?<![*\w])\*(?![\s*])[^*\n]+?\*\s*\(?\s*\d+/\d+", reste)  # s'arrête à la scène suivante
            reste = reste[:suite.start()] if suite else reste
            c = re.search(CONF, reste)
            if not c:
                continue
            nb, attendu = confiance({i for i in scenes[norm(m.group(1))] if i in a}, avis)
            ecrit = c.group(1).replace("ELEVEE", "ÉLEVÉE")
            if ecrit != attendu:
                erreurs.append(f"*{m.group(1)}* : confiance écrite {ecrit} ; calcul {attendu} ({nb} site(s) fiables distincts)")
            s = re.search(r"(?<!\w)(\d+|une?|deux|trois|quatre|cinq)\s+(?:seul\s+)?sites?(?!\w)", norm(reste))
            if s:
                n = int(s.group(1)) if s.group(1).isdigit() else NOMBRES[s.group(1)]
                if n != nb:
                    erreurs.append(f"*{m.group(1)}* : {s.group(0)} écrit ; calcul {nb} site(s) fiables distincts")
    return erreurs


def controler(etude, avis, sous_chaine=False):
    """Rend (erreurs, rapport)."""
    erreurs, rapport = [], []
    codage, a, neg, scenes, groupes, forte = recompter(etude, avis)
    c = {i: v for i, v in avis.items() if v["classe"] == "C"}
    if not codage:
        erreurs.append("tableau codage absent : rien à recompter")
    fiable = lambda ids: sum(1 for i in ids if i in avis and avis[i]["fiable"])

    # comptes écrits *libellé* n/N
    for lib, n, total, k, r in re.findall(r"(?<![*\w])\*(?![\s*])([^*\n]+?)(?<!\s)\*(?!\*)[^\d*\n|]{0,12}?(\d+)/(\d+)(?:\s*,\s*dont\s+(\d+)\s+fiables?)?(?:\s*,\s*dont\s+(\d+)\s+à forte valeur)?", etude):
        n, total = int(n), int(total)
        base = a if total == len(a) else c if total == len(c) else None
        if base is None:
            erreurs.append(f"*{lib}* {n}/{total} : N écrit ne vaut ni les {len(a)} avis A ni les {len(c)} lignes C du fichier")
            continue
        if norm(lib) in scenes:
            ids = {i for i in scenes[norm(lib)] if i in base}
        else:
            motif = re.escape(norm(lib)) if sous_chaine else r"(?<!\w)" + re.escape(norm(lib)) + r"(?:s|x)?(?!\w)"
            ids = {i for i, v in base.items() if re.search(motif, v["texte"])}
        if len(ids) != n or (k and int(k) != fiable(ids)):
            erreurs.append(f"*{lib}* écrit {n}/{total}{', dont ' + k + ' fiables' if k else ''} ; recompte {len(ids)}/{total}, dont {fiable(ids)} fiables ({', '.join(sorted(ids)) or 'aucun'})")
        elif r and int(r) != len(ids & forte):
            erreurs.append(f"*{lib}* écrit dont {r} à forte valeur ; recompte {len(ids & forte)} ({', '.join(sorted(ids & forte)) or 'aucun'})")

    # listes d'ids écrites à côté d'un compte
    for n, total, k, bloc in re.findall(rf"(\d+)/(\d+)\s*,\s*dont\s+(\d+)\s+fiables?\s*\(\s*({IDS})\s*\)", etude):
        ids = re.findall(ID, bloc)
        inconnus = [i for i in ids if i not in avis]
        if inconnus:
            erreurs.append(f"liste {n}/{total} : id inconnu {', '.join(inconnus)}")
        elif len(set(ids)) != int(n) or fiable(set(ids)) != int(k):
            erreurs.append(f"liste {n}/{total}, dont {k} fiables : {len(set(ids))} ids listés, dont {fiable(set(ids))} fiables")

    # liste des négatifs
    nf, nd = sorted(i for i in neg if a[i]["fiable"]), sorted(i for i in neg if not a[i]["fiable"])
    ligne = next((l for l in etude.splitlines() if re.search(r"[Nn]égatifs", l) and re.search(rf"fiables\s*:?\s*(?:{ID}|aucun)", l)), None)
    if ligne is None:
        erreurs.append(f"liste des négatifs absente (attendu : fiables {', '.join(nf) or 'aucun'} ; douteux {', '.join(nd) or 'aucun'})")
    else:
        for nom, attendu in (("fiables", nf), ("douteux", nd)):
            m = re.search(rf"{nom}\s*:?\s*({IDS}|aucun)", ligne)
            ecrit = sorted(set(re.findall(ID, m.group(1)))) if m else None
            if ecrit != attendu:
                erreurs.append(f"négatifs {nom} : écrit {', '.join(ecrit) if ecrit else 'rien'} ; recompte {', '.join(attendu) or 'aucun'}")

    # ratios du BLOQUANT, taux absolu et verdict
    tf, ta, n_avis = len(nf), len(neg), len(a)
    texte = norm(etude)
    for g, ids in sorted(groupes.items()):
        gf, ga, ge = len(ids & set(nf)), len(ids & neg), len(ids)
        v = verdict(gf, tf, ga, ta, n_avis)
        rapport.append(f"groupe {g} : {gf}/{tf} négatifs fiables · {ga}/{ta} tous négatifs · {ge}/{n_avis} tous avis : {v}")
        hors = sorted(ids - neg)
        if hors:
            rapport.append(f"  (codés dans le groupe mais pas négatifs : hors des deux ratios, comptés dans tous avis : {', '.join(hors)})")
        for mot in ("non mesurable", "fragile", "minoritaire"):
            if mot in v and mot not in texte:
                erreurs.append(f"groupe {g} : verdict « {v} », le mot « {mot} » manque dans l'étude")
        m = re.search(re.escape(g) + r"\s*:?\s*(\d+)/(\d+)\s+négatifs fiables\s*[·,;]\s*(\d+)/(\d+)\s+tous négatifs"
                      r"(?:\s*[·,;]\s*(\d+)/(\d+)\s+tous avis)?", texte)
        attendu = f"{gf}/{tf} · {ga}/{ta} · {ge}/{n_avis}"
        if not m:
            erreurs.append(f"ratios du groupe {g} absents de l'étude (attendu {attendu})")
        elif m.group(5) is None:
            erreurs.append(f"ratios {g} : troisième chiffre absent (attendu · {ge}/{n_avis} tous avis)")
        elif tuple(map(int, m.groups())) != (gf, tf, ga, ta, ge, n_avis):
            erreurs.append(f"ratios {g} : écrit {m.group(1)}/{m.group(2)} · {m.group(3)}/{m.group(4)} · {m.group(5)}/{m.group(6)} ; recompte {attendu}")

    erreurs += controler_confiance(etude, avis, scenes)
    for s, ids in sorted(scenes.items()):
        ia = {i for i in ids if i in a}
        nb, conf = confiance(ia, avis)
        rapport.append(f"scène {s} : {len(ia)}/{len(a)}, dont {fiable(ia)} fiable(s), {nb} site(s), confiance {conf}"
                       + (f" ; + {len(ids - ia)} ligne(s) C" if ids - ia else ""))
    return erreurs, rapport


def tester():
    brut = (
        "[A1] amazon.fr #1 | 2/5 | d | fiable | trop petit pour ma tête\n"
        "[A2] amazon.fr #2 | 5/5 | d | fiable | une gourde qui rit\n"
        "[A3] forum.fr fil 1 | INCONNUE | d | fiable | elle serre, déçu\n"
        "[A4] trustpilot.com #1 | 3/5 | d | douteux (offert) | taille trop petite\n"
        "[C1] TikTok id 1 | INCONNUE | d | fiable | ça taille petit ?\n"
    )
    codage = (
        "| OBJECTION PRODUIT | trop petit | « trop petit » [A1] | N/A | groupe=taille |\n"
        "| OBJECTION PRODUIT | trop petit | « elle serre » [A3] | N/A | plainte ; groupe=taille |\n"
        "| OBJECTION PRODUIT | trop petit | « taille trop petite » [A4] | N/A | groupe=taille |\n"
        "| OBJECTION PRODUIT | trop petit | « ça taille petit » [C1] | N4 | |\n"
    )
    bon = codage + ("Négatifs : fiables A1, A3 ; douteux : A4\n"
                    "taille 2/2 négatifs fiables · 3/3 tous négatifs · 3/4 tous avis : BLOQUANT non mesurable (3 négatifs)\n")
    av = lire_avis(brut)
    ok = lambda e: controler(e, av)[0] == []
    assert ok(bon)
    assert ok(bon + "*trop petit* 3/4, dont 2 fiables\n*gourde* (1/4)\n*taille* : 1/1\n")  # scène, mot, ligne C
    assert ok(bon + "3/4, dont 2 fiables (A1, A3, A4)\n")
    assert not ok(bon + "*trop petit* 2/4\n")  # mauvais n
    assert not ok(bon + "*trop petit* 3/4, dont 3 fiables\n")  # mauvais compte de fiables
    assert not ok(bon + "*gourde* 1/9\n")  # N faux
    fort = bon.replace("| N/A | groupe=taille |\n", "| N/A | groupe=taille ; valeur=lot |\n", 1)
    assert ok(fort + "*trop petit* 3/4, dont 2 fiables, dont 1 à forte valeur\n")  # A1 a pris le lot
    assert not ok(fort + "*trop petit* 3/4, dont 2 fiables, dont 2 à forte valeur\n")  # sous-compte faux
    assert not ok(bon + "3/4, dont 3 fiables (A1, A3, A4)\n")  # A4 est douteux
    assert not ok(bon.replace("fiables A1, A3", "fiables A1"))  # A3 (INCONNUE + plainte) oublié
    assert not ok(bon.replace("2/2 négatifs", "1/2 négatifs"))  # ratio faux
    assert not ok(bon.replace(" · 3/4 tous avis", ""))  # troisième chiffre absent
    assert not ok(bon.replace("3/4 tous avis", "2/4 tous avis"))  # troisième chiffre faux
    assert not ok(bon.replace("non mesurable", "solide"))  # qualificatif rendu mais pas écrit
    assert not ok(codage)  # liste des négatifs et ratios absents
    assert not ok("rien")  # pas de codage
    assert controler(bon, av)[1][0] == "groupe taille : 2/2 négatifs fiables · 3/3 tous négatifs · 3/4 tous avis : BLOQUANT non mesurable (3 négatifs)"
    # verdicts : seuil, moins de 10 négatifs, sensibilité fixe, taux absolu (4 plaintes sur 300 avis)
    assert verdict(10, 30, 10, 30, 100) == "BLOQUANT"
    assert verdict(3, 10, 3, 10, 40) == "BLOQUANT fragile"
    assert verdict(4, 12, 4, 12, 300) == "BLOQUANT fragile, minoritaire"
    assert verdict(12, 40, 12, 40, 300) == "BLOQUANT minoritaire"
    assert verdict(2, 12, 2, 12, 50) == "non bloquant"
    assert verdict(3, 13, 3, 13, 50) == "non bloquant fragile"
    assert verdict(1, 4, 1, 4, 10) == "non mesurable (4 négatifs)"
    # TEST-85 : confiance écrite à la main contrôlée ; mots composés allemands avec --sous-chaine
    multi = brut + ("[A5] ebay.fr #1 | 1/5 | d | fiable | trop petit, rendu\n"
                    "[A6] forum.de fil 2 | 2/5 | d | fiable | trop petit\n")
    av3 = lire_avis(multi)
    trois = codage + ("| OBJECTION PRODUIT | trop petit | « trop petit, rendu » [A5] | N/A | |\n"
                      "| OBJECTION PRODUIT | trop petit | « trop petit » [A6] | N/A | |\n")
    sc3 = recompter(trois, av3)[3]
    assert confiance({"A1", "A3", "A4", "A5", "A6"}, av3) == (4, "ÉLEVÉE")
    assert not controler_confiance("| *trop petit* 5/6, dont 4 fiables | ÉLEVÉE (4 sites) |", av3, sc3)
    assert controler_confiance("| *trop petit* 5/6 | MOYENNE (deux sites) |", av3, sc3)
    assert controler_confiance("| *trop petit* 5/6 | ÉLEVÉE, un seul site dominant |", av3, sc3)
    de = lire_avis("[A1] amazon.de #1 | 2/5 | d | fiable | starker Plastikgeruch\n"
                   "[A2] amazon.de #2 | 3/5 | d | fiable | Hartplastik, billig\n")
    assert any("plastik" in e for e in controler("*plastik* 2/2\n", de)[0])
    assert not any("plastik" in e for e in controler("*plastik* 2/2\n", de, sous_chaine=True)[0])
    # le cas fictif du skill : corrigé il passe, avec l'ancien « 4/10 » il échoue
    ici = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "exemples")
    lire = lambda f: open(os.path.join(ici, f), encoding="utf-8").read()
    etude, av2 = lire("ETUDE-CIBLE-2026-11-28-fictif.md"), lire_avis(lire("avis-bruts-2026-11-28-fictif.md"))
    assert controler(etude, av2)[0] == [], controler(etude, av2)[0]
    faux = etude.replace("*gourde* (3/10, dont 3 fiables)", "*gourde* (4/10)", 1)
    assert faux != etude and any("*gourde* écrit 4/10" in e for e in controler(faux, av2)[0])
    print("OK")


if __name__ == "__main__":
    if sys.argv[1:] == ["--version"]:
        print(VERSION)
        sys.exit(0)
    if sys.argv[1:] == ["--test"]:
        tester()
        sys.exit(0)
    sc = "--sous-chaine" in sys.argv
    args = [x for x in sys.argv[1:] if x != "--sous-chaine"]
    if len(args) != 2:
        sys.exit(__doc__)
    etude, brut = (open(p, encoding="utf-8").read() for p in args)
    erreurs, rapport = controler(etude, lire_avis(brut), sc)
    if sc:
        print("comptage par mot : sous-chaîne (mots composés comptés)")
    print("\n".join(rapport))
    for e in erreurs:
        print("ÉCART :", e)
    print(f"{len(erreurs)} écart(s)")
    sys.exit(1 if erreurs else 0)
