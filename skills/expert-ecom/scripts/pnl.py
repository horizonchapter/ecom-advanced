"""P&L du mois, économie par palier et plafonds d'une boutique, tout pays, tout statut (expert-ecom).

Usage :
  python pnl.py entree.json [--commandes=N] [--pub-cpa-max] [--pire-cas-tva] [--json]
  python pnl.py --unite unite.json [--json]
  python pnl.py --ecart VISITEURS_PAR_VERSION TAUX_PCT   (écart détectable d'un test A/B)
  python pnl.py --test
Entrée du mois : references/pnl-tableau-de-bord.md §3. Entrée par palier : references/economie-unitaire.md §6.
Une ligne = {"valeur": x, "etiquette": "VÉRIFIÉ|ESTIMÉ|HYPOTHÈSE|INCONNU", "source": "...", "par_commande": true}
ou 0. Un nombre nu non nul est accepté mais classé « non étiqueté » (verdict FRAGILE).
Clé inconnue ou cotisations absentes : refus. Poste attendu absent : compté 0, signalé, FRAGILE.
Paramètres du projet (references/parametres-projet.md), à la racine de l'entrée du mois ou de l'unité, TOUS lus
dans les fichiers de la boutique (aucun pays, statut ni devise par défaut) :
  "pays": code ISO du marché de vente (FR, DE, GB, US...) ; sert au taux de TVA connu et aux fériés
  "devise": code de la devise des montants (EUR, USD, GBP...) ; absente : montants sans unité, signalée
  "statut_tva": "franchise" (non assujetti : pas de TVA facturée) | "assujetti" (TVA incluse dans le prix, retirée)
                | "taxe_en_sus" (sales tax américaine ou canadienne : ajoutée au prix, collectée pour l'État)
                absent : "franchise" (pire cas prudent, signalé)
  "taux_tva_vente_pct": taux de TVA du pays de vente ; absent : repère TVA_STANDARD du pays (ESTIMÉ), sinon refus si utile
  "tva_pub_pct": TVA sur les achats de pub et d'outils ; absent : 0 pour assujetti ou taxe_en_sus, sinon taux du pays
  "origine": "importe" (défaut, pire cas : droits, TVA du flux) | "local" (même zone douanière, ni droits ni TVA du flux)
             anciens noms acceptés : "hors_UE" = importe, "UE" = local
  "feries": liste de dates ISO non ouvrées (hors week-end) pour la date limite ; FR : fériés français calculés
  "roas_plafond" (unité) : absent = défaut du pack ROAS_PLAFOND_DEFAUT (HYPOTHÈSE), signalé.
  "lignes.cotisations_pct" : prélèvement en % du CA (micro française : URSSAF) ; société, LLC, Ltd : 0 étiqueté, et
  "lignes.impot_profit_pct" : impôt sur le BÉNÉFICE (IS, impôt fédéral et d'État d'une LLC, corporation tax), appliqué au
  bénéfice positif seulement ; il ne change pas le CPA maximal (calculé à bénéfice nul).
  "frais_pays_pct" (unité) : frais de pays de la régie (Meta : frais de localisation ; Google : surcharge) facturés en plus de
  la dépense, en % ; ils montent le ROAS d'équilibre. Tables datées : FRAIS_PAYS_META et SURCHARGE_GOOGLE ci-dessous.
  "droits_pct_valeur" (unité) : droits de douane ad valorem en % de la valeur d'achat ; "taux_change_achat" (unité) : valeur
  d'une unité de la devise du fournisseur dans la devise de vente (multiplie achat_unite).
Aucun appel réseau, aucune dépendance.
"""
import datetime as dt
import json
import sys

ETIQUETTES = {"VÉRIFIÉ", "ESTIMÉ", "HYPOTHÈSE", "INCONNU"}
# Recettes au sens du rapport Ventes de Shopify. Les montants sont positifs ; le script retire ce qu'il faut.
RECETTES = ["ventes_brutes", "remises", "port_facture", "remboursements"]
COUTS_VARIABLES = ["cout_produit", "tva_fournisseur", "transport", "droits_import", "frais_paiement",
                   "frais_devise", "emballage", "provision_retours", "litiges"]
COUTS_MARKETING = ["pub", "contenu"]
COUTS_FIXES = ["abonnements", "autres_impots"]
TAUX = ["cotisations_pct", "cotisations_acre_pct", "impot_profit_pct"]
VALIDES = RECETTES + COUTS_VARIABLES + COUTS_MARKETING + COUTS_FIXES + TAUX
# Postes qu'on oublie et qui faussent la marge : absents = 0 compté, mais signalé.
ATTENDUS = RECETTES[1:] + COUTS_VARIABLES + ["pub"]
# Taux normaux de TVA ou de GST, REPÈRES (ESTIMÉ, registre regles-datees.md, relire avant usage). Absents exprès :
# US et CA (sales tax par État ou province, ajoutée au prix : statut "taxe_en_sus"), BR (taxes en cascade).
TVA_STANDARD = {"FR": 20, "DE": 19, "AT": 20, "BE": 21, "NL": 21, "LU": 17, "ES": 21, "IT": 22, "PT": 23, "IE": 23,
                "PL": 23, "SE": 25, "DK": 25, "FI": 25.5, "GB": 20, "CH": 8.1, "AU": 10, "NZ": 15, "AE": 5, "SA": 15,
                "MX": 16, "CL": 19}
ORIGINES = {"importe": "importe", "hors_UE": "importe", "hors_zone": "importe",
            "local": "local", "UE": "local", "meme_zone": "local"}
STATUTS = ("franchise", "assujetti", "taxe_en_sus")
_DEV = [""]  # devise d'affichage de la sortie en cours (posée depuis l'entrée, jamais par défaut)
COEF_PIC = 1.3  # CPM de novembre et décembre, HYPOTHÈSE (economie-unitaire.md §5)
SESSION_DEFAUT = ([60, 85], 75)  # part des clics qui deviennent une session (vue de la page), HYPOTHÈSE (§5)
ROAS_PLAFOND_DEFAUT = 2.5  # plafond de ROAS quand le propriétaire n'en a écrit aucun, HYPOTHÈSE (parametres-projet.md)
# Frais de pays facturés EN PLUS de la dépense de pub (la TVA s'y ajoute). Meta, frais de localisation depuis le 01/07/2026 :
# VÉRIFIÉ source secondaire (presse spécialisée concordante de mars 2026, lue le 28/11/2026), MÊME table que
# ecom-ads/scripts/plan_test.py (contrôlé par porte2.py --test). Pays à 0 = 0 connu sur la liste Meta du 10/03/2026 ;
# pays absent = INCONNU (alerte), à confirmer sur la première facture.
FRAIS_PAYS_META = {"AT": 5.0, "FR": 3.0, "IT": 3.0, "ES": 3.0, "TR": 5.0, "GB": 2.0, "BE": 0.0, "LU": 0.0, "CH": 0.0,
                   "DE": 0.0, "NL": 0.0, "PT": 0.0, "CA": 0.0, "US": 0.0, "AU": 0.0, "NZ": 0.0, "IE": 0.0, "SE": 0.0,
                   "DK": 0.0, "FI": 0.0, "NO": 0.0, "PL": 0.0, "CZ": 0.0, "JP": 0.0, "MX": 0.0, "BR": 0.0, "AE": 0.0,
                   "SA": 0.0, "QA": 0.0, "KW": 0.0, "CL": 0.0, "CO": 0.0, "SG": 0.0, "HK": 0.0, "IL": 0.0, "ZA": 0.0}
