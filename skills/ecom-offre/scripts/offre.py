"""Économie des paliers d'une offre, présélection, roue, seuil de livraison, garanties, plancher d'un ajout,
et juge RPV (ecom-offre).

Usage :
  python offre.py OFFRE.md|paliers.json [--trafic=NOM] [--pire-colis-separes] [--pire-cas-tva] [--json]
  python offre.py --rpv mesures.json [--json]
  python offre.py --test
Entrée des paliers et des mesures : references/couts-par-palier.md §6 et references/juge-rpv.md §6.
Mêmes formules que expert-ecom/scripts/pnl.py (--unite pour le CM2, --pire-cas-tva pour la TVA de vente :
TVA = encaissé x t / (1 + t), cotisations sur l'encaissé moins cette TVA), avec en plus : transport du colis propre
à chaque palier, port facturé, remise moyenne, roue, catégories douanières, bonus, colis, seuil de livraison,
garanties, litiges bancaires, part attendue de chaque palier (CM2 et ROAS d'équilibre du mélange), ROAS cible
(marge_nette_visee_pct), règle « trafic froid », sensibilités (1 point de paiement, +10 % sur achat et transport),
CPA maximal avec réachats mesurés (reachat_60j), écart détectable dans le juge RPV. Aucun appel réseau, aucune dépendance.
Palier « composition » (produit + complément, ex. harnais + laisse, lampe + socle) : même nombre d'unités qu'un autre
palier, avec "achat_supplementaire" (coût du complément, étiqueté) et, s'il change de catégorie douanière,
"categories": 2. Un seul palier SANS achat_supplementaire par quantité.
Paramètres du projet (mêmes noms que pnl.py) : "devise" (affichée partout ; absente = montants sans unité, alerte),
"statut_tva" ("taxe_en_sus" = sales tax ajoutée au prix : ni colonne pire cas TVA ni alerte de TVA du flux),
"origine" ("local" ou "UE" = ni droits ni TVA du flux), "droits_pct_valeur" (droits ad valorem en % de la valeur
d'achat des unités du colis, en plus de droits_par_categorie, qui reste un forfait par catégorie et par colis).
"""
import json
import os
import sys

ETIQUETTES = {"VÉRIFIÉ", "ESTIMÉ", "HYPOTHÈSE", "INCONNU"}
COMMUNS = ["achat_unite", "paiement_pct", "paiement_fixe", "provision_pct", "cotisations_pct",
           "tva_pub_pct", "emballage", "droits_par_categorie"]
SEUIL_FORFAIT = 150.0  # le droit forfaitaire de 3 EUR ne vaut que pour un envoi de 150 EUR ou moins (valeur des biens)
TVA_PIRE_CAS = 20.0  # repli d'exemple SEULEMENT : le taux du marché se lit dans l'entrée (clé tva_pire_cas_pct), jamais un défaut de pays
ZONES_SANS_DROITS = ("UE", "domestique", "meme_zone", "local")  # "local" = vocabulaire de expert-ecom/scripts/pnl.py ("importe" = hors_UE)  # fournisseur dans la zone douanière de vente : ni droits ni TVA du flux
ECART_RPV_PCT = 20.0  # écart minimal de profit par visiteur pour trancher entre deux offres
_DEV = [""]  # devise d'affichage, lue dans l'entrée (clé devise), jamais posée par défaut


def val(v, nom, fragiles):
    """Valeur étiquetée {"valeur", "etiquette", "source"} ou nombre ; HYPOTHÈSE et INCONNU rendent le calcul fragile."""
    if isinstance(v, dict):
        e = v.get("etiquette")
        if e not in ETIQUETTES:
            raise ValueError(f"{nom} : étiquette absente ou inconnue ({e!r})")
        if e in ("HYPOTHÈSE", "INCONNU"):
            fragiles.append(f"{nom} ({e})")
        return float(v["valeur"])
    x = float(v)
    if x != 0:
        fragiles.append(f"{nom} (nombre sans étiquette)")
    return x


def par_trafic(v, trafic, nom, fr):
    """Valeur commune ou propre à une source de trafic : {"code_lea": {...}, "general": 0} ; source absente = 0."""
    if isinstance(v, dict) and "valeur" not in v:
        v = v.get(trafic, 0)
    return val(v, nom, fr)


def ordinaire(p, trafic):
    o = p.get("ordinaire", True)
    if isinstance(o, dict):
        if trafic not in o:
            raise ValueError(f"{p['nom']} : ordinaire ne dit rien du trafic {trafic!r} ({', '.join(o)})")
        return bool(o[trafic])
    return bool(o)


