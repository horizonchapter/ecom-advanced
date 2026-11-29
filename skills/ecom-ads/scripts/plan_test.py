"""Puissance d'un test de pub, seuils de coupe et garde-fous de saisie, avant toute dépense (ecom-ads 0.16.0).

Usage :
    python plan_test.py PLAN-PUBS-....md -> lit le premier bloc ```json du plan (cas normal)
    python plan_test.py entree.json      -> rapport texte (essai hors plan)
    python plan_test.py --test           -> auto-contrôle

Entrée JSON (montants dans la devise du compte pub ; pourcentages en %). Obligatoires :
    budget_ttc        dépense totale prévue, TVA de pub comprise si elle est due
    plafond_ttc       plafond du propriétaire (DECISIONS.md)
    cpa_max_ht        CPA maximal HT du palier poussé (OFFRE.md §3 ou pnl.py --unite)
    pubs              nombre de concepts testés, même budget chacun (1 concept = 1 ensemble)
    cpm, ctr, cvr     {"meilleur": x, "central": y, "pire": z}  (ctr et cvr en %)
                      ctr = clics sur le lien / impressions ; cvr = achats / VUES de la page de destination
Optionnels :
    tva_pub_pct       TVA ou taxe de pub facturée par la plateforme au pays de facturation du compte pub, non récupérable
                      si le vendeur n'est pas assujetti ; ABSENT = 20 compté (pire cas courant UE) avec une alerte :
                      saisir le vrai taux (0 si le compte est facturé hors TVA ou si elle est récupérée)
    devise            code de la devise du compte pub (USD, GBP...) : remplace « € » dans le rapport ;
                      absent = « € » affiché avec une alerte (les montants restent ceux de la devise saisie)
    passage_clic_vue_pct  part des clics sur le lien qui deviennent une vue de la page de destination (page lente,
                      retour arrière, navigateur intégré) : un nombre (même valeur aux 3 cas) ou {"meilleur", "central",
                      "pire"} ; absent = 85 / 75 / 60 (HYPOTHÈSE), MÊME défaut et même base que expert-ecom pnl.py
                      (clic_session_pct) : les deux scripts donnent alors le même CPA pour les mêmes plages
    statiques         nombre de concepts statiques parmi pubs (0 par défaut) : ils n'ont pas de hook rate
    frais_pays_pct    frais de localisation Meta du pays de diffusion, facturés en plus de la dépense
                      affichée (France 3 % depuis le 01/07/2026, source secondaire ; 0 hors Meta) ;
                      absent = 0 avec une alerte, sauf si "pays" est donné. Le CPA maximal et le ROAS
                      d'équilibre sont ramenés à la dépense affichée par le gestionnaire.
    pays              pays ciblés, liste ["FR", "BE"] (parts égales) ou parts {"FR": 70, "BE": 30} : donne
                      frais_pays_pct par la table FRAIS_PAYS (moyenne pondérée) quand il n'est pas saisi
    jours             5 par défaut (durée du test, sans modification)
    debut             "AAAA-MM-JJ" : date de début, pour la ligne « à saisir »
    plafond_restant_ttc   plafond moins ce qui est déjà dépensé (défaut : plafond_ttc)
    achats_min        achats minimaux pour juger un CPA (5 par défaut)
    passage_ic_achat_pct, passage_atc_achat_pct   HYPOTHÈSES écrites avant le test
    hook_rate_pct     hook rate attendu des vidéos (25 par défaut, HYPOTHÈSE) pour son intervalle
    roas_equilibre, roas_plafond   contrôle STOP (alerte si l'un manque) ; roas_equilibre donne aussi l'échelle
                      des ROAS par marge nette (seuils-economie.md §3 bis) : 15 %, 20 % et -20 % (perte)
    coef_saison       multiplie les trois CPM (règle d'expert-ecom, economie-unitaire.md §5) : absent et mois
                      de novembre ou décembre (champ debut, fin du test comprise, ou mois "AAAA-MM") = 1,3 par défaut avec une alerte ;
                      1.66 pour la semaine du Black Friday au Cyber Monday ; 1 seulement avec des CPM réels du mois
    panier_ttc        panier moyen attendu : affiche le repère d'auteur « coût par ajout au panier <= 20 % du panier »
                      (ESTIMÉ) à côté du seuil calculé du skill
    min_jour_campagne, min_jour_ensemble   minimums de budget lus dans le gestionnaire
Aucun appel réseau. Chaque sortie est un calcul : ESTIMÉ.
"""
import datetime
import json
import math
import sys