# Google Ads, surcharges par pays : VÉRIFIÉ (support.google.com/google-ads/answer/9750227, ouverte le 28/11/2026) ;
# (taux, taux au 01/01/2027) ; Canada et Inde supprimées. Revérifier chaque 1er janvier (regles-datees.md).
SURCHARGE_GOOGLE = {"FR": (2.0, 3.0), "IT": (2.5, 3.0), "ES": (3.0, 3.0), "AT": (5.0, 5.0), "GB": (2.0, 2.0),
                    "TR": (4.5, 2.25)}


def frais_pays(pays, canal="meta", jour=None):
    """Frais de pays en % pour un pays (code ISO) et une régie ; None si la table ne le connaît pas."""
    pays = str(pays).upper()
    if canal == "google":
        if pays not in SURCHARGE_GOOGLE:
            return 0.0  # pays absent de la liste Google lue le 28/11/2026 = pas de surcharge
        avant, apres = SURCHARGE_GOOGLE[pays]
        return apres if (jour or dt.date.today()) >= dt.date(2027, 1, 1) else avant
    return FRAIS_PAYS_META.get(pays)


EQUILIBRE_PCT = 2  # bénéfice net dans +/- 2 % du CA net = À L'ÉQUILIBRE (règle du pack)
FERIES_FR = {(1, 1), (5, 1), (5, 8), (7, 14), (8, 15), (11, 1), (11, 11), (12, 25)}  # fériés fixes, France métropolitaine


def paques(an):
    """Dimanche de Pâques (calendrier grégorien, algorithme dit de Meeus-Jones-Butcher)."""
    a, b, c = an % 19, an // 100, an % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mois = (h + l - 7 * m + 114) // 31
    return dt.date(an, mois, (h + l - 7 * m + 114) % 31 + 1)


def ferie(d, pays="", extra=()):
    """Jour férié : dates ISO de `extra` (tout pays) ; pour FR, fériés fixes et mobiles calculés."""
    if d.isoformat() in extra:
        return True
    if pays != "FR":
        return False
    p = paques(d.year)
    mobiles = {p + dt.timedelta(days=j) for j in (1, 39, 50)}  # lundi de Pâques, Ascension, lundi de Pentecôte
    return (d.month, d.day) in FERIES_FR or d in mobiles


def params(e, fr, al=None):
    """Lit pays, devise, statut, origine, taux de TVA ; `fr` = entrées fragiles, `al` = alertes d'information."""
    al = fr if al is None else al
    pays = str(e.get("pays", "")).upper()
    _DEV[0] = str(e.get("devise", ""))
    if not _DEV[0]:
        al.append("devise non écrite : montants sans unité")
    statut = e.get("statut_tva")
    if statut is None:
        statut = "franchise"
        fr.append("statut_tva non écrit : franchise prise (pire cas prudent, parametres-projet.md)")
    origine = ORIGINES.get(e.get("origine", "importe"))
    if origine is None or statut not in STATUTS:
        raise ValueError("origine = importe | local ; statut_tva = franchise | assujetti | taxe_en_sus")
    taux = e.get("taux_tva_vente_pct")
    if taux is None and pays in TVA_STANDARD and statut != "taxe_en_sus":
        taux = TVA_STANDARD[pays]
        al.append(f"taux de TVA {pays} = {taux:g} % tiré du repère du pack (ESTIMÉ, à relire sur la source officielle)")
    if statut == "assujetti" and taux is None:
        raise ValueError("assujetti : taux_tva_vente_pct ou pays à taux connu requis (marches-monde.md)")
    taux = float(taux) if taux is not None else None
    if "tva_pub_pct" in e:
        v = e["tva_pub_pct"]
        tva_pub = float(v["valeur"] if isinstance(v, dict) else v)
    elif statut != "franchise":
        tva_pub = 0.0
    elif taux is not None:
        tva_pub = taux
        al.append("tva_pub_pct non écrit : taux du pays pris (non récupérable en franchise, ESTIMÉ)")
    else:
        tva_pub = 0.0
        fr.append("tva_pub_pct non écrit et pays inconnu : 0 compté")
    return {"pays": pays, "statut": statut, "origine": origine, "taux": taux, "tva_pub": tva_pub}


def lire(lignes, cle, n, fragiles):
    if cle not in lignes:
        return 0.0
    v = lignes[cle]
    if isinstance(v, dict):
        e = v.get("etiquette")
        if e not in ETIQUETTES:
            raise ValueError(f"{cle} : étiquette absente ou inconnue ({e!r})")
        if e in ("HYPOTHÈSE", "INCONNU"):
            fragiles.append(f"{cle} ({e})")
        x = float(v["valeur"])
        return x * n if v.get("par_commande") else x
    x = float(v)
    if x != 0:
        fragiles.append(f"{cle} (nombre sans étiquette)")
    return x


def plage_cpa(p, coef=1.0):
    """CPA = CPM x coef saison / (1000 x CTR lien x part clic vers session x CVR), en %.
    La conversion se mesure sur les sessions Shopify, pas sur les clics : une part des clics n'arrive jamais
    sur la page. Sans `clic_session_pct`, défaut SESSION_DEFAUT (HYPOTHÈSE). Renvoie (meilleur, central, pire)."""
    f = lambda cpm, ctr, s, cvr: cpm * coef * 10 / (ctr * s / 100 * cvr)
    c = p["central"]
    s = p.get("clic_session_pct", SESSION_DEFAUT[0])
    sc = c.get("clic_session_pct", SESSION_DEFAUT[1])
    return (f(p["cpm"][0], p["ctr_lien_pct"][1], s[1], p["cvr_pct"][1]),
            f(c["cpm"], c["ctr_lien_pct"], sc, c["cvr_pct"]),
            f(p["cpm"][1], p["ctr_lien_pct"][0], s[0], p["cvr_pct"][0]))