def paliers(e, pire=False, pire_tva=False, trafic="general"):
    fr, alertes = [], []
    manquants = [k for k in COMMUNS if k not in e]
    if manquants:
        raise ValueError("clés communes manquantes : " + ", ".join(manquants))
    c = {k: val(e[k], k, fr) for k in COMMUNS}
    tva_pc = TVA_PIRE_CAS
    cle_tva = "tva_pire_cas_pct" if "tva_pire_cas_pct" in e else "taux_tva_vente_pct"  # même clé que pnl.py
    if cle_tva in e:
        tva_pc = float(e[cle_tva])
    else:
        alertes.append("tva_pire_cas_pct absent : repli d'exemple de 20 % pris, à remplacer par le taux de TVA, GST ou sales tax du marché lu dans le projet")
    seuil = float(e.get("seuil_forfait_douane", SEUIL_FORFAIT))
    dev = e.get("devise")
    _DEV[0] = str(dev or "")
    sus = e.get("statut_tva") == "taxe_en_sus" or float(e.get("tva_pire_cas_pct", 1) or 0) == 0
    if sus and pire_tva:
        alertes.append("taxe de vente en sus du prix ou taux nul : colonne pire cas TVA sans objet, retirée")
        pire_tva = False
    pct_droits = 0.0 if e.get("origine", "hors_UE") in ZONES_SANS_DROITS else float(e.get("droits_pct_valeur", 0)) / 100
    if not dev:
        alertes.append("devise absente : montants lus dans la devise de vente du projet, à écrire (devise)")
    if e.get("origine", "hors_UE") in ZONES_SANS_DROITS:  # fournisseur dans la zone de vente : ni droits ni TVA du flux (parametres-projet.md §2)
        if pire_tva:
            alertes.append("fournisseur UE : colonne pire cas TVA du flux sans objet, retirée")
            pire_tva = False
        if c["droits_par_categorie"]:
            alertes.append("fournisseur UE mais droits_par_categorie non nul : mis à 0")
            c["droits_par_categorie"] = 0.0
    t = c["tva_pub_pct"] / 100
    pp = (c["paiement_pct"] + c["provision_pct"]) / 100
    co = c["cotisations_pct"] / 100
    k = 1 - pp - co
    tva_c = val(e.get("tva_vente_pct", 0), "tva_vente_pct", fr) / 100

    def cm2_de(enc, fixes, tv):
        base = enc / (1 + tv)  # même base que pnl.py : cotisations sur l'encaissé hors TVA de vente
        return enc - (enc - base) - pp * enc - co * base - fixes

    ps = sorted(e["paliers"], key=lambda p: (p["unites"], "achat_supplementaire" in p, p["prix"]))
    vus = [p["unites"] for p in ps if "achat_supplementaire" not in p]
    if len(set(vus)) != len(vus):
        raise ValueError("deux paliers ont le même nombre d'unités : un seul palier par quantité "
                         "(un produit + complément se déclare avec achat_supplementaire)")
    t1 = val(ps[0]["transport_colis"], ps[0]["nom"] + ".transport_colis", [])
    # code créateur, d'influence ou d'affiliation : remise du code + commission versée, propres à la source de trafic
    rc = par_trafic(e.get("remise_code_pct", 0), trafic, "remise_code_pct", fr) / 100
    com = par_trafic(e.get("commission_pct", 0), trafic, "commission_pct", fr) / 100
    if not (0 <= rc < 1 and 0 <= com < 1):
        raise ValueError("remise_code_pct et commission_pct : entre 0 et 100")
    if rc or com:
        alertes.append(f"code créateur sur le trafic {trafic!r} : remise {100 * rc:.0f} % + commission {100 * com:.0f} %, "
                       "compte comme une mécanique (deux au plus, construire-offre.md §4 et §6)")
    out = []
    for p in ps:
        n, nom = p["unites"], p["nom"]
        cat = p.get("categories", 1)
        colis = n if pire else p.get("colis", 1)
        transport = t1 * n if pire else val(p["transport_colis"], nom + ".transport_colis", fr)
        port = val(p.get("port_facture", 0), nom + ".port_facture", fr)
        bonus = val(p.get("bonus_cout", 0), nom + ".bonus_cout", fr)
        compo = "achat_supplementaire" in p
        supp = val(p["achat_supplementaire"], nom + ".achat_supplementaire", fr) if compo else 0.0
        remise = val(p.get("remise_moyenne", 0), nom + ".remise_moyenne", fr) \
            + p["prix"] * val(p.get("remise_moyenne_pct", 0), nom + ".remise_moyenne_pct", fr) / 100 \
            + p["prix"] * rc
        encaisse = p["prix"] - remise + port
        droits = c["droits_par_categorie"] * cat * colis + pct_droits * (c["achat_unite"] * n + supp)
        douane = val(p["valeur_douane"], nom + ".valeur_douane", fr) if "valeur_douane" in p else c["achat_unite"] * n + supp
        if douane / colis > seuil:
            alertes.append(f"{nom} : valeur en douane de plus de {seuil:g} {dev or "devise ?"} par colis, forfait ou franchise du marché non applicable, droits réels INCONNU (devis dédouané)")
        fixes = c["achat_unite"] * n + supp + transport + droits + c["paiement_fixe"] + c["emballage"] + bonus
        x = {"palier": nom, "unites": n, "prix": p["prix"], "composition": compo, "achat_supplementaire": supp, "remise": remise, "encaisse": encaisse,
             "prix_par_unite": p["prix"] / n, "couts_fixes": fixes, "droits": droits, "transport": transport,
             "bonus": bonus, "port": port, "ordinaire": ordinaire(p, trafic),
             "cm2": cm2_de(encaisse, fixes, tva_c), "roue": 0.0, "roue_pire": 0.0, "garanties": {},
             "sensibilite_paiement_1pt": encaisse / 100,  # 1 point de frais de paiement en plus = CM2 en moins
             "sensibilite_couts_10pct": 0.1 * (c["achat_unite"] * n + transport)}  # devis ou change : +10 % sur achat et transport
        if "ordinaire" in p and not p.get("ordinaire_pourquoi"):
            alertes.append(f"{nom} : drapeau ordinaire posé sans ordinaire_pourquoi (grille de construire-offre.md §4 bis)")
        if pire_tva:
            x["cm2_pire_tva"] = cm2_de(encaisse, fixes, tva_pc / 100)
        if "part" in p:
            x["part"] = val(p["part"], nom + ".part", fr)
        x["_enc"], x["_fixes"] = encaisse, fixes
        out.append(x)
        if cat > 1:
            alertes.append(f"{nom} : {cat} catégories douanières, {eur(c['droits_par_categorie'] * (cat - 1))} de droits en plus par colis")
        if colis > 1 and not pire:
            alertes.append(f"{nom} : {colis} colis pour une commande, droits et port multipliés")
    # cohérence entre paliers
    simples = [x for x in out if not x["composition"]]
    for x in out:
        if x["composition"]:
            ref = next((y for y in simples if y["unites"] == x["unites"]), None)
            if ref and x["cm2"] <= ref["cm2"]:
                alertes.append(f"{x['palier']} : le complément ne rapporte rien de plus que {ref['palier']} "
                               f"(CM2 {eur(x['cm2'])} contre {eur(ref['cm2'])}) ; vendre le complément seul après paiement")
    for a, b in zip(simples, simples[1:]):
        if b["prix_par_unite"] >= a["prix_par_unite"]:
            alertes.append(f"{b['palier']} : le prix par unité ne baisse pas face à {a['palier']}")
        if b["prix"] <= a["prix"]:
            alertes.append(f"{a['palier']} coûte autant ou plus que {b['palier']} avec moins d'unités : palier incohérent")
        if not pire and a["unites"] == 1 and abs(b["transport"] - a["transport"] * b["unites"]) < 0.005:
            alertes.append(f"{b['palier']} : transport = {b['unites']} x celui d'une unité ; devis du colis commun à demander")
    # roue de gains : coût moyen par commande et gains qui cassent l'échelle des paliers
    roue = e.get("roue")
    if roue:
        part_r = val(roue.get("part_commandes", 1), "roue.part_commandes", fr)
        par_n = {x["unites"]: x for x in simples}
        for g in roue["gains"]:
            q = val(g["proba"], "roue." + g["nom"] + ".proba", fr)
            if not 0 <= q <= 1:
                raise ValueError(f"roue {g['nom']} : proba entre 0 et 1 ({q})")
            casse = []
            for x in out:
                if g.get("paliers") and x["palier"] not in g["paliers"]:  # gain non cumulable avec les lots
                    continue
                if "pct" in g:
                    d = x["prix"] * g["pct"] / 100
                    drop = x["cm2"] - cm2_de(x["_enc"] - d, x["_fixes"], tva_c)
                    n_ap, prix_ap = x["unites"], x["prix"] - d
                elif "unites" in g:  # n unités à un prix fixé : ne joue que sur le palier de même quantité
                    # shortcut: le client qui change de palier pour profiter du gain n'est pas modélisé
                    if g["unites"] != x["unites"]:
                        continue
                    drop = max(0.0, x["cm2"] - cm2_de(x["_enc"] - (x["prix"] - g["prix"]), x["_fixes"], tva_c))
                    n_ap, prix_ap = g["unites"], g["prix"]
                else:  # une unité offerte en plus
                    drop = c["achat_unite"] + ((t1 + c["droits_par_categorie"]) if g.get("colis_separe") else 0)
                    n_ap, prix_ap = x["unites"] + 1, x["prix"]
                x["roue"] += part_r * q * drop
                x["roue_pire"] += q * drop  # roue utilisée par 100 % des commandes
                ref = par_n.get(n_ap)
                if "pct" in g:  # remise uniforme : elle casse l'échelle si l'unité passe sous le palier suivant
                    nxt = next((y for y in simples if y["unites"] > x["unites"]), None)
                    if nxt and prix_ap / n_ap < nxt["prix_par_unite"] - 0.005:
                        casse.append(f"{x['palier']} à {eur(prix_ap / n_ap)} l'unité, sous {nxt['palier']}")
                elif ref and prix_ap < ref["prix"] - 0.005:
                    casse.append(f"{n_ap} pour {eur(prix_ap)} au lieu de {ref['palier']} {eur(ref['prix'])}")
                elif not ref:
                    dessous = [y for y in simples if y["unites"] < n_ap]
                    if dessous and prix_ap / n_ap < dessous[-1]["prix_par_unite"] - 0.005:
                        casse.append(f"{n_ap} pour {eur(prix_ap)}, sous le prix par unité de {dessous[-1]['palier']}")
            if casse:
                alertes.append(f"roue « {g['nom']} » : rend un palier moins cher que l'affiché ({' ; '.join(casse)})")
        for x in out:
            x["cm2"] -= x["roue"]
            if pire_tva:
                x["cm2_pire_tva"] -= x["roue"]  # shortcut: coût de roue calculé au taux central, écart de quelques centimes
    # garanties et renversements du risque : coût attendu par commande ; seules les actives entrent dans le CM2
    for g in e.get("garanties", []):
        q = val(g["taux_pct"], "garantie." + g["nom"] + ".taux_pct", fr) / 100
        ce = val(g.get("cout_eur", 0), "garantie." + g["nom"] + ".cout_eur", fr)
        cp = val(g.get("cout_pct_encaisse", 0), "garantie." + g["nom"] + ".cout_pct_encaisse", fr) / 100
        for x in out:
            cout = q * (ce + cp * x["encaisse"])
            x["garanties"][g["nom"]] = cout
            if g.get("active"):
                x["cm2"] -= cout
                if pire_tva:
                    x["cm2_pire_tva"] -= cout
    # litiges bancaires : frais par contestation + part de l'encaissé perdue (pire cas : contestation perdue, produit perdu)
    lt = e.get("litiges")
    if lt:
        q = val(lt["taux_pct"], "litiges.taux_pct", fr) / 100
        fl = val(lt["frais"], "litiges.frais", fr)
        pe = val(lt.get("perte_pct_encaisse", 100), "litiges.perte_pct_encaisse", fr) / 100
        for x in out:
            x["litiges"] = q * (fl + pe * x["encaisse"])
            x["cm2"] -= x["litiges"]
            if pire_tva:
                x["cm2_pire_tva"] -= x["litiges"]
    if com:
        for x in out:
            # shortcut: commission sur les articles après remise, hors port (cas courant des applis d'affiliation) ; lire le contrat du créateur
            x["commission"] = com * (x["encaisse"] - x["port"])
            x["cm2"] -= x["commission"]
            if pire_tva:
                x["cm2_pire_tva"] -= x["commission"]
    for x in out:
        x["cout_code"] = x["prix"] * rc + x.get("commission", 0.0)
    # deux colonnes de roue : part d'utilisation attendue (CM2) et roue à 100 % des commandes (pire cas)
    if roue and part_r < 1:
        for x in out:
            x["cm2_roue_100"] = x["cm2"] - (x["roue_pire"] - x["roue"])
    # ROAS cible : pub HT qui laisse encore marge_nette_visee_pct de l'encaissé après pub (avant frais fixes)
    mn = val(e["marge_nette_visee_pct"], "marge_nette_visee_pct", fr) / 100 if e.get("marge_nette_visee_pct") is not None else None

    def roas_cible(enc, cm2):
        return enc * (1 + t) / (cm2 - mn * enc) if mn is not None and cm2 - mn * enc > 0 else None
    for x in out:
        x["cpa_max_ht"] = x["cm2"] / (1 + t)
        x["roas_equilibre"] = x["encaisse"] * (1 + t) / x["cm2"] if x["cm2"] > 0 else None
        # ROAS où la perte égale 20 % de la dépense de pub : 0,8 x l'équilibre (seuil de coupe d'une formation, ESTIMÉ)
        x["roas_perte_20"] = 0.8 * x["roas_equilibre"] if x["roas_equilibre"] else None
        if mn is not None:
            x["roas_cible"] = roas_cible(x["encaisse"], x["cm2"])
        if pire_tva:
            x["cpa_max_ht_pire_tva"] = x["cm2_pire_tva"] / (1 + t)
    # plancher d'une unité ajoutée (après paiement, même colis, même catégorie)
    marge_visee = float(e.get("marge_ajout_visee", 2.5))
    fixe_ajout = val(e.get("paiement_fixe_ajout", 0), "paiement_fixe_ajout", fr)
    for a, b in zip(simples, simples[1:]):
        if b["unites"] == a["unites"] + 1:
            delta = c["achat_unite"] + (b["transport"] - a["transport"]) + (b["droits"] - a["droits"]) + fixe_ajout
            a["plancher_ajout"] = (delta + marge_visee) / k
    r = {"paliers": out, "trafic": trafic, "plancher_roas": (1 + t) / k, "alertes": alertes, "fragiles": fr,
         "pire_colis_separes": pire, "pire_cas_tva": pire_tva, "marge_ajout_visee": marge_visee}
    if e.get("roas_plafond") is not None:
        R = val(e["roas_plafond"], "roas_plafond", fr)
        r["plafond"] = R
        for x in out:
            x["tient_plafond"] = bool(x["roas_equilibre"] and x["roas_equilibre"] <= R)
    # règle « trafic froid » : un palier sous le meilleur CPA plausible n'est jamais présélectionné sur pub froide
    m = val(e["cpa_meilleur_cas_ht"], "cpa_meilleur_cas_ht", fr) if e.get("cpa_meilleur_cas_ht") is not None else None
    for x in out:
        x["froid_perdant"] = m is not None and x["cpa_max_ht"] < m
        if x["froid_perdant"] and x["ordinaire"]:
            alertes.append(f"{x['palier']} : CPA maximal HT {eur(x['cpa_max_ht'])} sous le meilleur cas plausible {eur(m)}, pub froide perdante")
        if m is not None and x["ordinaire"] and not x["froid_perdant"]                 and (x["cm2"] - x["sensibilite_couts_10pct"]) / (1 + t) < m:
            alertes.append(f"{x['palier']} : passe sous le meilleur CPA plausible si achat et transport montent de 10 % (devis, change, fret)")
    # réachats : CPA maximal relevé seulement si le réachat à 60 jours est mesuré sur 30 clients ou plus
    ra = e.get("reachat_60j")
    if ra:
        nc = int(ra.get("clients", 0))
        if nc >= 30:
            cr = val(ra["cm2_par_client"], "reachat_60j.cm2_par_client", fr)
            r["reachat_60j"] = {"clients": nc, "cm2_par_client": cr}
            for x in out:
                x["cpa_max_ht_avec_reachat"] = (x["cm2"] + cr) / (1 + t)
        else:
            alertes.append(f"réachat à 60 jours mesuré sur {nc} clients (moins de 30) : CPA maximal sur la première commande seule")
    ords = [x for x in out if x["ordinaire"] and x["cm2"] > 0]
    meilleur = max(ords, key=lambda x: x["cm2"]) if ords else None
    cands = [x for x in ords if not x["froid_perdant"]]
    pre = max(cands, key=lambda x: x["cm2"]) if cands else None
    r["meilleure_cm2_ordinaire"] = meilleur["palier"] if meilleur else None
    r["preselection"] = pre["palier"] if pre else None
    r["pub_froide_perdante"] = bool(ords) and not cands
    if not ords:
        alertes.append("aucun palier ordinaire ne laisse de marge : l'offre ne paie aucune pub")
    elif r["pub_froide_perdante"]:
        alertes.append(f"PUB FROIDE PERDANTE sur le trafic {trafic!r} : aucun palier ordinaire au-dessus du meilleur CPA plausible ; "
                       "refaire l'offre, réserver la pub à un trafic qui mène à un plus gros lot, ou organique seulement")
    # sensibilité du verdict à ±0,5 point de conversion du meilleur cas (CPA = CPM / (1000 x CTR x conversion))
    cv = val(e["conversion_meilleur_cas_pct"], "conversion_meilleur_cas_pct", fr) if e.get("conversion_meilleur_cas_pct") is not None else None
    if m is not None and cv:
        sens = []
        for dc in (-0.5, 0.5):
            if cv + dc <= 0:
                continue
            m2 = m * cv / (cv + dc)
            c2 = [x for x in ords if x["cpa_max_ht"] >= m2]
            p2 = max(c2, key=lambda x: x["cm2"])["palier"] if c2 else None
            sens.append({"conversion_pct": cv + dc, "cpa_meilleur_ht": m2, "preselection": p2,
                         "pub_froide_perdante": bool(ords) and not c2})
        r["sensibilite_conversion"] = sens
        if any(s["preselection"] != r["preselection"] for s in sens):
            alertes.append("verdict sensible à ±0,5 point de conversion du meilleur cas : présélection ou « pub froide perdante » "
                           "change (écrire les deux en tête d'OFFRE.md)")
    elif m is not None:
        alertes.append("conversion_meilleur_cas_pct absente : sensibilité du verdict à ±0,5 point de conversion non calculée")
    if pire_tva and m is not None:
        for x in out:
            if x["ordinaire"] and not x["froid_perdant"] and x["cpa_max_ht_pire_tva"] < m:
                alertes.append(f"{x['palier']} : pub froide perdante si la TVA de vente est due (CPA max HT pire cas TVA {eur(x['cpa_max_ht_pire_tva'])})")
    if e.get("tva_import_tranchee") in (None, "") and e.get("origine", "hors_UE") not in ZONES_SANS_DROITS and not sus:
        alertes.append("TVA du flux d'import à trancher (statut fiscal et marché du projet ; non_applicable si aucun import taxé) : colonne pire cas TVA obligatoire dans OFFRE.md §3"
                       + ("" if pire_tva else ", relancer avec --pire-cas-tva"))
    # baisse de conversion tolérée en poussant le palier de plus forte CM2 au lieu d'un autre
    if meilleur:
        r["baisse_conversion_toleree"] = {x["palier"]: 1 - x["cm2"] / meilleur["cm2"]
                                          for x in ords if x is not meilleur}
    # CM2 pondérée par la part attendue de chaque palier
    avec_part = [x for x in out if "part" in x]
    if avec_part:
        s = sum(x["part"] for x in avec_part)
        r["cm2_ponderee"] = sum(x["part"] * x["cm2"] for x in avec_part) / s if s else None
        if s:  # ROAS d'équilibre du mix de paliers, jamais celui du seul palier 1
            enc_p = sum(x["part"] * x["encaisse"] for x in avec_part) / s
            r["encaisse_pondere"] = enc_p
            r["roas_equilibre_pondere"] = enc_p * (1 + t) / r["cm2_ponderee"] if r["cm2_ponderee"] > 0 else None
            r["roas_perte_20_pondere"] = 0.8 * r["roas_equilibre_pondere"] if r["roas_equilibre_pondere"] else None
            if mn is not None:
                r["roas_cible_pondere"] = roas_cible(enc_p, r["cm2_ponderee"])
        if abs(s - 1) > 0.01:
            alertes.append(f"parts des paliers : somme {s:.2f}, ramenée à 1")
    # profit par vente au CPA central (pub TVA comprise)
    if e.get("cpa_central_ht") is not None:
        cc = val(e["cpa_central_ht"], "cpa_central_ht", fr)
        r["cpa_central_ht"] = cc
        for x in out:
            x["profit_cpa_central"] = x["cm2"] - cc * (1 + t)
        if r.get("cm2_ponderee") is not None:
            r["profit_pondere_cpa_central"] = r["cm2_ponderee"] - cc * (1 + t)
    # fourchette : profit au meilleur CPA plausible (haut de la fourchette ; le central n'est qu'une lecture prudente)
    if m is not None:
        r["cpa_meilleur_cas_ht"] = m
        for x in out:
            x["profit_cpa_meilleur"] = x["cm2"] - m * (1 + t)
        if r.get("cm2_ponderee") is not None:
            r["profit_pondere_cpa_meilleur"] = r["cm2_ponderee"] - m * (1 + t)
    # plafond du coût d'un ajout au panier = un cinquième du panier moyen (repère d'une formation, ESTIMÉ) : mix si parts, sinon présélection
    base_aov = r.get("encaisse_pondere") or (pre["encaisse"] if pre else None)
    r["cout_ajout_panier_max"] = 0.2 * base_aov if base_aov else None
    # seuil de livraison offerte : CM2 du panier qui l'atteint juste
    sl = e.get("seuil_livraison")
    if sl:
        s = val(sl["montant"], "seuil_livraison.montant", fr)
        atteint = [x for x in out if x["prix"] - x["remise"] >= s - 0.005]
        juste = min(atteint, key=lambda x: x["prix"]) if atteint else None
        r["seuil"] = {"montant": s, "panier": juste["palier"] if juste else None,
                      "cm2": juste["cm2"] if juste else None, "cpa_max_ht": juste["cpa_max_ht"] if juste else None}
        for x in out:
            if x in atteint and x["port"] > 0:
                alertes.append(f"{x['palier']} : port facturé alors que le palier atteint le seuil de livraison offerte")
            if x not in atteint and x["port"] == 0:
                alertes.append(f"{x['palier']} : sous le seuil de livraison offerte mais sans port facturé")
        if len(out) > 1 and not (out[0]["prix"] < s <= out[1]["prix"] + 0.005):
            alertes.append("seuil de livraison hors de la plage palier 1 < seuil <= palier 2 (règle de garantie-livraison.md §4)")
        if juste and m is not None and juste["cpa_max_ht"] < m:
            alertes.append(f"seuil de livraison : le panier qui l'atteint juste ({juste['palier']}) ne paie pas le meilleur CPA plausible")
    for x in out:
        del x["_enc"], x["_fixes"]
    return r