CAS = ("meilleur", "central", "pire")
OBLIGATOIRES = ("budget_ttc", "plafond_ttc", "cpa_max_ht", "pubs", "cpm", "ctr", "cvr")
CLICS_MIN_CTR = 30          # sous ce volume de clics, le CTR d'une pub n'est pas jugeable
VISITES_MIN_RECIBLAGE = 1000  # HYPOTHÈSE : audience de reciblage trop petite en dessous
COEF_PIC = 1.3              # CPM de novembre et décembre, même valeur que expert-ecom/scripts/pnl.py (HYPOTHÈSE)
MARGES_REPERES = (0.15, 0.20, -0.20)
PASSAGE_DEFAUT = {"meilleur": 85, "central": 75, "pire": 60}  # = pnl.SESSION_DEFAUT (60 à 85, 75 au centre), HYPOTHÈSE
# Frais de localisation Meta depuis le 01/07/2026 (VÉRIFIÉ source secondaire : presse spécialisée concordante,
# mars 2026, lue le 28/11/2026 ; page d'aide Meta non ouverte). Pays absent de la table = 0 connu, avec alerte.
# Liste Meta du 10/03/2026 : 6 pays ; les autres marchés courants sont à 0 sur cette liste (VÉRIFIÉ source secondaire,
# 28/11/2026) ; à revérifier chaque trimestre, la liste peut s'allonger (references/marches-pub.md §3).
FRAIS_PAYS = {"AT": 5.0, "FR": 3.0, "IT": 3.0, "ES": 3.0, "TR": 5.0, "GB": 2.0, "BE": 0.0, "LU": 0.0, "CH": 0.0,
              "DE": 0.0, "NL": 0.0, "PT": 0.0, "CA": 0.0, "US": 0.0, "AU": 0.0, "NZ": 0.0, "IE": 0.0, "SE": 0.0,
              "DK": 0.0, "FI": 0.0, "NO": 0.0, "PL": 0.0, "CZ": 0.0, "JP": 0.0, "MX": 0.0, "BR": 0.0, "AE": 0.0,
              "SA": 0.0, "QA": 0.0, "KW": 0.0, "CL": 0.0, "CO": 0.0, "SG": 0.0, "HK": 0.0, "IL": 0.0, "ZA": 0.0}  # tranche cible et seuil « -20 % de perte » d'un auteur (ESTIMÉ)


def mois_du_test(e):
    """Mois du test, lu dans debut ("AAAA-MM-JJ") ou mois ("AAAA-MM") ; None si aucun des deux."""
    m = str(e.get("debut") or e.get("mois") or "")
    return m[5:7] if len(m) >= 7 else None


def wilson(succes, n, z=1.96):
    """Intervalle de confiance à 95 % d'une proportion (Wilson), en fractions."""
    if n <= 0:
        return 0.0, 1.0
    p = succes / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    marge = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - marge), min(1.0, centre + marge)


def verifier(e):
    manque = [k for k in OBLIGATOIRES if k not in e]
    manque += ["%s.%s" % (k, c) for k in ("cpm", "ctr", "cvr") if k in e for c in CAS if c not in e[k]]
    if manque:
        raise ValueError("champs obligatoires absents : %s (voir l'en-tête de plan_test.py)" % ", ".join(manque))
    if int(e["pubs"]) < 1 or e["budget_ttc"] <= 0 or e["cpa_max_ht"] <= 0:
        raise ValueError("pubs >= 1, budget_ttc > 0 et cpa_max_ht > 0 requis")


def frais_des_pays(pays):
    """Moyenne des frais de pays pondérée par la part de dépense ; renvoie (pct, pays inconnus de la table)."""
    parts = {p: 1.0 for p in pays} if isinstance(pays, list) else {p: float(v) for p, v in pays.items()}
    total = sum(parts.values())
    if total <= 0:
        raise ValueError("pays : parts positives requises")
    inconnus = [p for p in parts if p.upper() not in FRAIS_PAYS]
    return sum(FRAIS_PAYS.get(p.upper(), 0.0) * v for p, v in parts.items()) / total, inconnus