def resultat(benef, ca_net):
    """Deuxième axe du verdict : ce que le mois rapporte, quel que soit l'état des données."""
    seuil = abs(ca_net) * EQUILIBRE_PCT / 100
    if benef > seuil:
        return "GAGNE", f"gagne {eur(benef)}"
    if benef < -seuil:
        return "PERD", f"perd {eur(-benef)}"
    return "À L'ÉQUILIBRE", f"à l'équilibre ({eur(benef)})"


def ouvres_avant(jour, nb, pays="", extra=()):
    d = jour
    while nb > 0:
        d -= dt.timedelta(days=1)
        if d.weekday() < 5 and not ferie(d, pays, extra):
            nb -= 1
    return d


def date_limite(b, pays=""):
    """Dernier jour de commande : jour J moins (traitement + transport + marge), en jours ouvrés (lun.-ven.).
    Fériés : ceux de FR si pays = FR ; sinon la liste ISO `feries` de `b` (week-ends seuls si rien d'écrit)."""
    nb = b["traitement_max_ouvres"] + b["transport_max_ouvres"] + b.get("marge_ouvres", 2)
    return ouvres_avant(dt.date.fromisoformat(b["jour_j"]), nb, b.get("pays", pays).upper(), tuple(b.get("feries", ()))), nb


def colonne(v, n, tva_pub, cotis_pct, pub_ht=None, tva_vente=None, impot_pct=0.0):
    """tva_vente = taux (%) de TVA incluse dans le CA, ou None si le CA est déjà hors taxe."""
    ca = v["ventes_brutes"] - v["remises"] + v["port_facture"]
    ca_net = ca - v["remboursements"]
    tva = ca_net * tva_vente / (100 + tva_vente) if tva_vente else 0.0
    base = ca_net - tva  # base des cotisations = CA net (même base que decision-business/chiffrer.py)
    cotis = base * cotis_pct / 100
    var = sum(v[k] for k in COUTS_VARIABLES)
    marge = base - var - cotis
    if pub_ht is None:
        pub_ht = v["pub"]
    elif pub_ht == "cpa_max":
        pub_ht = max(0.0, (marge - v["contenu"]) / (1 + tva_pub / 100))
    pub_ttc = pub_ht * (1 + tva_pub / 100)
    mkt = pub_ttc + v["contenu"]
    fixes = sum(v[k] for k in COUTS_FIXES)
    benef = marge - mkt - fixes
    impot = max(0.0, benef) * impot_pct / 100
    return {"impot_benefice": impot, "benefice_apres_impot": benef - impot,"ca_encaisse": ca, "ca_net": ca_net, "tva_vente": tva, "cotisations": cotis, "couts_variables": var,
            "marge_avant_marketing": marge, "pub_ht": pub_ht, "pub_ttc": pub_ttc, "marketing": mkt,
            "fixes": fixes, "benefice_net": marge - mkt - fixes,
            "mer": ca_net / mkt if mkt else None,
            "mer_equilibre": ca_net / marge if marge > 0 else None}