def rpv(e):
    _DEV[0] = str(e.get("devise", ""))
    mini = int(e.get("min_commandes", 30))
    ecart_min = float(e.get("ecart_min_pct", ECART_RPV_PCT))
    # offre écrite dans la créa : CTR et CPC changent, on juge au profit après pub pour 1 000 impressions
    pub_mode, t = bool(e.get("offre_dans_la_pub")), float(e.get("tva_pub_pct", 20)) / 100
    cle = "profit_1000_impressions" if pub_mode else "profit_par_visiteur"
    out = []
    for o in e["offres"]:
        s, n, ca = float(o["sessions"]), float(o["commandes"]), float(o["ca"])
        cm2 = float(o["cm2_total"]) if "cm2_total" in o else float(o["cm2_par_commande"]) * n
        cm2 -= float(o.get("remboursements", 0))  # CM2 perdu sur les retours réels (pire cas : produit perdu)
        x = {"offre": o["nom"], "sessions": s, "commandes": n, "conversion_pct": 100 * n / s if s else 0,
             "aov": ca / n if n else 0, "rpv": ca / s if s else 0, "profit_par_visiteur": cm2 / s if s else 0}
        if pub_mode:
            if "pub_ht" not in o or not o.get("impressions"):
                raise ValueError(f"{o['nom']} : offre_dans_la_pub exige pub_ht et impressions par offre")
            pub, imp = float(o["pub_ht"]) * (1 + t), float(o["impressions"])
            x.update(impressions=imp, profit_apres_pub=cm2 - pub, profit_1000_impressions=1000 * (cm2 - pub) / imp,
                     profit_par_euro_pub=(cm2 - pub) / pub if pub else None)
        out.append(x)
    tri = sorted(out, key=lambda o: o[cle], reverse=True)
    g, d = tri[0], tri[1] if len(tri) > 1 else None
    ecart = 100 * (g[cle] - d[cle]) / abs(d[cle]) if d and d[cle] else None
    faible = [o["offre"] for o in out if o["commandes"] < mini]
    # écart relatif détectable (risque 5 %, puissance 80 %, n = 16 p(1-p) / d², même formule que pnl.py --ecart)
    # shortcut: calculé sur la conversion (par session, ou par impression si l'offre est dans la pub), pas sur la variance du profit
    unite = "impressions" if pub_mode else "sessions"
    ss, nn = sum(o[unite] for o in out), sum(o["commandes"] for o in out)
    p, nmin = (nn / ss if ss else 0), min(o[unite] for o in out)
    detect = 100 * (16 * p * (1 - p) / nmin) ** 0.5 / p if 0 < p < 1 and nmin > 0 else None
    if faible:
        verdict = "INDICATION (échantillon trop petit : " + ", ".join(faible) + ")"
    elif d and (ecart is None or ecart < ecart_min):
        verdict = f"ÉGALITÉ (écart sous {ecart_min:.0f} %) : garder la plus simple"
    elif d and detect is not None and ecart < detect:
        verdict = f"INDICATION (écart sous l'écart détectable de {detect:.0f} % avec ce trafic)"
    else:
        verdict = "TRANCHÉ"
    return {"offres": out, "gagnant": g["offre"], "ecart_pct": ecart, "min_commandes": mini, "juge": cle,
            "ecart_min_pct": ecart_min, "ecart_detectable_pct": detect, "verdict": verdict}


