"""Vérifie que chaque verbatim « ... » [A017] d'une étude existe mot pour mot dans la ligne A017 du fichier d'avis.
Usage : python verifier_verbatims.py <etude.md> <avis-bruts.md>   (code 1 au moindre défaut)
       python verifier_verbatims.py --test | --version
Fichier d'avis : une ligne par avis, `[A017] champ | champ | ... | texte`. Le texte est le DERNIER champ.
L'id est une ou plusieurs majuscules puis des chiffres (A017, C07, V01). Tout le reste du fichier est ignoré.
Phrases sans id ÉCRITES EXPRÈS (hooks, questions prêtes, texte à l'écran, phrase dite) : sous un titre qui contient
« hook », « accroche », « question », « angle » ou « script », ou sur une ligne qui dit « hook », « texte à l'écran »,
« phrase dite » : comptées à part, pas listées (un vrai verbatim sans id y reste FAUX s'il est trouvé dans les avis).
"""
import re
import sys

VERSION = "0.21.2"  # = version du skill (SKILL.md, titre) ; un seul numéro à écrire en tête de l'étude
ZONE_TITRE = ("hook", "accroche", "question", "angle", "script")
ZONE_LIGNE = ("hook", "texte à l'écran", "texte a l'ecran", "phrase dite", "questions prêtes", "question prête")
ID = r"[A-Z]+\d+"


def norm(s):
    # shortcut: on ignore casse, espaces multiples et apostrophes typographiques, rien d'autre
    return re.sub(r"\s+", " ", s.replace("’", "'").replace(" ", " ")).strip().lower()


def lire_avis(texte):
    """Rend (id -> texte seul de la ligne, défauts du fichier)."""
    avis, defauts = {}, []
    for n, ligne in enumerate(texte.splitlines(), 1):
        if not ligne.startswith("["):
            continue
        m = re.match(rf"\[({ID})\]\s*(.*)", ligne)
        if not m:
            defauts.append(f"ligne {n} : id mal formé : {ligne[:60]}")
            continue
        ident, reste = m.groups()
        if ident in avis:
            defauts.append(f"ligne {n} : id en double {ident}")
        avis[ident] = norm(reste.rsplit("|", 1)[-1])
        # A et C = paroles de clients : les 5 champs sont exigés, sinon la fiabilité passerait pour le texte
        if ident[0] in "AC" and reste.count("|") != 4:
            defauts.append(f"ligne {n} : {ident} doit avoir 5 champs (source | note | date | fiabilité | texte), INCONNUE si absent")
        if not avis[ident]:
            defauts.append(f"ligne {n} : {ident} sans texte")
    return avis, defauts


def present(cite, texte):
    return re.search(r"(?<!\w)" + re.escape(norm(cite)) + r"(?!\w)", texte) is not None


def controler(etude, avis):
    """Rend (erreurs, citations sans id)."""
    erreurs, sans_id = [], []
    # guillemet fermant, quelques signes au plus, puis [A1] ou (A1) ou [A1, A2]
    ouvre, ferme = "«\"“‹", "»\"”›"
    motif = rf"[{ouvre}]\s*([^{ouvre}{ferme}\n]+?)\s*[{ferme}](?:[^\w{ouvre}\[\(\n]{{0,6}}[\[\(]\s*({ID}(?:\s*,\s*{ID})*)\s*[\]\)])?"
    for cite, ids in re.findall(motif, etude):
        if not ids:
            ou = [i for i, t in avis.items() if len(cite.split()) >= 3 and present(cite, t)]
            if ou:
                erreurs.append(f"verbatim sans id (trouvé dans {ou[0]}) : {cite[:80]}")
            else:
                sans_id.append(cite)
            continue
        liste = re.findall(ID, ids)
        inconnus = [i for i in liste if i not in avis]
        if inconnus:
            erreurs.append(f"id inconnu {', '.join(inconnus)} : {cite[:80]}")
        elif not any(present(cite, avis[i]) for i in liste):
            erreurs.append(f"absent de {', '.join(liste)} : {cite[:80]}")
    return erreurs, sans_id


def prevus(etude):
    """Phrases entre guillemets écrites exprès sans id : sous un titre de hooks, questions, angles ou script."""
    zone, out = False, set()
    for ligne in etude.splitlines():
        bas = norm(ligne)
        if ligne.lstrip().startswith("#") or (ligne.startswith("**") and ligne.rstrip().endswith("**")):
            zone = any(z in bas for z in ZONE_TITRE)
        if zone or any(z in bas for z in ZONE_LIGNE):
            out.update(re.findall(r"[«\"“‹]\s*([^«»\"“”‹›\n]+?)\s*[»\"”›]", ligne))
    return out


def trier(sans_id):
    """Sépare les phrases sans id : (à vérifier à la main = hooks et questions, mots courts = italique oublié)."""
    longues = [c for c in sans_id if c.rstrip().endswith("?") or len(c.split()) >= 3]
    return longues, [c for c in sans_id if c not in longues]