def calculer(e):
    verifier(e)
    inconnus = []
    if "frais_pays_pct" not in e and e.get("pays"):
        e = dict(e)
        e["frais_pays_pct"], inconnus = frais_des_pays(e["pays"])
    tva = 1 + e.get("tva_pub_pct", 20) / 100
    fp = 1 + e.get("frais_pays_pct", 0) / 100  # frais de pays facturés en plus, TVA calculée dessus
    pvs = passages(e)  # HYPOTHÈSE : clics perdus avant la vue de la page, par cas
    pv = pvs["central"]
    pubs = int(e["pubs"])
    jours = int(e.get("jours", 5))
    mois = mois_du_test(e)
    pic = mois in ("11", "12")
    if e.get("debut") and not pic:  # test à cheval sur novembre : le mois de fin compte aussi
        fin = datetime.date.fromisoformat(e["debut"]) + datetime.timedelta(days=jours - 1)
        pic = fin.month in (11, 12)
    coef = float(e.get("coef_saison", COEF_PIC if pic else 1))
    ht = e["budget_ttc"] / tva / fp  # dépense affichée par le gestionnaire
    par_pub = ht / pubs
    r = {"depense_ht": ht, "par_pub_ht": par_pub, "jours": jours,
         "budget_jour_ensemble_ht": par_pub / jours, "budget_jour_campagne_ht": ht / jours, "cas": {},
         "coef_saison": coef}
    for c in CAS:
        cpm, ctr, cvr = e["cpm"][c] * coef, e["ctr"][c] / 100, e["cvr"][c] / 100
        imp = par_pub / cpm * 1000
        clics = imp * ctr
        vues = clics * pvs[c]
        r["cas"][c] = {"cpa": cpm / (1000 * ctr * pvs[c] * cvr), "impressions_pub": imp,
                       "clics_pub": clics, "vues_pub": vues, "achats_pub": vues * cvr,
                       "achats_total": vues * cvr * pubs,
                       "ic_ctr": wilson(clics, imp)}
    cen = r["cas"]["central"]
    hr = e.get("hook_rate_pct", 25) / 100
    r["ic_hook_rate"] = wilson(cen["impressions_pub"] * hr, cen["impressions_pub"])
    cpa_c = cen["cpa"]
    n_min = e.get("achats_min", 5)
    r["budget_juger_ttc"] = n_min * cpa_c * pubs * tva * fp
    # budget minimal pour que chaque concept atteigne 30 clics : en dessous, aucune accroche ne se juge
    r["budget_accroches_ttc"] = {c: CLICS_MIN_CTR / (e["ctr"][c] / 100) * e["cpm"][c] * coef / 1000 * pubs * tva * fp
                                 for c in ("central", "pire")}
    cmax = e["cpa_max_ht"] / fp  # CPA maximal en dépense affichée
    r["cpa_max_affiche"] = cmax
    r["cout_max_vue_ht"] = cmax * e["cvr"]["central"] / 100  # coût maximal par vue de la page de destination
    r["cpc_max_ht"] = r["cout_max_vue_ht"] * pv
    r["cout_max_atc_ht"] = cmax * e.get("passage_atc_achat_pct", 25) / 100
    if e.get("panier_ttc"):  # repère d'un auteur de formation, comparé au seuil calculé, jamais à sa place
        r["repere_atc_20pct"] = 0.20 * e["panier_ttc"]
    r["seuil_stop_ic_ht"] = cmax * e.get("passage_ic_achat_pct", 40) / 100
    r["coupe_2cpa_ht"] = 2 * cmax
    r["coupe_atteignable"] = par_pub >= 2 * cmax
    # gagnante au sens du skill (media-buying.md §7) : au moins achats_min achats ET 2 CPA dépensés par concept
    r["gagnante_atteignable"] = cen["achats_pub"] >= n_min and r["coupe_atteignable"]
    r["videos"] = pubs - int(e.get("statiques", 0))
    # garde-fous de saisie : la limite du compte se compare à la dépense du gestionnaire (HT si la TVA s'ajoute à la facture)
    r["limite_compte_ht"] = e.get("plafond_restant_ttc", e["plafond_ttc"]) / tva / fp
    if e.get("debut"):
        d = datetime.date.fromisoformat(e["debut"])
        r["fin"] = d + datetime.timedelta(days=jours - 1)
        r["debut"] = d

    alertes = []
    if e["budget_ttc"] > e["plafond_ttc"]:
        alertes.append("dépasse le plafond, accord du propriétaire requis")
    if pic and "coef_saison" not in e:
        alertes.append("mois de pic (novembre ou décembre) : CPM x %.2f par défaut (HYPOTHÈSE, "
                       "expert-ecom/references/economie-unitaire.md §5 ; 1.66 la semaine du Black Friday)" % coef)
    if mois is None and "coef_saison" not in e:
        alertes.append("mois du test inconnu (champ debut absent) : CPM sans coefficient de saison")
    if "frais_pays_pct" not in e:
        alertes.append("frais de pays Meta non saisis (frais_pays_pct ou pays ; 2 à 5 % dans 6 pays au 01/07/2026) : comptés à 0")
    if "tva_pub_pct" not in e:
        alertes.append("tva_pub_pct non saisie : 20 % comptés (pire cas courant UE) ; saisir le taux réel du pays de facturation du compte pub")
    if "devise" not in e:
        alertes.append("devise non saisie : les montants sont ceux de la devise du compte pub, affichés en €")
    if inconnus:
        alertes.append("pays absents de la table des frais Meta (%s) : comptés à 0, à lire sur l'aide Meta" % ", ".join(inconnus))
    # concepts que le budget paie à 30 clics chacun au pire cas : au-delà, aucune accroche ne se juge
    cout_concept = CLICS_MIN_CTR / (e["ctr"]["pire"] / 100) * e["cpm"]["pire"] * coef / 1000
    r["concepts_payes_pire"] = int(ht // cout_concept)
    if r["concepts_payes_pire"] < pubs:
        n_ok = max(1, r["concepts_payes_pire"])
        alertes.append("%d concepts : moins de %d clics par concept au pire cas ; passer à %d concept%s de %.0f € HT "
                       "chacun (ou monter le budget à %.0f € TTC)" % (pubs, CLICS_MIN_CTR, n_ok, "s" if n_ok > 1 else "",
                                                                    ht / n_ok, r["budget_accroches_ttc"]["pire"]))
    if not (e.get("roas_equilibre") and e.get("roas_plafond")):
        alertes.append("contrôle STOP non fait : ROAS d'équilibre ou plafond de ROAS absent")
    else:
        r["roas_equilibre_affiche"] = e["roas_equilibre"] * fp
        # ROAS où la marge nette (après pub, TVA de pub et frais de pays) vaut m, en part de la valeur d'achat :
        # 1 / ROAS_m = 1 / ROAS_eq - m / (TVA x frais) ; m = 0 redonne l'équilibre
        k = tva * fp
        inv = 1 / r["roas_equilibre_affiche"]
        r["roas_marges"] = {m: (1 / (inv - m / k) if inv - m / k > 0 else None) for m in MARGES_REPERES}
        if r["roas_equilibre_affiche"] > e["roas_plafond"]:
            alertes.append("STOP : ROAS d'équilibre %.2f au-dessus du plafond %.2f : pub payante en annexe EXERCICE seulement"
                           % (r["roas_equilibre_affiche"], e["roas_plafond"]))
    if cmax < r["cas"]["meilleur"]["cpa"]:
        alertes.append("pub froide perdante : CPA maximal HT sous le meilleur CPA plausible")
    elif cmax < cpa_c:
        alertes.append("offre non viable en froid au cas central")
    if r["cas"]["pire"]["impressions_pub"] < 1000:
        alertes.append("moins de 1 000 impressions par pub au pire CPM : réduire le nombre de pubs")
    for c in ("central", "pire"):
        if r["cas"][c]["clics_pub"] < CLICS_MIN_CTR:
            alertes.append("CTR non jugeable au cas %s : %.0f clics par pub, moins de %d"
                           % (c, r["cas"][c]["clics_pub"], CLICS_MIN_CTR))
    if not r["coupe_atteignable"]:
        alertes.append("règle « 0 vente après 2 CPA » hors de portée : juger sur les signaux avancés")
    if not r["gagnante_atteignable"]:
        alertes.append("aucun concept ne peut devenir gagnante (media-buying.md §7) dans ce budget : au mieux « candidate »")
    if cen["vues_pub"] * pubs < VISITES_MIN_RECIBLAGE:
        alertes.append("reciblage : environ %.0f vues de page attendues, sous %d (HYPOTHÈSE) : ligne reciblage = 0 €, "
                       "les statiques d'offre sont montrées à du froid" % (cen["vues_pub"] * pubs, VISITES_MIN_RECIBLAGE))
    if e.get("min_jour_campagne") and r["budget_jour_campagne_ht"] < e["min_jour_campagne"]:
        alertes.append("budget par jour de campagne %.2f sous le minimum %.2f : moins de jours ou un seul ensemble"
                       % (r["budget_jour_campagne_ht"], e["min_jour_campagne"]))
    if e.get("min_jour_ensemble") and r["budget_jour_ensemble_ht"] < e["min_jour_ensemble"]:
        alertes.append("budget par jour d'ensemble %.2f sous le minimum %.2f : moins d'ensembles"
                       % (r["budget_jour_ensemble_ht"], e["min_jour_ensemble"]))
    juge = r["budget_juger_ttc"] <= e["budget_ttc"]
    if e["budget_ttc"] <= 300 or not juge:  # règle du skill : jusqu'à 300 € inclus
        r["titre"] = "%.0f € testent des accroches et des clics, pas un produit" % e["budget_ttc"]
    else:
        r["titre"] = "CPA jugeable dans ce budget (au cas central)"
    r["alertes"] = alertes
    return r


def pct(ic):
    return "%.2f à %.2f %%" % (100 * ic[0], 100 * ic[1])


def rapport(e, r):
    l = ["# " + r["titre"], "Calcul plan_test.py : ESTIMÉ (plages d'entrée étiquetées dans le plan).",
         "Dépense de diffusion affichée (HT, hors frais de pays) : %.2f € (%.2f € par pub, %d pubs, %d jours)"
         % (r["depense_ht"], r["par_pub_ht"], e["pubs"], r["jours"]),
         "Base de lecture : CPA maximal %.2f € et ROAS d'équilibre %s, sur la dépense affichée (frais de pays %.0f %%, TVA de pub %.0f %%)"
         % (r["cpa_max_affiche"], "%.2f" % r["roas_equilibre_affiche"] if "roas_equilibre_affiche" in r else "N/A",
            e.get("frais_pays_pct", 0), e.get("tva_pub_pct", 20)),
         "Coefficient de saison des CPM : %.2f" % r["coef_saison"]]
    if "roas_marges" in r:
        rm = r["roas_marges"]
        f = lambda v: "%.2f" % v if v else "inatteignable"
        l.append("Échelle de ROAS (base du gestionnaire, marge nette en part de la valeur d'achat) : -20 %% de perte %s ; "
                 "équilibre %.2f ; 15 %% %s ; 20 %% %s (formule : seuils-economie.md §3 bis ; seuils de lecture d'un auteur, ESTIMÉ)"
                 % (f(rm[-0.20]), r["roas_equilibre_affiche"], f(rm[0.15]), f(rm[0.20])))
    for c in CAS:
        x = r["cas"][c]
        l.append("- %s : CPA attendu %.2f € HT ; par pub %.0f impressions, %.1f clics (CTR mesuré attendu dans %s), %.1f vues de page, %.2f achats ; total %.2f achats"
                 % (c, x["cpa"], x["impressions_pub"], x["clics_pub"], pct(x["ic_ctr"]), x["vues_pub"], x["achats_pub"], x["achats_total"]))
    pvs = passages(e)
    l += ["Passage du clic à la vue de page : %.0f / %.0f / %.0f %% (meilleur, central, pire ; HYPOTHÈSE, remplacée par vues de "
          "page / clics lien du gestionnaire dès 100 clics). Base de conversion : achats / vues de page, la même que pnl.py "
          "(clic_session_pct) : mêmes plages et même passage = même CPA" % tuple(100 * pvs[c] for c in CAS)]
    l += [("Hook rate attendu %.0f %% (HYPOTHÈSE), %d vidéo(s) seulement : mesuré dans %s par pub au cas central ; deux concepts "
           "ne se départagent que si leurs intervalles ne se chevauchent pas ; statiques jugées au CTR lien et au CPC"
           % (e.get("hook_rate_pct", 25), r["videos"], pct(r["ic_hook_rate"])))
          if r["videos"] > 0 else "Hook rate : N/A (aucune vidéo) ; statiques jugées au CTR lien et au CPC",
          "Budget pour juger le CPA (central, %d achats par pub) : %.2f € TTC, soit %.1f fois le plafond"
          % (e.get("achats_min", 5), r["budget_juger_ttc"], r["budget_juger_ttc"] / e["plafond_ttc"]),
          "Budget minimal pour juger les accroches (%d clics par concept) : %.2f € TTC au central, %.2f € au pire"
          % (CLICS_MIN_CTR, r["budget_accroches_ttc"]["central"], r["budget_accroches_ttc"]["pire"]),
          "Seuils écrits avant le test (HT) : coût max par vue de page %.2f € ; CPC lien max %.2f € ; coût max par ajout au panier %.2f € ; "
          "seuil STOP par paiement commencé %.2f € ; coupe créa à 0 vente après %.2f € (%s)"
          % (r["cout_max_vue_ht"], r["cpc_max_ht"], r["cout_max_atc_ht"], r["seuil_stop_ic_ht"], r["coupe_2cpa_ht"],
             "atteignable" if r["coupe_atteignable"] else "hors de portée")
          + ("; repère d'auteur, coût par ajout au panier <= 20 %% du panier : %.2f € (ESTIMÉ, à côté du seuil, jamais à sa place)"
             % r["repere_atc_20pct"] if "repere_atc_20pct" in r else ""),
          "Gagnante au sens du skill (%d achats et 2 CPA par concept) : %s"
          % (e.get("achats_min", 5), "atteignable au cas central" if r["gagnante_atteignable"] else "hors de portée, au mieux « candidate »")]
    periode = ("du %s 00:00 au %s 23:59, heure du compte" % (r["debut"].strftime("%d/%m"), r["fin"].strftime("%d/%m"))
               if "debut" in r else "sur %d jours, dates à écrire (champ debut absent)" % r["jours"])
    l += ["À saisir (gestes du propriétaire) : budget TOTAL %.2f € par ensemble (soit %.2f € par jour), %s ; "
          "limite de dépense du compte %.2f € (plafond restant ramené à la dépense affichée, HYPOTHÈSE sur la base de la limite) ; "
          "limite de campagne %.2f € ; frais de pays et TVA à confirmer sur la première facture Meta (source secondaire)" % (r["par_pub_ht"], r["budget_jour_ensemble_ht"], periode,
                                          r["limite_compte_ht"], r["depense_ht"])]
    l += ["ALERTE : " + a for a in r["alertes"]] or ["Aucune alerte."]
    texte = "\n".join(l)
    d = e.get("devise")
    return texte.replace(" €", " " + d) if d and d != "€" else texte


def passages(e):
    """Part clic vers vue de page par cas, en fraction : nombre, dict par cas, ou défaut aligné sur pnl.py."""
    v = e.get("passage_clic_vue_pct", PASSAGE_DEFAUT)
    v = v if isinstance(v, dict) else {c: v for c in CAS}
    return {c: float(v.get(c, PASSAGE_DEFAUT[c])) / 100 for c in CAS}


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        texte = f.read()
    if chemin.endswith(".md"):  # PLAN-PUBS : premier bloc ```json du fichier
        if "```json" not in texte:
            raise ValueError("aucun bloc ```json dans le plan %s : voir les champs de l'en-tête de plan_test.py" % chemin)
        debut = texte.index("```json") + len("```json")
        texte = texte[debut:texte.index("```", debut)]
    return json.loads(texte)


ESSAI = {  # cas d'essai INVENTÉ (CPA maximal de 30 €, plages d'expert-ecom §5) : aucun cas réel d'un projet
    "budget_ttc": 150, "plafond_ttc": 150, "tva_pub_pct": 20, "cpa_max_ht": 30, "pubs": 3, "jours": 5,
    "cpm": {"meilleur": 7, "central": 10, "pire": 15},
    "ctr": {"meilleur": 1.5, "central": 1.1, "pire": 0.8},
    "cvr": {"meilleur": 2.5, "central": 1.2, "pire": 0.5},
    "achats_min": 5, "passage_ic_achat_pct": 40, "passage_atc_achat_pct": 25,
    "roas_equilibre": 2.60, "roas_plafond": 1.5, "passage_clic_vue_pct": 70,
}


def test():
    import os
    n = 0
    r = calculer(ESSAI)

    def ok(cond, msg):
        nonlocal n
        assert cond, msg
        n += 1
    ok(abs(r["cas"]["central"]["cpa"] - 108.23) < 0.01, "CPA central = 75,76 / 0,70 de passage clic-vue")
    ok(abs(r["cas"]["meilleur"]["cpa"] - 26.67) < 0.01, "CPA meilleur cas")
    ok(abs(r["depense_ht"] - 125) < 1e-9, "150 TTC = 125 HT")
    ok(abs(r["seuil_stop_ic_ht"] - 12) < 1e-9, "seuil STOP = CPA max x passage")
    ok(not r["coupe_atteignable"], "41,67 € par pub < 2 x 30")
    ok(abs(r["cout_max_vue_ht"] - 0.36) < 1e-9 and abs(r["cpc_max_ht"] - 0.252) < 1e-9, "coût par vue 0,36, CPC 0,25")
    ok(r["titre"].startswith("150 € testent"), "titre obligatoire sous 300 €")
    ok(any(a.startswith("STOP") for a in r["alertes"]), "STOP au-dessus du plafond de ROAS")
    ok(any("non viable" in a for a in r["alertes"]), "offre non viable en froid au central")
    ok(any("aucun concept ne peut devenir gagnante" in a for a in r["alertes"]), "0,38 achat par concept : gagnante hors de portée")
    gros = dict(ESSAI, budget_ttc=3000, plafond_ttc=3000, cpa_max_ht=90, roas_plafond=3)
    g = calculer(gros)
    ok(g["titre"].startswith("CPA jugeable"), "gros budget : CPA jugeable")
    ok(not any("dépasse le plafond" in a or a.startswith("STOP") for a in g["alertes"]), "pas d'alerte de plafond ni de STOP")
    ok(g["gagnante_atteignable"], "gros budget : 7,7 achats par concept, gagnante possible")
    ok("dépasse le plafond" in " ".join(calculer(dict(ESSAI, budget_ttc=200))["alertes"]), "plafond dépassé")
    try:
        calculer(dict(ESSAI, pubs=0))
        ok(False, "pubs = 0 doit échouer")
    except ValueError:
        ok(True, "")
    ok(abs(r["budget_jour_ensemble_ht"] - 125 / 3 / 5) < 1e-9, "budget par jour d'ensemble = 8,33 € HT")
    ok(abs(r["limite_compte_ht"] - 125) < 1e-9, "limite du compte = plafond restant / 1,2")
    lo, hi = wilson(10, 1000)
    ok(0.005 < lo < 0.0055 and 0.018 < hi < 0.0185, "Wilson : 1 % sur 1 000 impressions = 0,5 à 1,8 %")
    ok(any("CTR non jugeable au cas pire" in a for a in r["alertes"]), "22 clics au pire cas : non jugeable")
    ok(any(a.startswith("reciblage") for a in r["alertes"]), "96 vues de page : pas de reciblage")
    ok(calculer(dict(ESSAI, statiques=1))["videos"] == 2, "hook rate compté sur les vidéos seulement")
    sans = dict(ESSAI)
    del sans["roas_equilibre"]
    ok(any("contrôle STOP non fait" in a for a in calculer(sans)["alertes"]), "STOP non contrôlé signalé")
    try:
        calculer({k: v for k, v in ESSAI.items() if k != "plafond_ttc"})
        ok(False, "plafond_ttc absent doit échouer")
    except ValueError as err:
        ok("plafond_ttc" in str(err), "message clair sur le champ absent")
    tt = calculer(dict(ESSAI, min_jour_campagne=50, min_jour_ensemble=20))
    ok(any("sous le minimum" in a for a in tt["alertes"]), "minimums TikTok non tenus")
    d = calculer(dict(ESSAI, debut="2027-01-11"))
    ok(d["fin"] == datetime.date(2027, 1, 15), "5 jours du 11/01 au 15/01")
    ici = os.path.dirname(os.path.abspath(__file__))
    plan = os.path.join(ici, "..", "exemples", "PLAN-PUBS-fictif-lampe-2026-11-28.md")
    ok(lire(plan)["cpa_max_ht"] == 32, "l'exemple PLAN-PUBS se lit par son bloc json")
    ok(abs(r["budget_accroches_ttc"]["central"] - 30 / 0.011 * 10 / 1000 * 3 * 1.2) < 1e-6, "30 clics par concept au central = 98,18 €")
    ok(any(a.startswith("frais de pays") for a in r["alertes"]), "frais de pays absents signalés")
    f = calculer(dict(ESSAI, frais_pays_pct=3))
    ok(abs(f["depense_ht"] - 150 / 1.2 / 1.03) < 1e-9, "150 TTC = 121,36 affichés avec 3 %")
    ok(abs(f["cpa_max_affiche"] - 30 / 1.03) < 1e-9 and abs(f["roas_equilibre_affiche"] - 2.6 * 1.03) < 1e-9,
       "CPA maximal et ROAS d'équilibre ramenés à la dépense affichée")
    ok(not any(a.startswith("frais de pays") for a in f["alertes"]), "frais saisis : plus d'alerte")
    juste = calculer(dict(ESSAI, frais_pays_pct=3, roas_equilibre=1.47, roas_plafond=1.5))
    ok(any(a.startswith("STOP") for a in juste["alertes"]), "1,47 x 1,03 = 1,51 > 1,5 : STOP par les frais")
    dec = calculer(dict(ESSAI, debut="2026-12-07"))
    ok(abs(dec["cas"]["central"]["cpa"] - 108.23 * 1.3) < 0.01, "décembre : CPM x 1,3 par défaut")
    ok(any(a.startswith("mois de pic") for a in dec["alertes"]), "décembre sans coef_saison : alerte")
    bf = calculer(dict(ESSAI, debut="2026-11-23", coef_saison=1.66))
    ok(abs(bf["cas"]["central"]["cpa"] - 108.23 * 1.66) < 0.01 and not any(a.startswith("mois de pic") for a in bf["alertes"]),
       "coef_saison explicite respecté, sans alerte")
    ok(any(a.startswith("mois du test inconnu") for a in r["alertes"]), "sans date : saison non contrôlée, signalé")
    ok(calculer(dict(ESSAI, debut="2027-01-11"))["coef_saison"] == 1, "janvier : coefficient 1")
    ok(calculer(dict(ESSAI, debut="2026-10-29"))["coef_saison"] == 1.3, "test du 29/10 au 02/11 : novembre compte")
    z = calculer(dict(ESSAI, tva_pub_pct=0, roas_equilibre=1 / 0.69))["roas_marges"]
    ok(abs(z[0.20] - 1 / 0.49) < 1e-9 and abs(z[-0.20] - 1 / 0.89) < 1e-9, "sans TVA ni frais : ROAS_m = 1 / (CM2 - m)")
    ok(r["roas_marges"][0.20] > 2.6 > r["roas_marges"][-0.20], "échelle ordonnée autour de l'équilibre")
    ok(calculer(dict(ESSAI, roas_equilibre=6))["roas_marges"][0.20] is None, "marge de 20 % au-dessus de la CM2 : inatteignable")
    ok(abs(calculer(dict(ESSAI, panier_ttc=60))["repere_atc_20pct"] - 12) < 1e-9, "repère 20 % du panier")
    # paramètres : pays ciblés, concepts payés, frontière des 300 € inclus
    base = {"budget_ttc": 300, "plafond_ttc": 300, "cpa_max_ht": 20, "pubs": 3, "debut": "2027-02-01",
            "cpm": {"meilleur": 7, "central": 10, "pire": 15}, "ctr": {"meilleur": 1.5, "central": 1.1, "pire": 0.8},
            "cvr": {"meilleur": 2.5, "central": 1.2, "pire": 0.5}}
    x = calculer(dict(base, pays={"FR": 50, "BE": 50}))
    assert abs(x["depense_ht"] - 300 / 1.2 / 1.015) < 1e-9 and "pas un produit" in x["titre"]
    n += 2
    x = calculer(dict(base, pays=["FR", "XX"]))
    assert any("absents de la table" in a for a in x["alertes"])
    n += 1
    x = calculer(dict(base, budget_ttc=100, plafond_ttc=100, frais_pays_pct=3))
    assert x["concepts_payes_pire"] < 3 and any("passer à" in a for a in x["alertes"])
    n += 1
    # marché hors UE : taxe de pub saisie à 0, devise USD, pays US connu de la table
    us = dict(ESSAI, tva_pub_pct=0, devise="USD", pays=["US"])
    x = calculer(us)
    assert not any("tva_pub_pct" in a or "absents de la table" in a for a in x["alertes"])
    assert "USD" in rapport(us, x) and abs(x["depense_ht"] - 150 / 3 * 3) < 1e-9
    assert any("tva_pub_pct non saisie" in a for a in calculer({k: v for k, v in ESSAI.items() if k != "tva_pub_pct"})["alertes"])
    n += 3
    # base de conversion alignée sur pnl.py : sans passage saisi, 85 / 75 / 60 comme clic_session_pct
    sp = {k: v for k, v in ESSAI.items() if k != "passage_clic_vue_pct"}
    x = calculer(sp)["cas"]
    assert abs(x["meilleur"]["cpa"] - 7 * 10 / (1.5 * 0.85 * 2.5)) < 1e-9 and abs(x["pire"]["cpa"] - 15 * 10 / (0.8 * 0.60 * 0.5)) < 1e-9
    assert abs(x["central"]["cpa"] - 10 * 10 / (1.1 * 0.75 * 1.2)) < 1e-9 and "même que pnl.py" in rapport(sp, calculer(sp))
    n += 3
    print("OK (%d contrôles)" % n)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--test":
        test()
    else:
        try:
            entree = lire(sys.argv[1])
            print(rapport(entree, calculer(entree)))
        except (ValueError, json.JSONDecodeError) as err:
            sys.exit("ERREUR : %s" % err)