def eur(x):
    return "-" if x is None else f"{x:,.2f} {_DEV[0]}".replace(",", " ").replace(".", ",").rstrip()


def pct(x):
    return f"{100 * x:.0f} %"


def md(r):
    titre = "# Économie des paliers (trafic : " + r["trafic"] + ")" + (" - pire cas : un colis par unité" if r["pire_colis_separes"] else "")
    tv = r["pire_cas_tva"]
    pc = any("profit_cpa_central" in p for p in r["paliers"])
    pm = any("profit_cpa_meilleur" in p for p in r["paliers"])
    r100 = any("cm2_roue_100" in p for p in r["paliers"])
    tete = ["Palier", "Encaissé", "Prix par unité", "Coûts fixes", "Roue", "CM2 = CPA max TTC", "CPA max HT",
            "ROAS d'équilibre (encaissé / pub HT)"]
    tete += ["CM2 roue à 100 %"] if r100 else []
    tete += ["CM2 pire cas TVA", "CPA max HT pire cas TVA"] if tv else []
    tete += ["Profit au meilleur CPA plausible"] if pm else []
    tete += ["Profit au CPA central (lecture prudente)"] if pc else []
    tete += ["Plancher d'un ajout"]
    o = [titre, "", "| " + " | ".join(tete) + " |", "|" + "---|" * len(tete)]
    for p in r["paliers"]:
        roas = f"{p['roas_equilibre']:.2f}".replace(".", ",") if p["roas_equilibre"] else "aucun"
        if "tient_plafond" in p:
            roas += " (tient)" if p["tient_plafond"] else " (dépasse le plafond)"
        nom = p["palier"] + ("" if p["ordinaire"] else " (non ordinaire)") + (" (froid perdant)" if p["froid_perdant"] else "")
        lig = [nom, eur(p["encaisse"]), eur(p["prix_par_unite"]), eur(p["couts_fixes"]), eur(p["roue"]),
               eur(p["cm2"]), eur(p["cpa_max_ht"]), roas]
        lig += [eur(p.get("cm2_roue_100"))] if r100 else []
        lig += [eur(p["cm2_pire_tva"]), eur(p["cpa_max_ht_pire_tva"])] if tv else []
        lig += [eur(p.get("profit_cpa_meilleur"))] if pm else []
        lig += [eur(p.get("profit_cpa_central"))] if pc else []
        lig += [eur(p.get("plancher_ajout"))]
        o.append("| " + " | ".join(lig) + " |")
    o += ["", f"Présélection (plus forte CM2 parmi les paliers ordinaires au-dessus du meilleur CPA plausible) : "
              f"{r['preselection'] or 'aucune'}" + (" : PUB FROIDE PERDANTE sur ce trafic." if r["pub_froide_perdante"] else ".")]
    if r["meilleure_cm2_ordinaire"] and r["meilleure_cm2_ordinaire"] != r["preselection"]:
        o.append(f"Plus forte CM2 ordinaire, hors règle du trafic froid : {r['meilleure_cm2_ordinaire']}.")
    for nom, b in r.get("baisse_conversion_toleree", {}).items():
        o.append(f"Pousser {r['meilleure_cm2_ordinaire']} plutôt que {nom} tient tant que la conversion baisse de moins de {pct(b)}.")
    if r.get("cm2_ponderee") is not None:
        o.append(f"CM2 pondérée par la part attendue des paliers : {eur(r['cm2_ponderee'])}"
                 + (f" ; profit par commande au meilleur CPA plausible : {eur(r['profit_pondere_cpa_meilleur'])}" if "profit_pondere_cpa_meilleur" in r else "")
                 + (f" ; au CPA central : {eur(r['profit_pondere_cpa_central'])}." if "profit_pondere_cpa_central" in r else "."))
    if pc:
        o.append("CPA central = repère générique prudent d'expert-ecom (boutique neuve, sans avis), pas un pronostic pour ce produit : "
                 "écrire une fourchette, jamais « perd X par vente » comme un constat.")
    o.append("ROAS d'équilibre = encaissé client / pub HT, même base que le ROAS du gestionnaire de pubs (dépense hors taxe).")
    if any("litiges" in p for p in r["paliers"]):
        o.append("Litiges bancaires, coût attendu déduit du CM2 : " + " ; ".join(f"{p['palier']} {eur(p['litiges'])}" for p in r["paliers"]) + ".")
    if "reachat_60j" in r:
        o.append(f"CPA max HT avec les réachats à 60 jours ({r['reachat_60j']['clients']} clients mesurés) : "
                 + " ; ".join(f"{p['palier']} {eur(p['cpa_max_ht_avec_reachat'])}" for p in r["paliers"]) + ".")
    o.append("+10 % sur achat et transport (devis, change, fret) retire au CM2 : "
             + " ; ".join(f"{p['palier']} {eur(p['sensibilite_couts_10pct'])}" for p in r["paliers"]) + ".")
    o.append("1 point de frais de paiement en plus retire au CM2 : "
             + " ; ".join(f"{p['palier']} {eur(p['sensibilite_paiement_1pt'])}" for p in r["paliers"]) + ".")
    f2 = lambda v: "aucun" if v is None else f"{v:.2f}".replace(".", ",")
    if any(p.get("cout_code") for p in r["paliers"]):
        o.append("Code créateur (remise + commission) par commande : "
                 + " ; ".join(f"{p['palier']} {eur(p['cout_code'])}" for p in r["paliers"]) + ".")
    if "roas_equilibre_pondere" in r:
        o.append(f"ROAS d'équilibre du mix de paliers : {f2(r['roas_equilibre_pondere'])}"
                 + (f" ; ROAS cible du mix : {f2(r['roas_cible_pondere'])}" if "roas_cible_pondere" in r else "")
                 + f" ; ROAS à 20 % de perte sur la pub : {f2(r['roas_perte_20_pondere'])}"
                 + " (à recalculer à chaque changement d'offre et toutes les 2 semaines sur les parts réelles ; "
                   "ce n'est pas le ROAS global de la boutique, MER).")
    o.append("ROAS à 20 % de perte sur la pub (0,8 x l'équilibre, seuil de coupe d'une formation, ESTIMÉ) : "
             + " ; ".join(f"{p['palier']} {f2(p['roas_perte_20'])}" for p in r["paliers"]) + ".")
    if r.get("cout_ajout_panier_max"):
        o.append(f"Plafond du coût d'un ajout au panier (un cinquième du panier moyen, repère d'une formation, ESTIMÉ) : {eur(r['cout_ajout_panier_max'])}.")
    for s in r.get("sensibilite_conversion", []):
        o.append(f"Conversion du meilleur cas à {s['conversion_pct']:.1f} % : CPA {eur(s['cpa_meilleur_ht'])}, présélection "
                 f"{s['preselection'] or 'aucune'}".replace(".", ",", 1) + (" (pub froide perdante)." if s["pub_froide_perdante"] else "."))
    if any("roas_cible" in p for p in r["paliers"]):
        o.append("ROAS cible par palier (marge visée après pub, avant frais fixes) : "
                 + " ; ".join(f"{p['palier']} {f2(p['roas_cible'])}" for p in r["paliers"]) + ".")
    if "seuil" in r:
        s = r["seuil"]
        o.append(f"Seuil de livraison offerte {eur(s['montant'])} : panier qui l'atteint juste = {s['panier'] or 'aucun'}, "
                 f"CM2 {eur(s['cm2'])}, CPA max HT {eur(s['cpa_max_ht'])}.")
    gars = sorted({g for p in r["paliers"] for g in p["garanties"]})
    for g in gars:
        o.append(f"Garantie « {g} », coût attendu par commande : " + " ; ".join(
            f"{p['palier']} {eur(p['garanties'][g])}" for p in r["paliers"]) + ".")
    o += [f"Plancher du ROAS d'équilibre : {r['plancher_roas']:.2f}".replace(".", ",") + ".",
          f"Plancher d'un ajout = (achat + écart de transport et de droits + part fixe du paiement + {eur(r['marge_ajout_visee'])} de marge visée) / k."]
    o += [f"- Alerte : {a}" for a in r["alertes"]] + [f"- Entrée fragile : {f}" for f in r["fragiles"]]
    return "\n".join(o)


