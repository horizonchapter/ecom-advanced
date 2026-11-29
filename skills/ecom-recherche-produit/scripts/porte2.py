"""Porte 2 d'ecom-recherche-produit : colonne de DÉCISION par palier (pire cas TVA du flux, régime douanier
de l'UE au-delà de 150 EUR ou droits saisis pour tout autre marché, marge de sécurité, mode payant ou organique),
au-dessus de pnl.py --unite (expert-ecom), avec les MÊMES paramètres et le même vocabulaire que pnl.py.

Usage :
  python porte2.py unite.json [--json]
  python porte2.py --test
Entrée : la même que pnl.py --unite (expert-ecom/references/economie-unitaire.md §6), plus des clés facultatives :
  "mode": "payant" | "organique"                              (défaut payant)
  "tva_flux": {"tranchee_le": "AAAA-MM-JJ", "par": "...", "regime": "tva_vente" | "tva_import_cout" | "aucune"}
      absent = case vide = pire cas "tva_vente" (20/120 du prix dû sur la vente), jamais 0 présenté comme sûr
  "regime_normal": {"droits_taux_pct": <ligne étiquetée>, "dedouanement_colis": <ligne étiquetée>}
      lu seulement si un colis vaut plus de 150 EUR ; absent = pire cas HYPOTHÈSE (12 %, 25 EUR)
  "organique": {"heures_semaine": h, "taux_horaire_vise": eur}
  "categories_colis": n  catégories douanières par colis (défaut 1) : multiplie droits_colis (UE : 3 + 2 EUR par catégorie)
      sous 150 EUR, et les 2 EUR de traitement au-delà ; un palier peut la redonner
  "pays", "devise", "statut_tva", "origine", "taux_tva_vente_pct", "tva_pub_pct", "droits_pct_valeur",
  "taux_change_achat" : lus par pnl.params, mêmes valeurs et mêmes alias que pnl.py (origine "importe" | "local",
      anciens "hors_UE" | "UE" ; statut "franchise" | "assujetti" | "taxe_en_sus") ; "taux_tva_pct" = ancien nom de
      taux_tva_vente_pct, accepté. local : ni droits, ni TVA du flux, ni régime au-delà du seuil. taxe_en_sus (sales
      tax américaine ou canadienne ajoutée au prix) : aucune TVA de vente dans le CA, aucune TVA du flux.
  "marche": "UE" (ou pays de l'UE dans "pays") : régime douanier de l'UE modélisé (droits_colis forfaitaire + 2 EUR par
      catégorie, seuil 150 EUR) ; tout autre marché : droits_colis et droits_pct_valeur saisis À LA MAIN d'après
      references/recherche-par-marche.md §4 et expert-ecom/references/marches-monde.md, alerte écrite, aucun seuil codé
  "roas_plafond" : absent = défaut du pack (pnl.ROAS_PLAFOND_DEFAUT, HYPOTHÈSE) ; l'état est TOUJOURS donné aussi
      au plafond par défaut : un refus qui ne tient qu'au plafond du propriétaire = « REFUSÉ par le plafond seul »
  palier : "valeur_douane_colis" (défaut = prix payé par le client, pire cas), "plausible" (CPA plausible du palier)
  "canal": "meta" (défaut) | "google" ; "frais_pays_pct" : frais de pays de la régie facturés en plus de la dépense ;
      absent = table datée de pnl.py (FRAIS_PAYS_META, SURCHARGE_GOOGLE) lue sur "pays" ; pays hors table = 0, alerte
  "mix_paiement": {"carte": {"part_pct": 60, "taux_pct": 1.5, "fixe": 0.25}, "paypal": {...}, "facture": {...}}
      remplace paiement_pct et paiement_fixe par leur moyenne pondérée (DE et AT : PayPal et facture pèsent lourd)
  société de capitaux (Ltd, GmbH, LLC, SAS) : cotisations_pct à 0 étiqueté ; la marge se lit AVANT impôt sur le bénéfice
Clé inconnue : refus (une faute de frappe ne doit pas compter 0 en silence). Clés libres : "objet", "source*", "_*".
Au-delà de 150 EUR : TVA d'import comptée en coût ET TVA de vente au pire cas tant que la case TVA du flux est vide.
Seuils (HYPOTHÈSE d'opérateur, references/validation-5-portes.md §2) : marge de sécurité 0,9 x plafond ;
ROUGE structurelle sous 1,15 x plancher ; organique : CM2 >= max(10 EUR, 20 % du prix) et <= 10 ventes par semaine
pour payer les heures, ROUGE au-delà de 30. Aucun appel réseau.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "expert-ecom" / "scripts"))
import pnl  # noqa: E402  (base expert-ecom, dossier frère installé ou source)

SEUIL_COLIS = 150.0   # droit forfaitaire de 3 EUR et IOSS : envoi de 150 EUR ou moins (base, economie-unitaire.md §2 point 3)
TRAITEMENT = 2.0      # frais de traitement UE par catégorie, sans seuil de valeur (même source)
TVA = 0.20
PAYS_UE = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "LT", "LU",
           "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}  # 27 États membres (union douanière ; pas CH, NO, GB)
CLES = {"paliers", "roas_plafond", "achat_unite", "transport_colis", "droits_colis", "paiement_fixe", "paiement_pct",
        "emballage", "provision_pct", "cotisations_pct", "impot_profit_pct", "tva_pub_pct", "marche", "plausible", "tva_flux",
        "regime_normal", "organique", "categories_colis", "pays", "devise", "statut_tva", "origine", "taux_tva_vente_pct",
        "taux_tva_pct", "droits_pct_valeur", "taux_change_achat", "mode", "canal", "frais_pays_pct", "mix_paiement"}
PAYS_FACTURE = {"DE", "AT"}  # PayPal 28,5 % et facture 25,8 % du CA en ligne allemand 2024 (EHI, ecom-etude-cible SOURCES.md)
PIRE_DROITS_PCT, PIRE_DEDOUANEMENT = 12.0, 25.0  # shortcut: pires cas HYPOTHÈSE, remplacés par le code TARIC et le devis DDP


def calcul(u):
    fr = []
    g = lambda k, src=u: pnl.lire(src, k, 1, fr)
    inconnues = sorted(k for k in u if k not in CLES and not k.startswith(("objet", "source", "_")))
    if inconnues:
        raise ValueError(f"clé inconnue {inconnues} ; clés valides : {', '.join(sorted(CLES))}")
    if "taux_tva_pct" in u and "taux_tva_vente_pct" not in u:
        u = dict(u, taux_tva_vente_pct=u["taux_tva_pct"])
    q = pnl.params(u, fr)  # mêmes paramètres que pnl.py : refus d'une valeur inconnue, devise d'affichage posée
    origine, statut = q["origine"], q["statut"]
    taux = q["taux"]
    if taux is None and statut != "taxe_en_sus":
        taux = 20.0
        fr.append("taux de TVA du pays de vente non écrit et pays inconnu : 20 % pris (pire cas), écrire taux_tva_vente_pct")
    TVA = (taux or 0.0) / 100  # local : remplace la constante du module
    ue = u.get("marche") == "UE" or q["pays"] in PAYS_UE
    if not ue and origine == "importe":
        fr.append("marché %s : régime douanier hors UE non modélisé ; droits_colis, droits_pct_valeur, taux de taxe et "
                  "tva_flux saisis d'après recherche-par-marche.md §4 et marches-monde.md (VÉRIFIER sur la source officielle)"
                  % (u.get("marche") or q["pays"] or "non écrit"))
    assujetti = statut == "assujetti"
    t = q["tva_pub"] / 100 if statut == "franchise" else 0.0
    canal = u.get("canal", "meta")
    if canal not in ("meta", "google"):
        raise ValueError("canal = meta | google")
    fp = u.get("frais_pays_pct")
    if fp is None and mode_de(u) == "payant":
        fp = pnl.frais_pays(q["pays"], canal) if q["pays"] else None
        if fp is None:
            fp = 0.0
            fr.append(f"frais de pays {canal} non saisis et pays hors table : 0 compté (frais_pays_pct)")
        elif fp:
            fr.append(f"frais de pays {canal} {q['pays']} = {fp:g} % tirés de la table datée de pnl.py (à confirmer sur la facture)")
    fp = float(fp or 0)
    t = (1 + t) * (1 + fp / 100) - 1  # frais de pays facturés en plus de la dépense, TVA comptée dessus
    pay_pct, pay_fixe = g("paiement_pct"), None
    mix = u.get("mix_paiement")
    if mix:
        tot = sum(float(m["part_pct"]) for m in mix.values())
        if abs(tot - 100) > 0.5:
            raise ValueError(f"mix_paiement : parts = {tot:g} %, 100 attendus")
        pay_pct = sum(float(m["part_pct"]) * float(m["taux_pct"]) for m in mix.values()) / 100
        pay_fixe = sum(float(m["part_pct"]) * float(m.get("fixe", 0)) for m in mix.values()) / 100
    elif q["pays"] in PAYS_FACTURE:
        fr.append(f"{q['pays']} : PayPal et paiement sur facture pèsent lourd, mix_paiement non saisi (frais sous-estimés ?)")
    if "cotisations_pct" not in u:
        fr.append("cotisations_pct absent : 0 compté (société : marge AVANT impôt sur le bénéfice, à dire en tête)")
    pct, cot = (pay_pct + g("provision_pct")) / 100, g("cotisations_pct") / 100
    if "roas_plafond" not in u:
        fr.append(f"roas_plafond non écrit : défaut du pack {pnl.ROAS_PLAFOND_DEFAUT} (parametres-projet.md)")
    if "origine" not in u:
        fr.append("origine du fournisseur non écrite : importé pris (pire cas)")
    R, mode = float(u.get("roas_plafond", pnl.ROAS_PLAFOND_DEFAUT)), mode_de(u)
    tf = u.get("tva_flux") or {}
    regime = tf.get("regime", "tva_vente") if tf.get("tranchee_le") else "tva_vente"
    if origine == "local":
        regime = "aucune"  # pas d'import : la question de la TVA du flux n'existe pas
    if assujetti:
        regime = "assujetti"
    if statut == "taxe_en_sus":
        regime = "taxe_en_sus"  # taxe ajoutée au prix et reversée : ni dans le CA ni dans la marge
    rn = u.get("regime_normal", {})
    org = u.get("organique", {})
    fixe = g("transport_colis") + (g("paiement_fixe") if pay_fixe is None else pay_fixe) + g("emballage")
    pct_droits = 0.0 if origine == "local" else float(u.get("droits_pct_valeur", 0)) / 100
    change = float(u.get("taux_change_achat", 1))
    out = []
    for p in u["paliers"]:
        P, achat = float(p["prix"]), g("achat_unite") * change * p["unites"]
        V = float(p.get("valeur_douane_colis", P))
        ncat = int(p.get("categories_colis", u.get("categories_colis", 1)))
        normal = ue and V > SEUIL_COLIS and origine == "importe"
        if origine == "local":
            imp, tv = 0.0, (P * TVA / (1 + TVA) if assujetti else 0.0)
        elif normal:  # déclaration normale : droits au taux du produit, TVA d'import, honoraires du transporteur
            taux = (g("droits_taux_pct", rn) if "droits_taux_pct" in rn else
                    100 * pct_droits if "droits_pct_valeur" in u else PIRE_DROITS_PCT)
            dedou = g("dedouanement_colis", rn) if "dedouanement_colis" in rn else PIRE_DEDOUANEMENT
            if ("droits_taux_pct" not in rn and "droits_pct_valeur" not in u) or "dedouanement_colis" not in rn:
                fr.append(f"{p['nom']} : colis > 150 EUR, pire cas pris (devis DDP écrit obligatoire)")
            droits = taux / 100 * V
            imp = droits + TRAITEMENT * ncat + dedou + (0.0 if assujetti else TVA * (V + droits))
            # shortcut: TVA d'import comptée en coût au pire cas même assujetti ou franchise ; DDP écrit avant décision
            tv = P * TVA / (1 + TVA) if regime in ("tva_vente", "assujetti") else 0.0  # pire cas : les deux TVA tant que la case est vide
        else:  # sous le seuil de l'UE, ou tout autre marché : droits saisis (forfait par colis + % de la valeur)
            imp = g("droits_colis") * ncat + pct_droits * achat
            tv = P * TVA / (1 + TVA) if regime in ("tva_vente", "assujetti") else 0.0
            if regime == "tva_import_cout":
                imp += TVA * (achat + g("transport_colis") + 3.0 * ncat)
        F = achat + fixe + imp
        cm2 = P * (1 - pct) - tv - (P - tv) * cot - F
        plancher = (1 + t) / ((1 - pct) - tv / P - (1 - tv / P) * cot)
        r = {"palier": p["nom"], "prix": P, "colis_plus_de_150": normal, "regime_ue": ue, "categories": ncat, "tva_vente": tv, "cm2": cm2,
             "cpa_max_ht": cm2 / (1 + t), "roas_equilibre": (1 + t) * P / cm2 if cm2 > 0 else None,
             "plancher": plancher}
        pl = p.get("plausible") or u.get("plausible")
        if pl:
            r["cpa_plausible"] = dict(zip(("meilleur", "central", "pire"), pnl.plage_cpa(pl)))
        if mode == "payant":
            r["etat"] = etat_payant(r, R)
            D = pnl.ROAS_PLAFOND_DEFAUT
            r["etat_plafond_defaut"] = etat_payant(r, D) if R != D else r["etat"]
            if R != D and refuse(r["etat"]):  # « par le plafond seul » seulement si le défaut passe (VERTE ou ORANGE)
                r["etat"] = ("REFUSÉ par le plafond seul (" if passe(r["etat_plafond_defaut"]) else
                             "ROUGE aux deux plafonds (") + r["etat"] + ")"
            if r.get("cpa_plausible") and r["cpa_plausible"]["central"] > P:
                r["alerte"] = "CPA central au-dessus du prix : la pub froide ne vend pas ce produit seul"
        else:
            r["etat"] = etat_organique(r, org)
        out.append(r)
    return {"mode": mode, "plafond": R, "canal": canal, "frais_pays_pct": fp, "avant_impot": "cotisations_pct" not in u
            or not g("cotisations_pct") or "impot_profit_pct" in u, "plafond_defaut": pnl.ROAS_PLAFOND_DEFAUT, "origine": origine,
            "statut_tva": statut, "regime_tva": regime, "pays": q["pays"], "devise": pnl._DEV[0], "regime_ue": ue,
            "tva_tranchee": bool(tf.get("tranchee_le")) or regime in ("aucune", "assujetti", "taxe_en_sus"),
            "paliers": out, "fragiles": fr}


def mode_de(u):
    return u.get("mode", "payant")


def passe(etat):
    return etat.startswith(("VERTE", "ORANGE", "plafond tenu"))


def refuse(etat):
    return etat.startswith("ROUGE structurelle") or etat == "au-dessus du plafond"


def etat_payant(r, R):
    if r["cm2"] <= 0:
        return "ROUGE : marge nulle"
    if R < 1.15 * r["plancher"]:
        return "ROUGE structurelle de fait (a)"
    if r["roas_equilibre"] > R:
        return "au-dessus du plafond"
    bord = r["roas_equilibre"] > 0.9 * R
    p = r.get("cpa_plausible")
    if not p:
        return "plafond tenu, CPA plausible absent : ORANGE au mieux"
    if r["cpa_max_ht"] < p["meilleur"]:
        return "ROUGE : sous le meilleur cas plausible"
    if r["cpa_max_ht"] < p["central"]:
        return "ORANGE : entre meilleur et central" + (", au bord du plafond" if bord else "")
    return "ORANGE : au bord du plafond" if bord else "VERTE possible"


def etat_organique(r, org):
    if r["cm2"] <= 0:
        return "ROUGE : marge nulle"
    if not org.get("heures_semaine") or not org.get("taux_horaire_vise"):
        return "ORANGE : heures par semaine ou taux horaire visé absents"
    r["ventes_semaine_pour_heures"] = v = org["heures_semaine"] * org["taux_horaire_vise"] / r["cm2"]
    if v > 30:
        return "ROUGE : plus de 30 ventes par semaine pour payer les heures"
    if r["cm2"] < max(10.0, 0.2 * r["prix"]) or v > 10:
        return "ORANGE"
    return "VERTE possible"


def md(r):
    e, x = pnl.eur, pnl.ratio
    tete = ("fournisseur de la même zone : aucune TVA du flux" if r["origine"] == "local" and r["regime_tva"] == "aucune" else
            "assujetti : TVA de vente due, TVA de pub et d'import récupérées" if r["regime_tva"] == "assujetti" else
            "taxe de vente en sus du prix (sales tax) : ni dans le CA ni dans la marge" if r["regime_tva"] == "taxe_en_sus" else
            "TVA du flux tranchée : " + r["regime_tva"]) if r["tva_tranchee"] else \
        "TVA du flux NON tranchée : colonne de décision au pire cas (TVA de vente due sur le prix)"
    seuil = "Colis > 150 EUR (UE)" if r["regime_ue"] else "Régime douanier"
    pub = f" ; frais de pays {r['canal']} {r['frais_pays_pct']:g} % compris" if r["mode"] == "payant" else ""
    o = [f"Mode {r['mode']} ; plafond de ROAS {x(r['plafond'])} (VERTE au plus {x(0.9 * r['plafond'])}) ; "
         f"plafond par défaut du pack {x(r['plafond_defaut'])} ; {tete}{pub}."] +         ["Marge lue AVANT impôt sur le bénéfice (société ou cotisations à 0)."] * r["avant_impot"] + ["",
         f"| Palier | {seuil} | TVA de vente comptée | CM2 décision | CPA max HT décision | ROAS d'équilibre décision"
         " | Plancher | État au plafond | État au plafond par défaut |", "|---|---|---|---|---|---|---|---|---|"]
    for p in r["paliers"]:
        col = ("oui" if p["colis_plus_de_150"] else "non") if p["regime_ue"] else "droits saisis"
        o.append(f"| {p['palier']} {e(p['prix'])} | {col}{f" ({p['categories']} cat.)" if p['categories'] > 1 else ''} | {e(p['tva_vente'])} | "
                 f"{e(p['cm2'])} | {e(p['cpa_max_ht'])} | {x(p['roas_equilibre'])} | {x(p['plancher'])} | {p['etat']} | "
                 f"{p.get('etat_plafond_defaut', 'n/a')} |")
    o += [f"ALERTE {p['palier']} : {p['alerte']}" for p in r["paliers"] if p.get("alerte")]
    if any(p.get("ventes_semaine_pour_heures") for p in r["paliers"]):
        o.append("Ventes par semaine pour payer les heures : " + " ; ".join(
            f"{p['palier']} {x(p['ventes_semaine_pour_heures'])}" for p in r["paliers"] if p.get("ventes_semaine_pour_heures")))
    if r["fragiles"]:
        o.append("Entrées fragiles : " + ", ".join(sorted(set(r["fragiles"]))))
    return "\n".join(o)


def base_tva(u):
    return calcul(u)["paliers"][0]["tva_vente"]


def test():
    L = lambda v, e="ESTIMÉ": {"valeur": v, "etiquette": e, "source": "test"}
    u = {"paliers": [{"nom": "Duo", "prix": 39.99, "unites": 2}, {"nom": "Gros", "prix": 169.0, "unites": 2}],
         "roas_plafond": 3.0, "achat_unite": L(5.66), "transport_colis": L(3.0), "droits_colis": L(5.0),
         "paiement_fixe": L(0.25), "paiement_pct": L(1.5), "emballage": 0, "provision_pct": L(5),
         "cotisations_pct": L(12.3, "VÉRIFIÉ"), "tva_pub_pct": L(20), "marche": "UE",
         "plausible": {"cpm": [7, 15], "ctr_lien_pct": [0.8, 1.5], "cvr_pct": [0.5, 2.5],
                       "central": {"cpm": 10, "ctr_lien_pct": 1.1, "cvr_pct": 1.2}}}
    base = pnl.unite(u)["paliers"][0]["cpa_maximal_ttc"]
    sans = calcul(dict(u, tva_flux={"tranchee_le": "2026-11-28", "par": "test", "regime": "aucune"}))["paliers"][0]
    assert abs(sans["cm2"] - base) < 1e-9, "régime « aucune » doit égaler pnl.py --unite"
    pire = calcul(u)["paliers"]
    assert abs((base - pire[0]["cm2"]) - 39.99 / 6 * (1 - 0.123)) < 1e-6, "pire cas TVA de vente"
    assert pire[0]["plancher"] > 1.75 and pire[0]["etat"].startswith("ROUGE structurelle") is False
    assert pire[1]["colis_plus_de_150"] and abs(pire[1]["tva_vente"] - 169.0 / 6) < 1e-9 and calcul(u)["fragiles"]
    deux = calcul(dict(u, categories_colis=2))["paliers"]
    assert abs((pire[0]["cm2"] - deux[0]["cm2"]) - 5.0) < 1e-9, "2 catégories sous 150 EUR : 5 EUR de plus"
    assert abs((pire[1]["cm2"] - deux[1]["cm2"]) - TRAITEMENT) < 1e-9, "2 catégories au-delà : 2 EUR de plus"
    o = calcul(dict(u, mode="organique", organique={"heures_semaine": 5, "taux_horaire_vise": 10}))["paliers"][0]
    assert abs(o["ventes_semaine_pour_heures"] - 50 / o["cm2"]) < 1e-9
    assert etat_payant({"cm2": 50, "plancher": 1.8, "roas_equilibre": 2.8, "cpa_max_ht": 90,
                        "cpa_plausible": {"meilleur": 19, "central": 76}}, 3.0) == "ORANGE : au bord du plafond"
    # paramètres du projet : fournisseur UE, assujetti, plafond du propriétaire seul, CPA central > prix
    ue = calcul(dict(u, origine="UE"))["paliers"]
    assert ue[0]["tva_vente"] == 0 and abs(ue[0]["cm2"] - (base + 5.0)) < 1e-9 and not ue[1]["colis_plus_de_150"]
    a = calcul(dict(u, statut_tva="assujetti", taux_tva_vente_pct=20))["paliers"][0]
    assert abs(a["tva_vente"] - 39.99 / 6) < 1e-9 and a["cpa_max_ht"] == a["cm2"]
    bas = calcul(dict(u, roas_plafond=1.5))["paliers"][0]
    assert bas["etat"].startswith("REFUSÉ par le plafond seul") or refuse(bas["etat_plafond_defaut"]), bas
    sans = {k: v for k, v in u.items() if k != "roas_plafond"}
    assert calcul(sans)["plafond"] == pnl.ROAS_PLAFOND_DEFAUT and any("défaut" in f for f in calcul(sans)["fragiles"])
    cher = calcul(dict(u, paliers=[{"nom": "Lampe", "prix": 60.0, "unites": 1,
                                    "plausible": {"cpm": [7, 15], "ctr_lien_pct": [0.8, 1.5], "cvr_pct": [0.3, 1],
                                                  "central": {"cpm": 12, "ctr_lien_pct": 0.9, "cvr_pct": 0.4}}}]))
    assert "alerte" in cher["paliers"][0] and "ALERTE" in md(cher)
    nu = {k: v for k, v in u.items() if k != "marche"}
    assert any(f.startswith("marché non écrit") for f in calcul(nu)["fragiles"]) and any("taux_tva_vente_pct" in f for f in calcul(u)["fragiles"])
    ue = calcul(dict(u, marche="UE", taux_tva_pct=21))
    assert not any(f.startswith("marché") for f in ue["fragiles"]) and ue["paliers"][0]["tva_vente"] != base_tva(u)
    # vocabulaire de pnl.py (importe, local, taxe_en_sus), droits ad valorem, marché hors UE, devise
    assert calcul(dict(u, origine="importe", marche="UE"))["paliers"][0]["cm2"] == calcul(dict(u, marche="UE"))["paliers"][0]["cm2"]
    us = dict(u, pays="US", devise="USD", statut_tva="taxe_en_sus", origine="importe", tva_pub_pct=0,
              droits_pct_valeur=30, droits_colis=0, roas_plafond=2.0, marche="US")
    x = calcul(us)
    ref = pnl.unite(us)["paliers"]
    assert all(abs(a["cm2"] - b["cpa_maximal_ttc"]) < 1e-9 for a, b in zip(x["paliers"], ref)), "US : porte2 = pnl.unite"
    assert x["paliers"][0]["tva_vente"] == 0 and x["tva_tranchee"] and not x["paliers"][1]["colis_plus_de_150"]
    assert "USD" in md(x) and "EUR" not in md(x).replace("(UE)", "") and "Régime douanier" in md(x)
    assert any("hors UE non modélisé" in f for f in x["fragiles"])
    de = calcul(dict(nu, pays="DE", origine="importe", droits_pct_valeur=4))["paliers"]
    assert de[1]["colis_plus_de_150"] and de[0]["tva_vente"] > 0  # pays de l'UE : régime UE sans clé marche
    try:
        calcul(dict(u, origine="Chine"))
        raise AssertionError("origine inconnue acceptée")
    except ValueError:
        pass
    # TEST-85 : libellé « par le plafond seul » réservé au cas où le défaut passe ; frais de pays ; clé inconnue ; mix
    gb = calcul(dict(u, roas_plafond=2.0, paliers=[{"nom": "Solo", "prix": 24.0, "unites": 1}],
                     plausible={"cpm": [9, 15], "ctr_lien_pct": [0.8, 1.2], "cvr_pct": [0.8, 1.5],
                                "central": {"cpm": 12, "ctr_lien_pct": 1, "cvr_pct": 1}}))["paliers"][0]
    assert not gb["etat"].startswith("REFUSÉ par le plafond seul") or passe(gb["etat_plafond_defaut"]), gb
    at = calcul(dict(u, pays="AT"))
    assert at["frais_pays_pct"] == 5.0 and at["paliers"][0]["roas_equilibre"] > calcul(u)["paliers"][0]["roas_equilibre"] * 1.049
    assert calcul(dict(u, pays="AT", canal="google"))["frais_pays_pct"] == 5.0 and calcul(dict(u, pays="DE"))["frais_pays_pct"] == 0
    r0, r5 = pnl.unite(u)["paliers"][0], pnl.unite(dict(u, frais_pays_pct=5))["paliers"][0]
    assert abs(r5["roas_equilibre"] / r0["roas_equilibre"] - 1.05) < 1e-9, "pnl.unite compte frais_pays_pct"
    assert "5 %" in md(at) and calcul(dict(u, frais_pays_pct=2))["frais_pays_pct"] == 2
    try:
        calcul(dict(u, frais_pays=5))
        raise AssertionError("clé inconnue acceptée")
    except ValueError:
        pass
    m = calcul(dict(u, mix_paiement={"carte": {"part_pct": 50, "taux_pct": 1.5, "fixe": 0.25},
                                     "paypal": {"part_pct": 50, "taux_pct": 4.9, "fixe": 0.35}}))["paliers"][0]
    assert m["cm2"] < calcul(u)["paliers"][0]["cm2"] and any("mix_paiement" in f for f in calcul(dict(u, pays="DE"))["fragiles"])
    pt = Path(__file__).resolve().parents[2] / "ecom-ads" / "scripts" / "plan_test.py"
    if pt.exists():  # une seule table de frais Meta dans le pack : celle d'ecom-ads doit rester égale à celle de la base
        assert "FRAIS_PAYS = " + repr(pnl.FRAIS_PAYS_META).replace("'", '"') in " ".join(pt.read_text(encoding="utf-8").split()),             "FRAIS_PAYS d'ecom-ads/plan_test.py diffère de pnl.FRAIS_PAYS_META"
    print("porte2.py --test : OK (paramètres du projet, vocabulaire pnl.py, marché hors UE)")


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        res = calcul(json.load(open(sys.argv[1], encoding="utf-8")))
        print(json.dumps(res, ensure_ascii=False, indent=1) if "--json" in sys.argv else md(res))