def calculer(e, commandes=None, cpa_max=False, pire_tva=False):
    lignes = e.get("lignes", {})
    inconnues = sorted(set(lignes) - set(VALIDES))
    if inconnues:
        raise ValueError(f"clé inconnue {inconnues} ; clés valides : {', '.join(VALIDES)}")
    if "ventes_brutes" not in lignes:
        raise ValueError("ventes_brutes absent (rapport Ventes de Shopify, ou prix x commandes en prévisionnel)")
    if "cotisations_pct" not in lignes:
        raise ValueError("cotisations_pct absent : prélèvement en % du CA requis (micro française : taux URSSAF ; société, "
                         "LLC ou Ltd : 0 étiqueté, plus impot_profit_pct), source datée (statut-fiscal-fr.md §1 et §10)")
    n = int(commandes if commandes is not None else e.get("commandes", 0))
    fr = []
    v = {k: lire(lignes, k, n, fr) for k in VALIDES}
    info = []
    q = params(e, fr, info)
    origine, statut, taux, tva_pub = q["origine"], q["statut"], q["taux"], q["tva_pub"]
    assujetti = statut == "assujetti"
    tv = taux if assujetti else None  # TVA retirée du CA seulement pour un assujetti
    absents = [k for k in ATTENDUS if k not in lignes]
    fr += [f"{k} (absent, compté 0)" for k in absents]
    ip = v["impot_profit_pct"]
    cols = {"plan": colonne(v, n, tva_pub, v["cotisations_pct"], tva_vente=tv, impot_pct=ip)}
    if cpa_max:
        cols["au_cpa_maximal"] = colonne(v, n, tva_pub, v["cotisations_pct"], pub_ht="cpa_max", tva_vente=tv, impot_pct=ip)
    pire_utile = pire_tva and statut == "franchise" and origine == "importe" and taux is not None
    if pire_utile:
        cols["pire_cas_tva_vente"] = colonne(v, n, tva_pub, v["cotisations_pct"], tva_vente=taux, impot_pct=ip)
    if "cotisations_acre_pct" in lignes:
        cols["si_acre_accordee"] = colonne(v, n, tva_pub, v["cotisations_acre_pct"], tva_vente=tv, impot_pct=ip)
    p = cols["plan"]
    r = {"commandes": n, "tva_pub_pct": tva_pub, "colonnes": cols,
         "cpa_maximal_ttc": p["marge_avant_marketing"] / n if n else None,
         "cpa_maximal_ht": p["marge_avant_marketing"] / (1 + tva_pub / 100) / n if n else None,
         "cpa_plan_ht": v["pub"] / n if n else None,
         "taux_remboursement_pct": 100 * v["remboursements"] / p["ca_encaisse"] if p["ca_encaisse"] else None,
         "fragiles": fr, "a_trancher": e.get("a_trancher", []), "alertes": info, "irrealiste": False}
    r["origine"], r["statut_tva"], r["pays"], r["devise"], r["taux_tva_vente_pct"] = origine, statut, q["pays"], _DEV[0], taux
    if pire_tva and not pire_utile:
        r["alertes"].append("colonne pire cas TVA du flux sans objet ou impossible : " + (
            "assujetti, la TVA de vente est déjà retirée du plan" if assujetti else
            "taxe en sus, la taxe de vente n'est pas dans le CA" if statut == "taxe_en_sus" else
            "fournisseur de la même zone, aucune TVA du flux d'import (parametres-projet.md §2)" if origine == "local" else
            "taux de TVA du pays inconnu (écrire taux_tva_vente_pct)"))
    if not v["cotisations_pct"] and "impot_profit_pct" not in lignes:
        r["alertes"].append("ni prélèvement sur le CA ni impot_profit_pct : impôt sur le bénéfice NON compté (société, LLC, Ltd : "
                            "écrire impot_profit_pct, taux fourni par le comptable)")
    if origine == "local" and v["droits_import"]:
        r["alertes"].append("fournisseur de la même zone mais droits d'import saisis : à retirer, sauf facture qui les montre")
    if "origine" not in e:
        r["alertes"].append("origine du fournisseur non écrite : importé pris (pire cas, parametres-projet.md)")
    if r["taux_remboursement_pct"] and r["taux_remboursement_pct"] > 8:
        r["alertes"].append("remboursements au-dessus de 8 % (seuil ESTIMÉ) : ne pas monter la pub, corriger la cause")
    if p["mer_equilibre"] is None:
        r["alertes"].append("marge avant marketing nulle ou négative : aucune pub ne peut être rentable")
    elif p["mer"] is not None and p["mer"] < p["mer_equilibre"]:
        r["alertes"].append("MER sous le MER d'équilibre : le mois perd de l'argent sur la pub")
    if e.get("plausible") and n:
        pic = str(e.get("mois", ""))[5:7] in ("11", "12")
        coef = float(e["plausible"].get("coef_saison", COEF_PIC if pic else 1))
        if pic and "coef_saison" not in e["plausible"]:
            r["alertes"].append(f"mois de pic (Black Friday, Noël) : CPM x {ratio(coef)} par défaut (HYPOTHÈSE, "
                                "economie-unitaire.md §5)")
        r["coef_saison"] = coef
        if "clic_session_pct" not in e["plausible"]:
            r["alertes"].append("part des clics qui deviennent une session : 60 à 85 %, 75 % au centre (HYPOTHÈSE, "
                                "à remplacer par vues de page / clics lien dès 50 clics)")
        lo, mid, hi = plage_cpa(e["plausible"], coef)
        r["cpa_plausible"] = {"meilleur": lo, "central": mid, "pire": hi}
        r["commandes_plausibles"] = {"pire": v["pub"] / hi, "central": v["pub"] / mid, "meilleur": v["pub"] / lo}
        if r["cpa_plan_ht"] and r["cpa_plan_ht"] < lo:
            r["irrealiste"] = True
            r["alertes"].append(f"IRRÉALISTE : CPA supposé {eur(r['cpa_plan_ht'])} sous le meilleur cas plausible "
                                f"{eur(lo)} ; refaire le plan à {ratio(v['pub'] / mid)} commandes (cas central)")
        if r["cpa_maximal_ht"] < lo:
            r["alertes"].append("CPA maximal sous le meilleur cas plausible : la pub froide perd dans tous les cas")
        elif r["cpa_maximal_ht"] < mid:
            r["alertes"].append("CPA maximal sous le cas central : rentable seulement si la pub bat la moyenne")
    if e.get("date_limite"):
        d, nb = date_limite(e["date_limite"], q["pays"])
        if (e["date_limite"].get("pays") or q["pays"]).upper() != "FR" and not e["date_limite"].get("feries"):
            r["alertes"].append("fériés du pays non écrits (clé feries) : week-ends seuls retirés, date limite à ramener")
        r["date_limite_commande"] = {"date": d.isoformat(), "jours_ouvres": nb, "jour_j": e["date_limite"]["jour_j"]}
    c = e.get("tresorerie")
    if c:
        engag7 = 7 * (c.get("pub_par_jour", 0) * (1 + tva_pub / 100) + c.get("fournisseur_par_jour", 0))
        r["couverture_semaines"] = c["disponible"] / engag7 if engag7 else None
        if c["disponible"] <= 0:
            r["alertes"].append("CASH À SEC : couper toute la pub, garder e-mails et SAV")
        elif r["couverture_semaines"] is not None and r["couverture_semaines"] < 1:
            r["alertes"].append("moins d'une semaine d'engagements couverte : baisser la pub avant le prochain débit")
    r["verdict"] = "IRRÉALISTE" if r["irrealiste"] else ("FRAGILE" if fr or r["a_trancher"] else "LISIBLE")
    r["resultat"], r["phrase_resultat"] = resultat(p["benefice_net"], p["ca_net"])
    cm3 = p["marge_avant_marketing"] - p["marketing"]
    if n and cm3 < 0:
        r["alertes"].append(f"CM3 négatif ({eur(cm3 / n)} par commande) : chaque vente achetée en pub coûte de l'argent")
    return r


def unite(u):
    """CPA maximal, ROAS d'équilibre et prix requis pour le plafond, par palier (une commande = un colis)."""
    fr = []
    g = lambda k: lire(u, k, 1, fr)
    q = params(u, fr, fr)
    statut, origine = q["statut"], q["origine"]
    tv = q["taux"] / (100 + q["taux"]) if statut == "assujetti" else 0.0  # part de TVA dans un prix TTC, reversée
    t = q["tva_pub"] / 100 if statut == "franchise" else 0.0  # assujetti ou taxe en sus : TVA de pub récupérée ou sans objet
    t = (1 + t) * (1 + float(u.get("frais_pays_pct", 0)) / 100) - 1  # frais de pays en plus de la dépense, TVA dessus
    k = 1 - (g("paiement_pct") + g("provision_pct")) / 100 - tv - (1 - tv) * g("cotisations_pct") / 100
    if "roas_plafond" not in u:
        fr.append(f"roas_plafond non écrit : défaut du pack {ROAS_PLAFOND_DEFAUT} (HYPOTHÈSE, parametres-projet.md)")
    R = float(u.get("roas_plafond", ROAS_PLAFOND_DEFAUT))
    achat = g("achat_unite") * float(u.get("taux_change_achat", 1))
    droits_colis = 0.0 if origine == "local" else g("droits_colis")
    pct_droits = 0.0 if origine == "local" else float(u.get("droits_pct_valeur", 0)) / 100
    plus = g("transport_colis") + droits_colis + g("paiement_fixe") + g("emballage")
    prix_req = lambda F_, tt: R * F_ / (R * k - (1 + tt)) if R * k > 1 + tt else None
    out = []
    for p in u["paliers"]:
        droits = droits_colis + pct_droits * achat * p["unites"]
        F = achat * p["unites"] + plus + pct_droits * achat * p["unites"]
        marge = k * p["prix"] - F
        marge_si = k * p["prix"] - (F - droits)
        # tranche cible : ROAS (pub HT) qui laisse 15 % puis 20 % du prix par commande, hors frais fixes
        cible = lambda pct: (1 + t) * p["prix"] / (marge - pct / 100 * p["prix"]) if marge > pct / 100 * p["prix"] else None
        out.append({"palier": p["nom"], "prix": p["prix"], "cpa_maximal_ttc": marge,
                    "cpa_maximal_ht": marge / (1 + t),
                    "roas_equilibre": (1 + t) * p["prix"] / marge if marge > 0 else None,
                    "roas_equilibre_sans_tva_pub": p["prix"] / marge if marge > 0 else None,
                    "roas_sans_import": (1 + t) * p["prix"] / marge_si if marge_si > 0 else None,
                    "roas_moins_20_pct": 0.8 * (1 + t) * p["prix"] / marge if marge > 0 else None,
                    "roas_cible_15": cible(15), "roas_cible_20": cible(20),
                    "cout_ajout_panier_plafond": 0.2 * p["prix"],
                    "prix_pour_plafond": prix_req(F, t),
                    "prix_pour_plafond_sans_tva_pub": prix_req(F, 0)})
    r = {"plafond": R, "statut_tva": statut, "origine": origine, "pays": q["pays"], "devise": _DEV[0], "plancher_roas": (1 + t) / k, "plancher_roas_sans_tva_pub": 1 / k,
         "paliers": out, "fragiles": fr}
    if u.get("plausible"):
        if "clic_session_pct" not in u["plausible"]:
            fr.append("clic_session_pct (HYPOTHÈSE par défaut : 60 à 85 %, 75 % au centre)")
        r["cpa_plausible"] = dict(zip(("meilleur", "central", "pire"),
                                      plage_cpa(u["plausible"], float(u["plausible"].get("coef_saison", 1)))))
    return r