def md_rpv(r):
    o = ["# Juge des offres (revenu et profit par visiteur)", "",
         "| Offre | Sessions | Commandes | Conversion | Panier moyen | RPV | Profit par visiteur |", "|---|---|---|---|---|---|---|"]
    for x in r["offres"]:
        o.append(f"| {x['offre']} | {x['sessions']:.0f} | {x['commandes']:.0f} | {x['conversion_pct']:.2f} % | "
                 f"{eur(x['aov'])} | {eur(x['rpv'])} | {eur(x['profit_par_visiteur'])} |")
    ec = "" if r["ecart_pct"] is None else f", écart {r['ecart_pct']:.0f} %"
    dt = "" if r["ecart_detectable_pct"] is None else f", écart détectable {r['ecart_detectable_pct']:.0f} %"
    if r["juge"] == "profit_1000_impressions":
        o += [""] + [f"- {x['offre']} : profit après pub {eur(x['profit_apres_pub'])}, pour 1 000 impressions "
                     f"{eur(x['profit_1000_impressions'])}" for x in r["offres"]]
    juge = "profit après pub pour 1 000 impressions (offre écrite dans la pub)" if r["juge"] == "profit_1000_impressions" else "profit par visiteur"
    o += ["", f"Meilleur {juge} : {r['gagnant']}{ec}. Verdict : {r['verdict']} "
              f"(seuils : {r['min_commandes']} commandes par offre, {r['ecart_min_pct']:.0f} % d'écart{dt})."]
    return "\n".join(o)