if __name__ == "__main__":
    if sys.argv[1:] == ["--version"]:
        print(VERSION)
        sys.exit(0)
    if sys.argv[1:] == ["--test"]:
        brut = (
            "# Avis bruts\n\n## A. Avis\n"
            "[A1] amazon | 2/5 | 2026-01 | fiable | trop petit pour ma tête, je l'ai renvoyé direct\n"
            "[A2] trustpilot | 4/5 | 2026-02 | douteux (offert) | je le porte tous les jours\n"
            "## C. Commentaires\n"
            "[C07] boutique | INCONNUE | INCONNUE | douteux (arrangé) | Mon pote a explosé de rire en ouvrant le paquet\n"
            "[V01] marque | un visage que personne n'oubliera\n"
            "[M01] C'est toi le main event de la journée\n"
            "## Fin de fichier, pas un avis\n"
        )
        a, d = lire_avis(brut)
        assert d == [] and set(a) == {"A1", "A2", "C07", "V01", "M01"}
        ok = lambda e: controler(e, a)[0] == []
        assert ok("« trop petit pour ma tête » [A1]")
        assert ok('"je le porte tous les jours" [A2]')
        assert ok("« Mon pote a explosé de rire » [C07]")  # id autre que A, sur sa propre ligne
        assert ok("« C'est toi le main event » [M01]")  # ligne sans champ
        assert ok("« je le porte tous les jours » — [A1, A2]")  # liste d'ids, tiret avant
        assert not ok("« explosé de rire en ouvrant » [A2]")  # C07 n'est plus fondu dans A2
        assert not ok("« trop petit pour ma tê » [A1]")  # mot coupé
        assert not ok("« trop petit pour ma tête » [A2]")  # mauvais avis
        assert not ok("« renvoyé direct je le porte » [A1]")  # à cheval sur deux avis
        assert not ok("« fiable | trop petit » [A1]")  # métadonnées exclues
        assert not ok("« journée Fin de fichier » [M01]")  # le titre suivant n'est pas l'avis
        assert not ok("« trop petit » [A9]")  # id inconnu
        assert not ok("« inventé de toutes pièces ici » (A1)")  # id entre parenthèses, contrôlé aussi
        assert not ok("« inventé de toutes pièces » — [A1]")  # court, avec tiret
        assert not ok("« je le porte tous les jours »")  # vrai verbatim cité sans id
        assert controler("« Ta bande, quatre têtes »", a) == ([], ["Ta bande, quatre têtes"])  # hook : listé, pas bloquant
        assert prevus("## 12. Angles\n« Ta bande, quatre têtes »\n## 13. Fin\n« autre »") == {"Ta bande, quatre têtes"}
        assert prevus("Texte à l'écran : « Zéro glisse »") == {"Zéro glisse"}
        assert trier(["Ta bande, quatre têtes", "environ", "pourquoi ?", "12 têtes"]) == (["Ta bande, quatre têtes", "pourquoi ?"], ["environ", "12 têtes"])
        assert not ok("“inventé de toutes pièces” [A1]")  # guillemets anglais contrôlés aussi
        assert ok("‹ je le porte tous les jours › [A2]")
        nb = lambda t: len(lire_avis(t)[1])
        assert nb("[A1] s | 5/5 | d | fiable | a\n[A1] s | 5/5 | d | fiable | b\n") == 1  # doublon
        assert nb("[a2] x\n") == 1  # id mal formé
        assert nb("[A3] amazon | 4/5 | nov | H\n") == 1  # texte manquant : la fiabilité n'est pas le texte
        assert nb("[A4] s | 5/5 | d | fiable | \n") == 1  # texte vide
        assert nb("[V2] marque | slogan\n[M2] mot du propriétaire\n") == 0  # V et M restent libres
        print("OK")
        sys.exit(0)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    etude, brut = (open(p, encoding="utf-8").read() for p in sys.argv[1:3])
    avis, defauts = lire_avis(brut)
    erreurs, sans_id = controler(etude, avis)
    for e in defauts:
        print("FICHIER D'AVIS :", e)
    for e in erreurs:
        print("FAUX :", e)
    p = prevus(etude)
    nb_prevus = len([c for c in sans_id if c in p])
    longues, courts = trier([c for c in sans_id if c not in p])
    for c in longues:
        print("sans id, absent des avis (hook ou question ? à vérifier à la main) :", c[:80])
    if courts:
        print(f"{len(courts)} mot(s) court(s) entre guillemets sans id, à passer en *italique* (codage.md § 6) :", " ; ".join(c[:30] for c in courts))
    print(f"{len(avis)} avis lus, {len(defauts)} défaut(s) de fichier, {len(erreurs)} verbatim(s) faux, {len(longues)} phrase(s) sans id à vérifier, {len(courts)} mot(s) court(s) à mettre en italique, {nb_prevus} hook(s) ou question(s) écrits exprès")
    sys.exit(1 if erreurs or defauts else 0)