def date_limite_fr(b):
    return date_limite(b, "FR")


def eur(x):
    """Montant dans la devise de l'entrée (code ISO), sans devise si elle n'est pas écrite."""
    return "n/a" if x is None else f"{x:,.2f} {_DEV[0]}".replace(",", " ").replace(".", ",").rstrip()


def ratio(x):
    return "impossible" if x is None else f"{x:.2f}".replace(".", ",")


LIBELLES = [("ca_encaisse", "CA encaissé (ventes - remises + port)"), ("ca_net", "CA net (après remboursements)"),
            ("tva_vente", "TVA due sur la vente"), ("couts_variables", "Coûts variables"),
            ("cotisations", "Prélèvements sur le CA (cotisations)"), ("marge_avant_marketing", "Marge avant marketing (CM2)"),
            ("pub_ht", "Pub HT"), ("pub_ttc", "Pub TVA comprise"), ("marketing", "Pub TTC + contenu"),
            ("fixes", "Frais fixes"), ("benefice_net", "**Bénéfice net réel** (avant impôt sur le bénéfice)"),
            ("impot_benefice", "Impôt sur le bénéfice (impot_profit_pct)"), ("benefice_apres_impot", "Bénéfice après impôt")]


def md(e, r):
    cols = r["colonnes"]
    o = [f"# P&L {e.get('mois', '?')} ({r['verdict']}, {r['resultat']}, {r['commandes']} commandes)", "",
         f"Résultat de la colonne plan : le mois {r['phrase_resultat']} (bénéfice net réel).", "",
         "| Ligne | " + " | ".join(c.replace("_", " ") for c in cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for k, lib in LIBELLES:
        o.append(f"| {lib} | " + " | ".join(eur(c[k]) for c in cols.values()) + " |")
    o.append("| MER / MER d'équilibre | " + " | ".join(
        f"{ratio(c['mer'])} / {ratio(c['mer_equilibre'])}" for c in cols.values()) + " |")
    o += ["", f"TVA de pub comptée : {r['tva_pub_pct']:g} %. CPA maximal : {eur(r['cpa_maximal_ttc'])} TTC, "
              f"{eur(r['cpa_maximal_ht'])} HT (à comparer au CPA du gestionnaire de pubs) ; CPA du plan : "
              f"{eur(r['cpa_plan_ht'])} HT."]
    if "cpa_plausible" in r:
        p, c = r["cpa_plausible"], r["commandes_plausibles"]
        o.append(f"CPA plausible HT : {eur(p['meilleur'])} (meilleur) / {eur(p['central'])} (central) / "
                 f"{eur(p['pire'])} (pire) ; commandes que ce budget achète : {ratio(c['pire'])} / "
                 f"{ratio(c['central'])} / {ratio(c['meilleur'])}.")
    if "date_limite_commande" in r:
        d = r["date_limite_commande"]
        o.append(f"Date limite de commande pour le {d['jour_j']} : {d['date']} "
                 f"({d['jours_ouvres']} jours ouvrés avant).")
    o += [f"- À TRANCHER : {t}" for t in r["a_trancher"]]
    o += [f"- Entrée fragile : {f}" for f in r["fragiles"]]
    o += [f"- ALERTE : {a}" for a in r["alertes"]]
    return "\n".join(o)


def md_unite(r):
    o = [f"# Économie par palier (plafond de ROAS {ratio(r['plafond'])} ; {r['statut_tva']} ; fournisseur {r['origine']})", "",
         "| Palier | CPA max TTC | CPA max HT | ROAS d'équilibre | sans TVA de pub | sans les droits | "
         "Prix pour le plafond | sans TVA de pub |", "|---|---|---|---|---|---|---|---|"]
    for p in r["paliers"]:
        o.append(f"| {p['palier']} {eur(p['prix'])} | {eur(p['cpa_maximal_ttc'])} | {eur(p['cpa_maximal_ht'])} | "
                 f"{ratio(p['roas_equilibre'])} | {ratio(p['roas_equilibre_sans_tva_pub'])} | "
                 f"{ratio(p['roas_sans_import'])} | {eur(p['prix_pour_plafond']) if p['prix_pour_plafond'] else 'impossible'} | "
                 f"{eur(p['prix_pour_plafond_sans_tva_pub']) if p['prix_pour_plafond_sans_tva_pub'] else 'impossible'} |")
    o += ["", "| Palier | ROAS à -20 % (perte de 20 % de la pub) | ROAS cible 15 % | ROAS cible 20 % | "
              "Coût par ajout au panier plafond (20 % du prix) |", "|---|---|---|---|---|"]
    for p in r["paliers"]:
        o.append(f"| {p['palier']} | {ratio(p['roas_moins_20_pct'])} | {ratio(p['roas_cible_15'])} | "
                 f"{ratio(p['roas_cible_20'])} | {eur(p['cout_ajout_panier_plafond'])} |")
    o += ["", f"Plancher du ROAS d'équilibre (prix infini) : {ratio(r['plancher_roas'])} avec TVA de pub, "
              f"{ratio(r['plancher_roas_sans_tva_pub'])} sans. ROAS lus sur la pub HT du gestionnaire ; "
              "repères de test d'un formateur (ESTIMÉ), règles de coupe : ecom-ads."]
    if "cpa_plausible" in r:
        p = r["cpa_plausible"]
        o.append(f"CPA plausible HT : {eur(p['meilleur'])} / {eur(p['central'])} / {eur(p['pire'])}.")
    o += [f"- Entrée fragile : {f}" for f in r["fragiles"]]
    return "\n".join(o)


def ecart(visiteurs, taux_pct):
    """Écart relatif détectable par version (risque 5 %, puissance 80 %) : n = 16 p(1-p) / d²."""
    p = taux_pct / 100
    if visiteurs <= 0 or not 0 < p < 1:
        raise ValueError("visiteurs > 0 et 0 < taux < 100 requis")
    d = (16 * p * (1 - p) / visiteurs) ** 0.5
    return {"ecart_absolu_pts": round(d * 100, 3), "ecart_relatif_pct": round(d / p * 100, 1),
            "visiteurs_pour_10_pct": round(16 * (1 - p) / (p * 0.01)),
            "verdict": "INDICATIF" if d / p > 0.2 else "LISIBLE si l'écart attendu dépasse l'écart détectable"}


def test():
    P = {"statut_tva": "franchise", "devise": "EUR", "origine": "importe", "pays": "FR"}
    C = lambda d, **k: calculer({**P, **d}, **k)
    U = lambda d: unite({**P, **d})
    E = lambda x, e="VÉRIFIÉ", pc=False: {"valeur": x, "etiquette": e, "source": "t", "par_commande": pc}
    base = {"ventes_brutes": E(400), "remises": 0, "port_facture": 0, "remboursements": E(40),
            "cotisations_pct": E(10), "cout_produit": E(6, pc=True), "tva_fournisseur": 0, "transport": E(3, pc=True),
            "droits_import": 0, "frais_paiement": 0, "frais_devise": 0, "emballage": 0,
            "provision_retours": 0, "litiges": 0, "pub": E(100, "HYPOTHÈSE"), "abonnements": E(36)}
    e = {"mois": "T", "commandes": 10, "a_trancher": ["TVA"], "tva_pub_pct": 0, "lignes": dict(base),
         "tresorerie": {"disponible": 0, "pub_par_jour": 10}}
    r = C(e)
    p = r["colonnes"]["plan"]
    assert p["ca_net"] == 360 and abs(p["cotisations"] - 36) < 1e-9  # cotisations sur CA net
    assert abs(p["marge_avant_marketing"] - (360 - 90 - 36)) < 1e-9
    assert abs(p["benefice_net"] - (234 - 100 - 36)) < 1e-9
    assert r["fragiles"] == ["pub (HYPOTHÈSE)"] and r["verdict"] == "FRAGILE"
    assert r["resultat"] == "GAGNE" and r["phrase_resultat"].startswith("gagne")
    assert any("CASH À SEC" in a for a in r["alertes"]) and any("8 %" in a for a in r["alertes"])
    # 1. cotisations absentes : refus
    for bad, mot in [({k: v for k, v in base.items() if k != "cotisations_pct"}, "cotisations_pct"),
                     (dict(base, frais_paiment=30), "frais_paiment"),
                     (dict(base, ventes_brutes={"valeur": 1}), "étiquette")]:
        try:
            C({"commandes": 1, "lignes": bad})
            raise AssertionError(f"accepté : {mot}")
        except ValueError as err:
            assert mot in str(err), err
    # 2. poste attendu absent : compté 0, signalé, FRAGILE
    r = C({"commandes": 10, "tva_pub_pct": 0, "lignes": {k: v for k, v in base.items() if k != "frais_paiement"}
                  | {"pub": E(100)}})
    assert "frais_paiement (absent, compté 0)" in r["fragiles"] and r["verdict"] == "FRAGILE"
    # 3. nombre nu non nul : non étiqueté, FRAGILE
    r = C({"commandes": 10, "tva_pub_pct": 0, "lignes": dict(base, pub=E(100), transport=30)})
    assert r["fragiles"] == ["transport (nombre sans étiquette)"] and r["verdict"] == "FRAGILE"
    # 4. TVA de pub par défaut à 20 %, colonnes CPA maximal, pire cas TVA, ACRE
    r = C({"commandes": 10, "lignes": dict(base, pub=E(100), cotisations_acre_pct=E(7.5, "ESTIMÉ"))},
                 cpa_max=True, pire_tva=True)
    c = r["colonnes"]
    assert abs(c["plan"]["marketing"] - 120) < 1e-9 and r["verdict"] == "LISIBLE"
    assert abs(c["au_cpa_maximal"]["benefice_net"] + 36) < 1e-9
    assert abs(c["pire_cas_tva_vente"]["tva_vente"] - 60) < 1e-9
    assert abs(c["pire_cas_tva_vente"]["cotisations"] - 30) < 1e-9
    assert abs(c["si_acre_accordee"]["cotisations"] - 27) < 1e-9
    # 5. remises et port facturé
    r = C({"commandes": 10, "lignes": dict(base, pub=E(100), remises=E(50), port_facture=E(20))})
    assert r["colonnes"]["plan"]["ca_net"] == 330
    # 6. CPA plausible : 5 € de CPA = IRRÉALISTE
    pl = {"cpm": [7, 15], "ctr_lien_pct": [0.8, 1.5], "cvr_pct": [0.5, 2.5],
          "central": {"cpm": 10, "ctr_lien_pct": 1.1, "cvr_pct": 1.2}}
    brut = dict(pl, clic_session_pct=[100, 100], central=dict(pl["central"], clic_session_pct=100))
    lo0, mid0, hi0 = plage_cpa(brut)
    assert abs(lo0 - 18.6667) < 1e-3 and abs(hi0 - 375) < 1e-9  # un clic = une session : ancien calcul
    lo, mid, hi = plage_cpa(pl)  # défaut 60 à 85 %, 75 % au centre
    assert abs(lo - lo0 / 0.85) < 1e-9 and abs(mid - mid0 / 0.75) < 1e-9 and abs(hi - 625) < 1e-9
    r = C({"commandes": 20, "plausible": pl, "lignes": dict(base, pub=E(100))})
    assert r["verdict"] == "IRRÉALISTE" and any("IRRÉALISTE" in a for a in r["alertes"])
    assert any("session" in a for a in r["alertes"])
    # 7. unité : lot de 2 à 39,99 €, plafond 1,5 (cas de test)
    u = {"paliers": [{"nom": "Duo", "prix": 39.99, "unites": 2}], "roas_plafond": 1.5,
         "achat_unite": E(2.83), "transport_colis": E(3), "droits_colis": E(5), "paiement_fixe": E(0.25),
         "emballage": 0, "paiement_pct": E(1.5), "provision_pct": E(5), "cotisations_pct": E(12.3),
         "tva_pub_pct": E(20)}
    d = U(u)["paliers"][0]
    assert abs(d["cpa_maximal_ttc"] - 18.5619) < 1e-3 and abs(d["roas_equilibre"] - 2.5853) < 1e-3
    assert abs(d["prix_pour_plafond_sans_tva_pub"] - 95.73) < 0.05 and d["prix_pour_plafond"] > 1000
    assert abs(d["roas_moins_20_pct"] - 0.8 * d["roas_equilibre"]) < 1e-9 and abs(d["roas_cible_20"] - 4.5426) < 1e-3
    assert abs(d["roas_cible_15"] - 3.8197) < 1e-3 and abs(d["cout_ajout_panier_plafond"] - 7.998) < 1e-9
    # 8. date limite : 24/12/2026 (jeudi) moins 20 jours ouvrés, 11/11 hors champ
    dl, nb = date_limite_fr({"jour_j": "2026-12-24", "traitement_max_ouvres": 3, "transport_max_ouvres": 15})
    assert nb == 20 and dl == dt.date(2026, 11, 26), dl
    # 9. écart détectable : 20 000 visiteurs à 2,5 % voient environ 18 % ; 10 % demandent environ 62 400
    x = ecart(20000, 2.5)
    assert abs(x["ecart_relatif_pct"] - 17.7) < 0.2 and abs(x["visiteurs_pour_10_pct"] - 62400) < 10
    assert ecart(150, 1.2)["verdict"] == "INDICATIF"
    # 10. fériés mobiles : Pâques 2026 et 2027, Fête des mères 2027 (Ascension 06/05, Pentecôte 17/05)
    assert paques(2026) == dt.date(2026, 4, 5) and paques(2027) == dt.date(2027, 3, 28)
    assert ferie(dt.date(2027, 5, 6), "FR") and ferie(dt.date(2027, 5, 17), "FR") and not ferie(dt.date(2027, 5, 18), "FR")
    dl, _ = date_limite_fr({"jour_j": "2027-05-30", "traitement_max_ouvres": 3, "transport_max_ouvres": 10})
    assert dl == dt.date(2027, 5, 7), dl
    # 11. saison : décembre = CPM x 1,3 par défaut et alerte ; coef_saison explicite respecté
    r = C({"mois": "2026-12", "commandes": 20, "plausible": pl, "lignes": dict(base, pub=E(100))})
    assert abs(r["cpa_plausible"]["meilleur"] - lo * 1.3) < 1e-9 and any("pic" in a for a in r["alertes"])
    r = C({"mois": "2027-01", "commandes": 20, "plausible": pl, "lignes": dict(base, pub=E(100))})
    assert r["coef_saison"] == 1
    r = C({"mois": "2026-11", "commandes": 20, "plausible": dict(pl, coef_saison=1.66),
                  "lignes": dict(base, pub=E(100))})
    assert abs(r["cpa_plausible"]["pire"] - hi * 1.66) < 1e-9 and not any("pic" in a for a in r["alertes"])
    # 12. deuxième axe : un mois réel, tout VÉRIFIÉ, qui perd 500 € sort LISIBLE ET PERD
    reel = dict(base, pub=E(500), abonnements=E(234))
    r = C({"commandes": 10, "tva_pub_pct": 0, "lignes": reel})
    assert r["verdict"] == "LISIBLE" and r["resultat"] == "PERD", r
    assert abs(r["colonnes"]["plan"]["benefice_net"] + 500) < 1e-9 and r["phrase_resultat"] == "perd 500,00 EUR"
    assert any("CM3 négatif" in a for a in r["alertes"]) and "PERD" in md({"mois": "T"}, r)
    r = C({"commandes": 10, "tva_pub_pct": 0, "lignes": dict(base, pub=E(234), abonnements=E(3))})
    assert r["resultat"] == "À L'ÉQUILIBRE", r["resultat"]
    # 13. paramètres du projet : fournisseur UE, assujetti, plafond absent
    r = C({"commandes": 10, "origine": "UE", "lignes": dict(base, pub=E(100))}, pire_tva=True)
    assert "pire_cas_tva_vente" not in r["colonnes"] and any("sans objet" in a for a in r["alertes"])
    r = calculer({"commandes": 10, "pays": "FR", "statut_tva": "franchise", "lignes": dict(base, pub=E(100))}, pire_tva=True)
    assert "pire_cas_tva_vente" in r["colonnes"] and any("non écrite" in a for a in r["alertes"])
    r = C({"commandes": 10, "statut_tva": "assujetti", "lignes": dict(base, pub=E(100))}, pire_tva=True)
    assert abs(r["colonnes"]["plan"]["tva_vente"] - 60) < 1e-9 and r["tva_pub_pct"] == 0
    assert "pire_cas_tva_vente" not in r["colonnes"]
    sans = {k: v for k, v in u.items() if k != "roas_plafond"}
    x = U(dict(sans, origine="UE"))
    assert x["plafond"] == ROAS_PLAFOND_DEFAUT and any("défaut du pack" in f for f in x["fragiles"])
    assert abs(x["paliers"][0]["cpa_maximal_ttc"] - (d["cpa_maximal_ttc"] + 5)) < 1e-9, "UE : droits à 0"
    a = U(dict(u, statut_tva="assujetti"))["paliers"][0]
    k_a = 1 - 0.065 - 1 / 6 - (5 / 6) * 0.123
    assert abs(a["cpa_maximal_ttc"] - (k_a * 39.99 - (2 * 2.83 + 3 + 5 + 0.25))) < 1e-9 and a["cpa_maximal_ht"] == a["cpa_maximal_ttc"]
    try:
        C({"commandes": 1, "origine": "Chine", "lignes": base})
        raise AssertionError("origine inconnue acceptée")
    except ValueError:
        pass
    # 14. tout pays : taxe en sus (US), assujetti DE à 19 %, GB, devise, fériés, droits ad valorem, change
    r = C({"commandes": 10, "pays": "US", "statut_tva": "taxe_en_sus", "devise": "USD", "tva_pub_pct": 0,
           "lignes": dict(base, pub=E(100))}, pire_tva=True)
    assert r["colonnes"]["plan"]["tva_vente"] == 0 and "pire_cas_tva_vente" not in r["colonnes"]
    assert r["taux_tva_vente_pct"] is None and eur(1) == "1,00 USD" and r["devise"] == "USD"
    r = C({"commandes": 10, "pays": "DE", "statut_tva": "assujetti", "lignes": dict(base, pub=E(100))})
    assert abs(r["colonnes"]["plan"]["tva_vente"] - 360 * 19 / 119) < 1e-9 and r["taux_tva_vente_pct"] == 19
    r = C({"commandes": 10, "pays": "ZZ", "statut_tva": "franchise", "lignes": dict(base, pub=E(100))}, pire_tva=True)
    assert "pire_cas_tva_vente" not in r["colonnes"] and any("inconnu" in a for a in r["alertes"])
    for bad in ({"pays": "ZZ", "statut_tva": "assujetti"}, {"statut_tva": "micro"}, {"origine": "Chine"}):
        try:
            C(dict(bad, commandes=1, lignes=base))
            raise AssertionError(f"accepté : {bad}")
        except ValueError:
            pass
    r = calculer({"commandes": 10, "pays": "FR", "tva_pub_pct": 0, "lignes": dict(base, pub=E(100))})
    assert r["statut_tva"] == "franchise" and any("statut_tva non écrit" in f for f in r["fragiles"])
    assert any("devise non écrite" in a for a in r["alertes"])
    # fériés : GB sans liste = week-ends seuls ; liste écrite = jour retiré ; FR = fériés français
    dl, nb = date_limite({"jour_j": "2026-12-28", "traitement_max_ouvres": 1, "transport_max_ouvres": 1, "marge_ouvres": 0}, "GB")
    assert dl == dt.date(2026, 12, 24), dl  # 26 et 27 week-end, 25 pas retiré faute de liste
    dl, nb = date_limite({"jour_j": "2026-12-28", "traitement_max_ouvres": 1, "transport_max_ouvres": 1, "marge_ouvres": 0,
                          "feries": ["2026-12-25"]}, "GB")
    assert dl == dt.date(2026, 12, 23), dl
    r = C({"commandes": 5, "pays": "GB", "mois": "2026-12", "lignes": dict(base, pub=E(100)),
           "date_limite": {"jour_j": "2026-12-28", "traitement_max_ouvres": 1, "transport_max_ouvres": 1}})
    assert any("fériés du pays" in a for a in r["alertes"])
    # unité : droits ad valorem et change du fournisseur
    v0 = U(dict(u, origine="importe"))["paliers"][0]
    v1 = U(dict(u, origine="importe", droits_pct_valeur=10, taux_change_achat=2))["paliers"][0]
    achat2 = 2.83 * 2 * 2
    k = 1 - 0.065 - 0.123
    assert abs(v1["cpa_maximal_ttc"] - (k * 39.99 - (achat2 * 1.10 + 3 + 5 + 0.25))) < 1e-9 and v1["cpa_maximal_ttc"] < v0["cpa_maximal_ttc"]
    xs = U(dict(u, statut_tva="taxe_en_sus"))["paliers"][0]
    assert xs["cpa_maximal_ht"] == xs["cpa_maximal_ttc"]
    # 15. CLI réel (--unite et mois) sur fichiers temporaires ; impôt sur le bénéfice d'une société ou LLC
    import os
    import tempfile
    with tempfile.TemporaryDirectory() as d_:
        fu, fm = os.path.join(d_, "u.json"), os.path.join(d_, "m.json")
        with open(fu, "w", encoding="utf-8", newline="") as f:
            json.dump(dict(u, pays="US", devise="USD", statut_tva="taxe_en_sus", origine="importe"), f)
        with open(fm, "w", encoding="utf-8", newline="") as f:
            json.dump({**P, "commandes": 10, "lignes": dict(base, pub=E(100))}, f)
        c1, t1 = cli(["--unite", fu])
        c2, t2 = cli([fm, "--pub-cpa-max"])
        c3, t3 = cli(["--unite", fu, "--json"])
    assert c1 == 0 and "Économie par palier" in t1 and "USD" in t1, t1
    assert c2 == 0 and "Bénéfice après impôt" in t2 and c3 == 0 and json.loads(t3)["devise"] == "USD"
    llc = dict(base, pub=E(100), cotisations_pct=E(0, "HYPOTHÈSE"), impot_profit_pct=E(25, "HYPOTHÈSE"))
    r = C({"commandes": 10, "pays": "US", "statut_tva": "taxe_en_sus", "devise": "USD", "tva_pub_pct": 0, "lignes": llc})
    p = r["colonnes"]["plan"]
    assert abs(p["impot_benefice"] - 0.25 * p["benefice_net"]) < 1e-9 and p["benefice_net"] > 0
    assert abs(p["benefice_apres_impot"] - 0.75 * p["benefice_net"]) < 1e-9
    r = C({"commandes": 10, "tva_pub_pct": 0, "lignes": dict(base, pub=E(100), cotisations_pct=E(0, "HYPOTHÈSE"))})
    assert any("impôt sur le bénéfice NON compté" in a for a in r["alertes"])
    perte = C({"commandes": 10, "tva_pub_pct": 0, "lignes": dict(reel, impot_profit_pct=E(25))})["colonnes"]["plan"]
    assert perte["impot_benefice"] == 0, "pas d'impôt sur une perte"
    print("pnl.py --test : OK (15 groupes)")


def cli(argv):
    """Ligne de commande : renvoie (code de sortie, texte). Testée par --test (le CLI --unite a déjà cassé)."""
    args = [a for a in argv if not a.startswith("--")]
    if "--ecart" in argv and len(args) == 2:
        return 0, json.dumps(ecart(float(args[0]), float(args[1].replace(",", "."))), ensure_ascii=False)
    if not args:
        return 2, __doc__
    with open(args[0], encoding="utf-8") as f:
        ent = json.load(f)
    nc = next((a.split("=", 1)[1] for a in argv if a.startswith("--commandes=")), None)
    try:
        if "--unite" in argv:
            res = unite(ent)
            txt = md_unite(res)
        else:
            res = calculer(ent, commandes=nc, cpa_max="--pub-cpa-max" in argv, pire_tva="--pire-cas-tva" in argv)
            txt = md(ent, res)
    except (ValueError, KeyError) as err:
        return 2, f"REFUS : {err}"
    return 0, json.dumps(res, indent=2, ensure_ascii=False) if "--json" in argv else txt


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
        sys.exit(0)
    code, out = cli(sys.argv[1:])
    print(out)
    sys.exit(code)