def test():
    n = [0]

    def ok(cond, msg):
        n[0] += 1
        assert cond, msg

    def refus(f, msg):
        try:
            f()
        except ValueError:
            n[0] += 1
            return
        raise AssertionError(msg)

    V = lambda x, et="VÉRIFIÉ": {"valeur": x, "etiquette": et, "source": "t"}
    e = {"achat_unite": V(2.83), "paiement_pct": 1.5, "paiement_fixe": 0.25,
         "provision_pct": 5, "cotisations_pct": 12.3, "tva_pub_pct": 20, "emballage": 0, "droits_par_categorie": 5,
         "tva_import_tranchee": "test",
         "paliers": [{"nom": "Solo", "prix": 24.99, "unites": 1, "transport_colis": 3},
                     {"nom": "Duo", "prix": 39.99, "unites": 2, "transport_colis": 3},
                     {"nom": "Bande", "prix": 59.99, "unites": 4, "transport_colis": 3}]}
    r = paliers(e)
    s, d, b = r["paliers"]
    # 1. mêmes valeurs que expert-ecom/scripts/pnl.py --unite sur la même entrée (cas d'une boutique d'exemple)
    ok(abs(s["cm2"] - 9.21) < 0.01 and abs(d["cm2"] - 18.56) < 0.01 and abs(b["cm2"] - 29.14) < 0.01, "CM2 pnl --unite")
    ok(abs(s["roas_equilibre"] - 3.26) < 0.01 and abs(d["cpa_max_ht"] - 15.47) < 0.01, "ROAS et CPA HT")
    ok(abs(r["plancher_roas"] - 1.48) < 0.01, "plancher ROAS")
    ok(r["preselection"] == "Bande", "présélection à la plus forte CM2")
    # 2. palier non ordinaire jamais présélectionné ; ordinaire par source de trafic
    e["paliers"][2]["ordinaire"] = {"general": False, "pub_bande": True}
    ok(paliers(e)["preselection"] == "Duo" and paliers(e, trafic="pub_bande")["preselection"] == "Bande", "ordinaire par trafic")
    ok(any("ordinaire_pourquoi" in a for a in paliers(e)["alertes"]), "drapeau sans raison signalé")
    e["paliers"][2]["ordinaire_pourquoi"] = "test"
    ok(not any("ordinaire_pourquoi" in a for a in paliers(e)["alertes"]), "drapeau avec raison accepté")
    refus(lambda: paliers(e, trafic="inconnu"), "trafic absent accepté")
    e["paliers"][2]["ordinaire"] = True
    # 3. règle trafic froid : sous le meilleur CPA plausible, jamais présélectionné
    e["cpa_meilleur_cas_ht"] = V(18.67, "ESTIMÉ")
    rf = paliers(e)
    ok(rf["preselection"] == "Bande" and rf["paliers"][1]["froid_perdant"], "froid : Duo écarté")
    ok(abs(rf["paliers"][2]["profit_cpa_meilleur"] - (29.14 - 18.67 * 1.2)) < 0.01, "profit au meilleur CPA plausible")
    ok(abs(rf["paliers"][1]["sensibilite_paiement_1pt"] - 0.3999) < 1e-6, "sensibilité d'un point de paiement")
    ok(not any("ordinaire_pourquoi" in a for a in rf["alertes"]), "drapeau avec raison : aucune alerte")
    e["paliers"][2]["ordinaire"] = False
    rf = paliers(e)
    ok(rf["preselection"] is None and rf["pub_froide_perdante"] and rf["meilleure_cm2_ordinaire"] == "Duo", "pub froide perdante")
    e["paliers"][2]["ordinaire"] = True
    del e["cpa_meilleur_cas_ht"]
    # 4. port facturé et remise moyenne
    e["paliers"][0]["port_facture"] = V(1.98)
    ok(abs(paliers(e)["paliers"][0]["encaisse"] - 26.97) < 0.001, "port facturé dans l'encaissé")
    e["paliers"][0]["remise_moyenne_pct"] = V(10, "HYPOTHÈSE")
    ok(abs(paliers(e)["paliers"][0]["encaisse"] - (26.97 - 2.499)) < 0.001, "remise moyenne")
    del e["paliers"][0]["remise_moyenne_pct"]
    # 5. pire cas TVA : mêmes valeurs que pnl.py --pire-cas-tva (Solo 24,99 + 1,98 de port, transport 3, droits 5)
    e["paliers"][0]["transport_colis"] = V(3)
    rt = paliers(e, pire_tva=True)
    ok(abs(rt["paliers"][0]["cm2"] - 10.8196) < 0.001 and abs(rt["paliers"][0]["cm2_pire_tva"] - 6.8775) < 0.001, "pire TVA Solo")
    pnl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "expert-ecom", "scripts", "pnl.py")
    if os.path.exists(pnl):  # contrôle vivant contre pnl.py quand la base est installée à côté
        import importlib.util
        spec = importlib.util.spec_from_file_location("pnl", pnl)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        enc = 26.97
        lg = {"ventes_brutes": V(24.99), "port_facture": V(1.98), "remises": 0, "remboursements": 0,
              "cotisations_pct": V(12.3), "cout_produit": V(2.83), "tva_fournisseur": 0, "transport": V(3),
              "droits_import": V(5), "frais_paiement": V(0.25 + 0.015 * enc), "frais_devise": 0, "emballage": 0,
              "provision_retours": V(0.05 * enc), "litiges": 0, "pub": 0}
        cp = m.calculer({"commandes": 1, "tva_pub_pct": 20, "statut_tva": "franchise", "origine": "importe", "taux_tva_vente_pct": 20, "devise": "EUR", "lignes": lg}, pire_tva=True)["colonnes"]
        ok(abs(cp["pire_cas_tva_vente"]["marge_avant_marketing"] - rt["paliers"][0]["cm2_pire_tva"]) < 1e-6, "pnl.py vivant")
    del e["paliers"][0]["port_facture"]
    del e["tva_import_tranchee"]
    ok(any("TVA du flux d'import" in a for a in paliers(e)["alertes"]), "TVA non tranchée signalée")
    e["tva_import_tranchee"] = "test"
    # 6. deux catégories : 5 EUR de plus et une alerte
    e["paliers"][1]["categories"] = 2
    r2 = paliers(e)
    ok(abs(r2["paliers"][1]["cm2"] - (18.56 - 5)) < 0.01 and any("catégories" in a for a in r2["alertes"]), "catégories")
    del e["paliers"][1]["categories"]
    # 7. palier incohérent, quantité en double
    e["paliers"].append({"nom": "Trio", "prix": 64.98, "unites": 3, "transport_colis": 3, "ordinaire": False})
    ok(any("incohérent" in a for a in paliers(e)["alertes"]), "Trio incohérent")
    e["paliers"][-1]["unites"] = 2
    refus(lambda: paliers(e), "deux paliers de 2 acceptés")
    e["paliers"].pop()
    # 7 bis. palier composition (produit + complément) : accepté, coût compté, alerte si le complément ne rapporte rien
    e["paliers"].append({"nom": "Solo + laisse", "prix": 34.99, "unites": 1, "transport_colis": 3,
                         "achat_supplementaire": V(2.5, "ESTIMÉ"), "categories": 2})
    rc = paliers(e)
    cp = next(x for x in rc["paliers"] if x["composition"])
    so = next(x for x in rc["paliers"] if x["palier"] == "Solo")
    ok(abs(cp["couts_fixes"] - (so["couts_fixes"] + 2.5 + 5)) < 1e-9 and cp["cm2"] > so["cm2"], "composition chiffrée")
    ok(not any("Solo + laisse" in a and "incohérent" in a for a in rc["alertes"]), "composition hors échelle des quantités")
    e["paliers"][-1]["prix"] = 26.0
    ok(any("ne rapporte rien" in a for a in paliers(e)["alertes"]), "complément sans marge signalé")
    e["paliers"].pop()
    ue = paliers(dict(e, origine="UE"), pire_tva=True)
    ok("cm2_pire_tva" not in ue["paliers"][0] and ue["paliers"][0]["droits"] == 0, "fournisseur UE : ni droits ni pire cas TVA")
    # 8. pire cas colis séparés et plancher d'un ajout
    rp = paliers(e, pire=True)
    ok(abs(rp["paliers"][1]["cm2"] - (18.56 - 3 - 5)) < 0.01, "pire colis séparés")
    ok(abs(rp["paliers"][0]["plancher_ajout"] - (2.83 + 3 + 5 + 2.5) / 0.812) < 0.01, "plancher pire cas")
    ok(abs(r["paliers"][0]["plancher_ajout"] - 5.33 / 0.812) < 0.01, "plancher même colis")
    e["paiement_fixe_ajout"] = V(0.25, "ESTIMÉ")
    ok(abs(paliers(e)["paliers"][0]["plancher_ajout"] - 5.58 / 0.812) < 0.01, "part fixe du paiement de l'ajout")
    del e["paiement_fixe_ajout"]
    # 9. transport = N x unité, valeur en douane, roas_plafond étiqueté
    e["paliers"][1]["transport_colis"] = 6
    ok(any("colis commun" in a for a in paliers(e)["alertes"]), "N x port détecté")
    e["paliers"][1]["transport_colis"] = 3
    e["paliers"][2]["valeur_douane"] = V(160)
    ok(any("150" in a and "douane" in a for a in paliers(e)["alertes"]), "valeur en douane > 150")
    e["seuil_forfait_douane"] = 800  # autre marché : franchise de 800 (devise de vente), l'alerte suit
    ok(not any("valeur en douane de plus de" in a for a in paliers(e)["alertes"]), "seuil de douane lu dans l'entrée")
    del e["seuil_forfait_douane"]
    ok(any("tva_pire_cas_pct absent" in a for a in paliers(e)["alertes"]), "taux de TVA du marché absent signalé")
    e["tva_pire_cas_pct"] = 8.1
    ok(abs(paliers(e, pire_tva=True)["paliers"][0]["cm2_pire_tva"] - paliers(dict(e, tva_pire_cas_pct=20), pire_tva=True)["paliers"][0]["cm2_pire_tva"]) > 0.01, "taux de TVA du marché pris dans l'entrée")
    del e["tva_pire_cas_pct"]
    ok(paliers(dict(e, origine="domestique"), pire_tva=True)["paliers"][0]["droits"] == 0, "fournisseur domestique : ni droits")
    del e["paliers"][2]["valeur_douane"]
    e["roas_plafond"] = 1.5
    ok(any("roas_plafond" in f for f in paliers(e)["fragiles"]), "roas_plafond sans étiquette signalé")
    del e["roas_plafond"]
    # 10. roue : coût moyen et gain qui casse l'échelle (2 pour 37,49 sous le Duo à 39,99)
    e["roue"] = {"gains": [{"nom": "-5 %", "proba": 0.42, "pct": 5},
                           {"nom": "2e à -50 %", "proba": 0.27, "unites": 2, "prix": 37.49},
                           {"nom": "une offerte", "proba": 0.03, "colis_separe": True}]}
    rr = paliers(e)
    so, du = rr["paliers"][0], rr["paliers"][1]
    ok(abs(so["roue"] - (0.42 * 0.812 * 24.99 * 0.05 + 0.03 * 10.83)) < 0.001, "coût de roue Solo")
    ok(abs(du["roue"] - (0.42 * 0.812 * 1.9995 + 0.27 * 0.812 * 2.5 + 0.03 * 10.83)) < 0.001, "coût de roue Duo")
    ok(any("2e à -50 %" in a and "Duo" in a for a in rr["alertes"]), "gain qui casse le Duo")
    ok("cm2_roue_100" not in du, "roue à 100 % par défaut : une seule colonne")
    e["roue"]["part_commandes"] = V(0.4, "HYPOTHÈSE")
    rr4 = paliers(e)
    ok(abs(rr4["paliers"][1]["roue"] - 0.4 * du["roue"]) < 1e-9
       and abs(rr4["paliers"][1]["cm2_roue_100"] - du["cm2"]) < 1e-9, "roue attendue et roue à 100 % côte à côte")
    del e["roue"]
    # 10 bis. litiges, sensibilité +10 % sur achat et transport, réachats mesurés ou non
    e["litiges"] = {"taux_pct": V(1, "HYPOTHÈSE"), "frais": V(15)}
    rl = paliers(e)
    ok(abs(rl["paliers"][1]["litiges"] - 0.01 * (15 + 39.99)) < 1e-9 and abs(rl["paliers"][1]["cm2"] - (18.56 - 0.5499)) < 0.01, "litiges")
    del e["litiges"]
    ok(abs(paliers(e)["paliers"][1]["sensibilite_couts_10pct"] - 0.1 * (2 * 2.83 + 3)) < 1e-9, "sensibilité +10 % achat et transport")
    e["reachat_60j"] = {"clients": 12, "cm2_par_client": V(8, "ESTIMÉ")}
    ok(any("moins de 30" in a for a in paliers(e)["alertes"]) and "cpa_max_ht_avec_reachat" not in paliers(e)["paliers"][0], "réachat non mesuré : première commande seule")
    e["reachat_60j"]["clients"] = 40
    ok(abs(paliers(e)["paliers"][1]["cpa_max_ht_avec_reachat"] - (18.56 + 8) / 1.2) < 0.01, "réachat mesuré : CPA relevé")
    del e["reachat_60j"]
    e["cpa_meilleur_cas_ht"] = V(23.5, "ESTIMÉ")
    ok(any("10 %" in a and "Bande" in a for a in paliers(e)["alertes"]), "+10 % qui fait passer la Bande sous le meilleur cas")
    del e["cpa_meilleur_cas_ht"]
    # 10 ter. code créateur par source de trafic : remise du code + commission sur les articles après remise
    e["remise_code_pct"] = {"code_lea": V(10, "ESTIMÉ")}
    e["commission_pct"] = {"code_lea": V(10, "ESTIMÉ")}
    rg0 = paliers(e)
    ok(abs(rg0["paliers"][1]["cm2"] - 18.56) < 0.01 and not any("code créateur" in a for a in rg0["alertes"]), "code absent du trafic général")
    rk = paliers(e, trafic="code_lea")
    ok(abs(rk["paliers"][1]["cm2"] - (35.991 * 0.812 - 13.91 - 3.5991)) < 0.001, "CM2 du Duo avec code créateur")
    ok(abs(rk["paliers"][1]["cout_code"] - (3.999 + 3.5991)) < 0.001 and any("code créateur" in a for a in rk["alertes"]), "coût du code et alerte")
    e["commission_pct"] = {"code_lea": V(120, "ESTIMÉ")}
    refus(lambda: paliers(e, trafic="code_lea"), "commission de 120 % acceptée")
    del e["remise_code_pct"], e["commission_pct"]
    # 10 quater. ROAS à 20 % de perte, coût par ajout au panier plafond, sensibilité à ±0,5 point de conversion
    e["cpa_meilleur_cas_ht"] = V(21, "ESTIMÉ")
    rq = paliers(e)
    ok(abs(rq["paliers"][2]["roas_perte_20"] - 0.8 * rq["paliers"][2]["roas_equilibre"]) < 1e-9, "ROAS à 20 % de perte")
    ok(abs(rq["cout_ajout_panier_max"] - 0.2 * 59.99) < 1e-9, "coût par ajout au panier plafond sur la présélection")
    ok(any("conversion_meilleur_cas_pct absente" in a for a in rq["alertes"]), "conversion du meilleur cas absente signalée")
    e["conversion_meilleur_cas_pct"] = V(2.5, "ESTIMÉ")
    rq = paliers(e)
    s0 = rq["sensibilite_conversion"][0]
    ok(rq["preselection"] == "Bande" and s0["preselection"] is None and s0["pub_froide_perdante"]
       and abs(s0["cpa_meilleur_ht"] - 26.25) < 1e-9 and any("sensible" in a for a in rq["alertes"]), "verdict qui bascule à -0,5 point")
    del e["cpa_meilleur_cas_ht"], e["conversion_meilleur_cas_pct"]
    # 11. seuil de livraison, garanties, parts, tolérance de conversion, profit au CPA central
    e["seuil_livraison"] = {"montant": V(39.99)}
    e["paliers"][0]["port_facture"] = V(1.98)
    rs = paliers(e)
    ok(rs["seuil"]["panier"] == "Duo" and not any("seuil" in a for a in rs["alertes"]), "seuil cohérent")
    e["paliers"][1]["port_facture"] = V(2)
    ok(any("port facturé alors" in a for a in paliers(e)["alertes"]), "port au-dessus du seuil")
    del e["paliers"][1]["port_facture"], e["seuil_livraison"]
    e["garanties"] = [{"nom": "échange", "taux_pct": V(5, "HYPOTHÈSE"), "cout_eur": V(10.83)}]
    rg = paliers(e)
    ok(abs(rg["paliers"][1]["garanties"]["échange"] - 0.5415) < 1e-6 and abs(rg["paliers"][1]["cm2"] - 18.56) < 0.01, "garantie inactive")
    e["garanties"][0]["active"] = True
    ok(abs(paliers(e)["paliers"][1]["cm2"] - (18.56 - 0.5415)) < 0.01, "garantie active")
    del e["garanties"]
    for p, q in zip(e["paliers"], (0.3, 0.5, 0.2)):
        p["part"] = V(q, "HYPOTHÈSE")
    e["cpa_central_ht"] = V(75.76, "ESTIMÉ")
    rw = paliers(e)
    sol = rw["paliers"][0]["cm2"]
    ok(abs(rw["cm2_ponderee"] - (0.3 * sol + 0.5 * 18.56 + 0.2 * 29.14)) < 0.01, "CM2 pondérée")
    ok(abs(rw["baisse_conversion_toleree"]["Duo"] - (1 - 18.56 / 29.14)) < 0.001, "baisse de conversion tolérée")
    ok(abs(rw["paliers"][2]["profit_cpa_central"] - (29.14 - 75.76 * 1.2)) < 0.01, "profit au CPA central")
    enc_p = 0.3 * rw["paliers"][0]["encaisse"] + 0.5 * 39.99 + 0.2 * 59.99
    ok(abs(rw["roas_equilibre_pondere"] - enc_p * 1.2 / rw["cm2_ponderee"]) < 1e-9 and "roas_cible" not in rw["paliers"][1], "ROAS pondéré")
    e["marge_nette_visee_pct"] = V(20, "HYPOTHÈSE")
    rc = paliers(e)
    ok(abs(rc["paliers"][2]["roas_cible"] - 59.99 * 1.2 / (29.14 - 0.2 * 59.99)) < 0.01, "ROAS cible Bande")
    ok(rc["paliers"][0]["roas_cible"] is None or rc["paliers"][0]["roas_cible"] > rc["paliers"][0]["roas_equilibre"], "ROAS cible au-dessus de l'équilibre")
    del e["marge_nette_visee_pct"]
    # 12. fragile et étiquette inconnue
    e["paliers"][1]["transport_colis"] = V(3.5, "HYPOTHÈSE")
    ok(any("Duo.transport_colis" in f for f in paliers(e)["fragiles"]), "fragile")
    e["achat_unite"]["etiquette"] = "CONFIRMÉ"
    refus(lambda: paliers(e), "étiquette inconnue acceptée")
    # 13. juge RPV : profit par visiteur, seuil de commandes, écart minimal, remboursements
    mm = {"offres": [{"nom": "A", "sessions": 1000, "commandes": 20, "ca": 800, "cm2_par_commande": 15},
                     {"nom": "B", "sessions": 1000, "commandes": 12, "ca": 720, "cm2_par_commande": 29}]}
    j = rpv(mm)
    ok(j["gagnant"] == "B" and j["verdict"].startswith("INDICATION"), "petit échantillon")
    mm["min_commandes"] = 10
    ok(rpv(mm)["verdict"].startswith("ÉGALITÉ"), "écart de 16 % : égalité")
    mm["offres"][1]["cm2_par_commande"] = 40
    ok(rpv(mm)["verdict"].startswith("INDICATION (écart sous l'écart détectable"), "60 % sur 1 000 sessions : sous le détectable")
    gros = {"offres": [{"nom": "A", "sessions": 20000, "commandes": 400, "ca": 16000, "cm2_par_commande": 15},
                       {"nom": "B", "sessions": 20000, "commandes": 240, "ca": 14400, "cm2_par_commande": 40}]}
    rg2 = rpv(gros)
    ok(rg2["verdict"] == "TRANCHÉ" and abs(rg2["ecart_detectable_pct"] - 22.2) < 0.1, "écart de 60 % sur 20 000 sessions : tranché")
    mm["offres"][1]["remboursements"] = 200
    ok(rpv(mm)["gagnant"] == "A" and rpv(mm)["verdict"].startswith("ÉGALITÉ"), "remboursements retirés : B perd la tête")
    # 13 bis. offre écrite dans la pub : juge au profit après pub pour 1 000 impressions
    pm = {"offre_dans_la_pub": True, "offres": [
        {"nom": "A", "sessions": 400, "commandes": 20, "ca": 800, "cm2_par_commande": 15, "pub_ht": 200, "impressions": 20000},
        {"nom": "B", "sessions": 300, "commandes": 12, "ca": 720, "cm2_par_commande": 40, "pub_ht": 300, "impressions": 20000}]}
    jp = rpv(pm)
    ok(jp["juge"] == "profit_1000_impressions" and jp["gagnant"] == "B"
       and abs(jp["offres"][1]["profit_1000_impressions"] - 6.0) < 1e-9 and abs(jp["offres"][0]["profit_apres_pub"] - 60) < 1e-9, "offre dans la pub")
    del pm["offres"][0]["impressions"]
    refus(lambda: rpv(pm), "offre dans la pub sans impressions acceptée")
    # 14. lecture du bloc JSON de la section 3 d'OFFRE.md (sur un texte, aucun fichier écrit)
    txt = "# OFFRE\n## 2. Paliers\n## 3. Marge\n```json\n" + json.dumps(mm) + "\n```\n## 4. Bonus\n"
    ok(extraire(txt, True)["offres"][0]["nom"] == "A", "bloc JSON lu dans OFFRE.md §3")
    refus(lambda: extraire("# OFFRE\n## 3. Marge\nrien\n", True), "OFFRE.md sans bloc accepté")
    # 15. marché hors UE (US) : devise affichée, droits ad valorem, taxe en sus sans alerte de TVA du flux
    us = dict(e, achat_unite=V(2.83), devise="USD", statut_tva="taxe_en_sus", origine="importe", droits_par_categorie=0, droits_pct_valeur=30,
              tva_pub_pct=0, tva_import_tranchee=None)
    ru = paliers(us, pire_tva=True)
    sortie = md(ru)
    ok("USD" in sortie and " EUR" not in sortie, "devise du projet affichée partout")
    ok(abs(ru["paliers"][0]["droits"] - 0.30 * 2.83) < 1e-9, "droits ad valorem = 30 % de la valeur d'achat")
    ok(not any("TVA du flux d'import" in a for a in ru["alertes"]) and "cm2_pire_tva" not in ru["paliers"][0],
       "taxe en sus : ni alerte de TVA du flux ni colonne pire cas")
    ok(paliers(dict(us, origine="local"))["paliers"][0]["droits"] == 0, "fournisseur local : droits à 0")
    print(f"OK ({n[0]} contrôles)")


def extraire(txt, md):
    """Entrée JSON, ou OFFRE.md : premier bloc ```json de la section 3 (l'entrée vit dans OFFRE.md, seul fichier écrit)."""
    if not md:
        return json.loads(txt)
    sec = txt.split("\n## 3", 1)
    if len(sec) < 2 or "```json" not in sec[1]:
        raise ValueError("OFFRE.md : aucun bloc ```json dans la section 3")
    return json.loads(sec[1].split("```json", 1)[1].split("```", 1)[0])


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return extraire(f.read(), chemin.lower().endswith(".md"))


def main(a):
    if "--test" in a:
        return test()
    as_json = "--json" in a
    trafic = next((x.split("=", 1)[1] for x in a if x.startswith("--trafic=")), "general")
    pire, pire_tva = "--pire-colis-separes" in a, "--pire-cas-tva" in a
    fichiers = [x for x in a if not x.startswith("--")]
    try:
        if "--rpv" in a:
            r = rpv(lire(fichiers[0]))
            print(json.dumps(r, ensure_ascii=False, indent=1) if as_json else md_rpv(r))
            return
        if not fichiers:
            sys.exit(__doc__)
        r = paliers(lire(fichiers[0]), pire, pire_tva, trafic)
    except (ValueError, KeyError, json.JSONDecodeError) as err:
        print(f"REFUS : {err}")
        sys.exit(2)
    print(json.dumps(r, ensure_ascii=False, indent=1) if as_json else md(r))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass
    main(sys.argv[1:])
