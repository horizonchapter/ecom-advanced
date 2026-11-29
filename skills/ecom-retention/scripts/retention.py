"""Contrôles mécaniques d'ecom-retention (stdlib seule).

  python retention.py flows <flows.json>   contrôle des flows (erreurs = à corriger, alertes = à expliquer)
  python retention.py taux <taux.json>     plaintes, désinscriptions, rebonds, contestations (mois et cohorte), retours, LTV de marge
  python retention.py remise --cm2 X --plancher Y --panier Z   remise maximale d'une relance (euros et % du panier)
  python retention.py --test

Conventions du JSON des flows :
- delai_h se compte depuis le déclencheur du flow (pas depuis l'e-mail précédent). Un déclencheur nomme
  un événement (commande_payee, expedition, livraison, paiement_abandonne...), jamais un délai : le délai
  va dans delai_h. Un nom qui contient _plus_ ou _jour_ est signalé (délai compté deux fois).
- offre.remise_max_pct = le % rendu par `retention.py remise` pour le palier (recopié à la main), 0 sans
  remise permise par OFFRE.md (ligne « Relances »).
- Un avis cité porte verbatim + verbatim_source ("boutique" seul accepté) ; un contenu non testé sur
  l'échantillon porte a_valider: true et son flow etat: "eteint". Un chiffre de clients, d'avis ou de note
  porte chiffre_source (Shopify ou appli d'avis, date de lecture).
- Flow actif en base client_existant : filtre_case_cochee: true (case qui annonce la mesure de lecture), ou
  pixel_coupe: true ET mentions_opposition: true (legal-email-sms §1 et §3 c), sinon alerte.
- Transactionnel : « réduction du prix » (encadré de garantie) et « TVA N % » ne comptent pas comme promotion.
- Chaque e-mail : objet, objet_b (second objet), apercu, corps (50 à 120 mots hors transactionnel ; 300 à 900 caractères
  si marche ou langue à mots composés : DE, AT, CH, NL, pays nordiques), bouton ;
- Rareté, compte à rebours et remise écrits dans le texte (FR, EN, DE, ES, IT) : stock_reel, fin_reelle (date et heure
  réelles de fin) et remise_pct exigés. marche DE ou AT : un flow consentement actif porte double_opt_in: true.
  liens (liste d'URL) si l'e-mail en a. Mention de stock seulement avec stock_reel: true ; prix barré ou
  « au lieu de » seulement avec prix_reference (plus bas des 30 jours).
- taux : LTV avec commandes_par_client et fenetre_mois (12, ou 24 pour un produit de saison).
Seuils : references/delivrabilite.md §4, references/sav-retours-litiges.md §5, references/mesure-suivi.md §2
(planchers de volume : HYPOTHÈSE d'opérateur), references/sms.md §1.
"""
import json
import re
import sys

BASES = {"consentement", "client_existant", "transactionnel"}
ABANDONS = {"paiement_abandonne", "panier_abandonne", "navigation_abandonnee"}
INSUF = "VOLUME INSUFFISANT"
# Rareté, chrono et remise annoncés dans le texte, FR, EN, DE, ES, IT (shortcut: formes courantes, la relecture reste).
RARETE = re.compile(r"plus que \d+|ça part vite|ca part vite|derni[eè]res? pi[eè]ces|stock limité|presque épuis|bientôt épuis"
                    r"|only \d+ left|\d+ left in stock|selling fast|almost gone|low stock|limited stock"
                    r"|nur noch \d+|fast ausverkauft|begrenzte[rn]? (?:vorrat|bestand|stückzahl)"
                    r"|s[oó]lo quedan \d+|[uú]ltimas unidades|pocas unidades|quasi esaurit|solo \d+ rimast|ultimi pezzi", re.I)
CHRONO = re.compile(r"\b(?:ends?|expires?|endet|l[äa]uft|termina|scade|finit|expire|se termine)\w*\s+(?:in|en|tra|dans|ab\s+in)\s+\d+\s*"
                    r"(?:min|h\b|hours?|heures?|stunden|minuten|horas?|minutos|ore|minuti)"
                    r"|\b(?:today only|nur heute|aujourd'hui seulement|seulement aujourd'hui|s[oó]lo hoy|solo oggi)\b", re.I)
REMISE_TXT = re.compile(r"\d+\s*%\s*(?:off\b|rabatt|nachlass|de descuento|di sconto|de r[ée]duction|de remise|sconto)"
                        r"|-\s?\d+\s?%", re.I)
MARCHES_DOI = {"DE", "AT"}  # double opt-in exigé en pratique pour l'e-mail de prospection (references/legal-email-sms.md)
SOLDES = re.compile(r"\bsoldes?\b", re.I)
PRIX_BARRE = re.compile(r"au lieu de|prix barré|~~", re.I)
# shortcut: repère les signes courants d'une promotion, pas toutes les formes ; la relecture humaine reste
PROMO_TXT = re.compile(r"code promo|\bcode\s+[A-Z0-9]{3,}\b|\d+\s*%|réduction|\bpromo\b|offre spéciale", re.I)
# mentions légales obligatoires qui ressemblent à une promotion (encadré de garantie, TVA) : retirées avant PROMO_TXT
LEGAL_OK = re.compile(r"réduction du prix|TVA\s*(?:à\s*|de\s*)?\d+(?:[,.]\d+)?\s*%", re.I)
LIEN_PRODUIT = re.compile(r"/(products|collections)/")
# chiffre de preuve sociale (clients, avis, note) : doit venir de Shopify ou de l'appli d'avis le jour de l'envoi
CHIFFRE_PREUVE = re.compile(r"\b\d[\d  .]*\s*(?:clients?|avis|acheteurs?|commandes)\b|\b\d[,.]\d\s*(?:/\s*5|étoiles?)", re.I)


def lire_heure(h):
    """'9:00' ou '09:00' -> minutes ; None si le format est invalide."""
    morceaux = str(h).split(":")
    if len(morceaux) != 2 or not all(m.strip().isdigit() for m in morceaux):
        return None
    hh, mm = int(morceaux[0]), int(morceaux[1])
    return hh * 60 + mm if hh < 24 and mm < 60 else None


def controle_flows(data):
    err, ale = [], []
    remise_max = data.get("offre", {}).get("remise_max_pct", 0)
    # règles de marché lues dans l'entrée (references/marches.md) : jamais un pays par défaut
    sms = data.get("sms", {})
    mot_stop = sms.get("mot_stop", "STOP")
    debut, fin = sms.get("plage", ["08:00", "21:30"])
    debut, fin = lire_heure(debut), lire_heure(fin)
    compose = (str(data.get("marche", "")).upper() in {"DE", "AT", "CH", "NL", "SE", "DK", "NO", "FI"}
               or str(data.get("langue", "")).lower() in {"de", "nl", "sv", "da", "no", "nb", "fi"})
    if not data.get("marche"):
        ale.append("marche absent : pays de vente non écrit, plage SMS, mot de désinscription et base légale non contrôlés pour un marché précis (references/marches.md)")
    for f in data.get("flows", []):
        fid = f.get("id", "?")
        for champ in ("declencheur", "sortie", "base"):
            if not f.get(champ):
                err.append(f"{fid} : champ '{champ}' manquant")
        if re.search(r"_(plus|jour)_", f.get("declencheur", "")):
            ale.append(f"{fid} : le déclencheur '{f['declencheur']}' contient un délai ; mettre l'événement seul et le délai dans delai_h")
        if f.get("base") and f["base"] not in BASES:
            err.append(f"{fid} : base '{f['base']}' inconnue ({', '.join(sorted(BASES))})")
        if (f.get("base") == "client_existant" and f.get("etat") != "eteint"
                and not (f.get("filtre_case_cochee") or (f.get("pixel_coupe") and f.get("mentions_opposition")))):
            ale.append(f"{fid} : client existant dans un flow actif sans filtre_case_cochee, ni pixel_coupe et mentions_opposition à true (legal-email-sms §1 et §3 c)")
        if (str(data.get("marche", "")).upper() in MARCHES_DOI and f.get("base") == "consentement"
                and f.get("etat") != "eteint" and not f.get("double_opt_in")):
            err.append(f"{fid} : marché {data['marche']} : e-mail de prospection sans double_opt_in: true (case cochée puis lien de confirmation, preuve gardée ; legal-email-sms.md, Allemagne et Autriche)")
        emails = f.get("emails", [])
        if not emails:
            err.append(f"{fid} : aucun message")
            continue
        remises = [m.get("remise_pct", 0) for m in emails]
        avec = [r for r in remises if r > 0]
        if len(avec) > 1:
            err.append(f"{fid} : remise dans {len(avec)} messages (une seule permise)")
        if avec and remises[-1] == 0:
            err.append(f"{fid} : remise ailleurs que sur le dernier message")
        if any(r > remise_max for r in remises):
            err.append(f"{fid} : remise au-dessus de remise_max_pct d'OFFRE.md ({remise_max} %)")
        if f.get("declencheur") in ABANDONS:
            if emails[0].get("delai_h", 0) > 4:
                ale.append(f"{fid} : premier rappel après 4 h")
            if emails[-1].get("delai_h", 0) > 72:
                ale.append(f"{fid} : dernier rappel après 72 h")
            if f.get("base") == "transactionnel":
                err.append(f"{fid} : un abandon n'est pas transactionnel (UE : FAQ CNIL du 22/07/2026 pour la France ; hors UE, base écrite dans legal par pays)")
            if f.get("sortie") != "achat":
                err.append(f"{fid} : un abandon sort à l'achat (sortie = achat)")
        if f.get("base") != "transactionnel":
            delais = [m.get("delai_h", 0) for m in emails]
            for i in range(1, len(delais)):
                if delais[i] - delais[i - 1] < 24:
                    ale.append(f"{fid}-{i + 1} : moins de 24 h après le message précédent (règle des 24 h)")
        for i, m in enumerate(emails, 1):
            mid = f"{fid}-{i}"
            canal = m.get("canal", "email")
            if m.get("verbatim") and m.get("verbatim_source") != "boutique":
                err.append(f"{mid} : avis cité qui ne vient pas d'un acheteur de la boutique (verbatim_source = boutique exigé)")
            if m.get("a_valider") and f.get("etat") != "eteint":
                err.append(f"{mid} : contenu à valider sur l'échantillon dans un flow actif (etat = eteint tant qu'il n'est pas validé)")
            texte = " ".join(str(m.get(k, "")) for k in ("objet", "objet_b", "apercu", "corps"))
            if re.search(r"non port[ée]", texte, re.I):
                ale.append(f"{mid} : « non portée » comme condition de retour ; phrase sûre de sav-retours-litiges §3")
            if SOLDES.search(texte):
                err.append(f"{mid} : « soldes » interdit sans stock acheté et payé (campagnes-segments §3)")
            if RARETE.search(texte) and not m.get("stock_reel"):
                err.append(f"{mid} : mention de stock sans variable du vrai stock (stock_reel)")
            if CHRONO.search(texte) and not m.get("fin_reelle"):
                err.append(f"{mid} : compte à rebours ou « aujourd'hui seulement » sans fin_reelle (date et heure réelles de fin de l'offre)")
            if REMISE_TXT.search(LEGAL_OK.sub(" ", texte)) and not m.get("remise_pct"):
                err.append(f"{mid} : remise annoncée dans le texte sans remise_pct déclaré (plafonné par remise_max_pct d'OFFRE.md)")
            if (PRIX_BARRE.search(texte) or m.get("prix_barre")) and not m.get("prix_reference"):
                err.append(f"{mid} : prix barré sans prix de référence des 30 jours (prix_reference)")
            if CHIFFRE_PREUVE.search(texte) and not m.get("chiffre_source"):
                ale.append(f"{mid} : chiffre de clients, d'avis ou de note sans chiffre_source (Shopify ou appli d'avis, lu le jour de l'envoi)")
            if f.get("base") == "transactionnel":
                liens = " ".join(m.get("liens", []))
                if m.get("promo") or m.get("remise_pct", 0) or PROMO_TXT.search(LEGAL_OK.sub(" ", texte)) or LIEN_PRODUIT.search(liens):
                    err.append(f"{mid} : promotion ou produit poussé dans un message transactionnel")
            if canal == "email":
                objet = m.get("objet", "")
                if not objet:
                    err.append(f"{mid} : objet manquant")
                if re.match(r"\s*(re|fwd?|tr)\s*:", objet, re.I):
                    err.append(f"{mid} : objet « Re: / Fwd: » trompeur")
                if "!!" in objet or re.search(r"\b[A-ZÀ-Ý]{4,}\b.*\b[A-ZÀ-Ý]{4,}\b", objet):
                    err.append(f"{mid} : majuscules en série ou « !! » dans l'objet")
                if len(objet) > 45:
                    ale.append(f"{mid} : objet de {len(objet)} caractères (45 visés)")
                if not m.get("objet_b"):
                    ale.append(f"{mid} : un seul objet (deux livrés, le second à tester plus tard)")
                if not m.get("apercu"):
                    ale.append(f"{mid} : texte d'aperçu manquant")
                corps = m.get("corps", "")
                mots = len(corps.split())
                if not corps:
                    ale.append(f"{mid} : corps manquant (texte prêt à coller)")
                # langue à mots composés (allemand, néerlandais, nordiques) : moins de mots pour la même longueur, on compte les caractères
                elif f.get("base") != "transactionnel" and compose and not 300 <= len(corps) <= 900:
                    ale.append(f"{mid} : corps de {len(corps)} caractères (300 à 900 visés, langue à mots composés)")
                elif f.get("base") != "transactionnel" and not compose and not 50 <= mots <= 120:
                    ale.append(f"{mid} : corps de {mots} mots (50 à 120 visés)")
                if not m.get("bouton"):
                    err.append(f"{mid} : aucun bouton")
            elif canal == "sms":
                corps = m.get("corps", "")
                if f.get("base") != "transactionnel" and mot_stop.upper() not in corps.upper():
                    err.append(f"{mid} : SMS marketing sans « {mot_stop} »")
                minutes, jour = lire_heure(m.get("heure", "12:00")), m.get("jour", "lun")
                if minutes is None:
                    err.append(f"{mid} : heure '{m.get('heure')}' illisible (format HH:MM)")
                elif f.get("base") != "transactionnel":
                    if minutes < debut or minutes > fin:
                        err.append(f"{mid} : SMS hors de la plage du marché ({sms.get('plage', ['08:00', '21:30'])[0]} - {sms.get('plage', ['08:00', '21:30'])[1]}, heure locale du destinataire)")
                    elif minutes < 10 * 60 or minutes > 20 * 60 or jour == "dim":
                        ale.append(f"{mid} : SMS hors de la plage prudente (lun-sam 10 h - 20 h)")
                if len(corps) > 160:
                    ale.append(f"{mid} : SMS de {len(corps)} caractères (compte double)")
            else:
                err.append(f"{mid} : canal '{canal}' inconnu")
    return err, ale


def pct(a, b):
    return round(100.0 * a / b, 2) if b else None


def seuil(val, alerte, arret):
    if val is None:
        return "INCONNU"
    return "ROUGE" if val >= arret else "ALERTE" if val >= alerte else "vert"


def taux_envoi(n, envois, alerte, arret, n_alerte, n_rouge):
    """Sous 1 000 envois, on juge le nombre absolu, pas le taux (plancher HYPOTHÈSE)."""
    p = pct(n, envois)
    if p is None or envois >= 1000:
        return p, seuil(p, alerte, arret)
    return p, "ROUGE" if n >= n_rouge else "ALERTE" if n >= n_alerte else "vert" if n == 0 else INSUF


def taux_contestations(n, transactions):
    """Taux jugé seulement à partir de 3 contestations ET 100 transactions par carte (plancher HYPOTHÈSE) ;
    en dessous, chaque contestation se lit une par une, quel que soit le taux."""
    p = pct(n, transactions)
    if p is None:
        return p, "INCONNU"
    if n == 0:
        return p, "vert"
    if n < 3 or transactions < 100:
        return p, INSUF + " (lire chaque contestation une par une)"
    return p, seuil(p, 0.5, 1.0)


def calcul_taux(d):
    r = {}
    e = d.get("envois", 0)
    r["plaintes_pct"] = taux_envoi(d.get("plaintes", 0), e, 0.1, 0.3, 2, 3)
    r["desinscriptions_pct"] = taux_envoi(d.get("desinscriptions", 0), e, 0.3, 0.5, 3, 6)
    r["rebonds_durs_pct"] = taux_envoi(d.get("rebonds_durs", 0), e, 1, 2, 10, 20)
    r["litiges_mois_pct"] = taux_contestations(d.get("litiges_mois", 0), d.get("transactions_carte_mois", 0))
    if "cohorte_transactions_carte" in d:  # contestations reçues à ce jour sur les transactions du mois de la cohorte
        r["litiges_cohorte_pct"] = taux_contestations(d.get("cohorte_contestations", 0), d["cohorte_transactions_carte"])
    livrees = d.get("commandes_livrees_mois", d.get("commandes_mois", 0))
    ret = pct(d.get("retours_mois", 0), livrees)
    prov = d.get("provision_retours_pct")
    if ret is None or prov is None:
        r["retours_pct"] = (ret, "INCONNU")
    elif livrees < 30:
        r["retours_pct"] = (ret, INSUF)
    else:
        r["retours_pct"] = (ret, "ALERTE" if ret > prov else "vert")
    if "cm2_moyen" in d:
        k = d.get("commandes_par_client", 1)  # 1 tant qu'aucune cohorte de 6 mois n'est lue
        cout = d.get("remises_retention_par_client", 0) + d.get("couts_outils_sms_par_client", 0)
        fen = d.get("fenetre_mois")
        if "commandes_par_client" not in d:
            etat = "HYPOTHÈSE 1 commande"
        elif fen in (12, 24):
            etat = f"mesurée sur {fen} mois"
        else:
            etat = "fenetre_mois manquant (12, ou 24 pour un produit de saison)"
        r["ltv_marge_eur"] = (round(d["cm2_moyen"] * k - cout, 2), etat)
    return r


def remise_max(cm2, plancher, panier):
    eur = round(max(0.0, cm2 - plancher), 2)
    return eur, (round(100 * eur / panier, 1) if panier else 0.0)


def test():
    c = " ".join(["mot"] * 60)  # corps de 60 mots
    ok = {"marche": "FICTIF", "offre": {"remise_max_pct": 10}, "flows": [{"id": "A3", "declencheur": "paiement_abandonne", "base": "consentement", "sortie": "achat",
          "emails": [{"delai_h": 1, "objet": "Ton panier t'attend", "objet_b": "b", "apercu": "x", "corps": c, "bouton": "y"},
                     {"delai_h": 60, "objet": "Une question", "objet_b": "b", "apercu": "x", "corps": c, "bouton": "y", "remise_pct": 10}]}]}
    assert controle_flows(ok) == ([], [])
    assert any("marche absent" in x for x in controle_flows({k: v for k, v in ok.items() if k != "marche"})[1])  # pas de pays par défaut
    sm = {"marche": "FICTIF", "sms": {"mot_stop": "ARRET", "plage": ["09:00", "20:00"]}, "flows": [{"id": "S", "declencheur": "livraison", "base": "consentement",
          "sortie": "achat", "emails": [{"canal": "sms", "id": "S1", "corps": "Avis ? ARRET pour stop", "heure": "08:30", "jour": "mar"}]}]}
    e_sms, _ = controle_flows(sm)
    assert any("hors de la plage du marché" in x for x in e_sms) and not any("sans" in x for x in e_sms)
    mauvais = {"marche": "FICTIF", "flows": [{"id": "X", "declencheur": "panier_abandonne", "base": "transactionnel", "sortie": "achat",
               "emails": [{"delai_h": 6, "objet": "RE: TON PANIER EXPIRE!!", "remise_pct": 5}, {"delai_h": 80, "objet": "a", "bouton": "b", "remise_pct": 10}]}]}
    e, a = controle_flows(mauvais)
    joint = " ".join(e)
    for attendu in ("une seule", "remise_max", "pas transactionnel", "Re: / Fwd:", "majuscules", "aucun bouton", "promotion"):
        assert attendu in joint, attendu
    assert any("4 h" in x for x in a) and any("72 h" in x for x in a)
    # délai compté deux fois, et 23 h entre deux relances
    double = {"marche": "FICTIF", "flows": [{"id": "A5", "declencheur": "livraison_plus_5j", "base": "client_existant", "sortie": "avis_laisse",
              "emails": [{"delai_h": 1, "objet": "a", "apercu": "b", "bouton": "c"}, {"delai_h": 24, "objet": "a", "apercu": "b", "bouton": "c"}]}]}
    _, a = controle_flows(double)
    assert any("contient un délai" in x for x in a) and any("24 h" in x for x in a)
    # avis d'un autre vendeur, conseil non validé dans un flow actif, « non portée »
    avis = {"marche": "FICTIF", "flows": [{"id": "B1", "declencheur": "inscription", "base": "consentement", "sortie": "achat",
            "emails": [{"delai_h": 48, "objet": "a", "apercu": "b", "bouton": "c", "verbatim": "Top", "verbatim_source": "amazon",
                        "a_valider": True, "corps": "Retour sous 15 jours, non portée."}]}]}
    e, a = controle_flows(avis)
    assert any("acheteur de la boutique" in x for x in e) and any("flow actif" in x for x in e) and any("non portée" in x for x in a)
    avis["flows"][0].update(etat="eteint")
    avis["flows"][0]["emails"][0].update(verbatim_source="boutique", objet_b="d", corps="Tu peux l'essayer comme en magasin. " + c)
    assert controle_flows(avis) == ([], [])
    # un seul objet, corps manquant ou trop long, sortie d'abandon, soldes, rareté, prix barré
    r = {"marche": "FICTIF", "flows": [{"id": "B2", "declencheur": "panier_abandonne", "base": "consentement", "sortie": "envoi_unique",
         "emails": [{"delai_h": 2, "objet": "a", "apercu": "b", "bouton": "c"},
                    {"delai_h": 28, "objet": "Soldes d'hiver", "objet_b": "x", "apercu": "Plus que 3 en stock",
                     "corps": "29 € au lieu de 39 € " + " ".join(["mot"] * 130), "bouton": "c"}]}]}
    e, a = controle_flows(r)
    joint = " ".join(e + a)
    for attendu in ("sortie = achat", "soldes", "stock", "prix de référence", "un seul objet", "corps manquant", "mots (50 à 120"):
        assert attendu in joint, attendu
    r["flows"][0]["emails"][1].update(stock_reel=True, prix_reference=39, objet="Ton panier", apercu="b")
    assert not any("stock" in x or "référence" in x for x in controle_flows(r)[0])
    # transactionnel : promotion repérée dans le texte ou un lien produit, sans drapeau promo
    t1 = {"marche": "FICTIF", "flows": [{"id": "A1", "declencheur": "commande_payee", "base": "transactionnel", "sortie": "envoi_unique",
          "emails": [{"delai_h": 0, "objet": "a", "objet_b": "b", "apercu": "c", "bouton": "d", "corps": "Merci. -10 % avec le code HIVER10."}]}]}
    assert any("transactionnel" in x for x in controle_flows(t1)[0])
    t1["flows"][0]["emails"][0].update(corps="Merci, ta commande est confirmée.", liens=["https://x.fr/products/article"])
    assert any("transactionnel" in x for x in controle_flows(t1)[0])
    t1["flows"][0]["emails"][0].update(liens=["https://x.fr/account/orders/1"])
    assert controle_flows(t1) == ([], [])
    # encadré légal de garantie et TVA dans A1 : pas une promotion (faux positif corrigé en 0.4.0)
    t1["flows"][0]["emails"][0].update(corps="Total 39,99 € dont TVA 20 %. En cas de défaut : réparation, remplacement, réduction du prix ou remboursement.")
    assert controle_flows(t1) == ([], [])
    t1["flows"][0]["emails"][0].update(corps="Total 39,99 € dont TVA 20 %. -10 % sur ta prochaine commande.")
    assert any("transactionnel" in x for x in controle_flows(t1)[0])
    # client existant dans un flow actif : filtre case cochée, ou pixel coupé ET mentions d'opposition
    av = {"marche": "FICTIF", "flows": [{"id": "A5", "declencheur": "livraison", "base": "client_existant", "sortie": "avis_laisse",
           "emails": [{"delai_h": 120, "objet": "a", "objet_b": "b", "apercu": "c", "bouton": "d", "corps": c}]}]}
    assert any("client existant" in x for x in controle_flows(av)[1])
    av["flows"][0].update(pixel_coupe=True)
    assert any("client existant" in x for x in controle_flows(av)[1])
    av["flows"][0].update(mentions_opposition=True)
    assert controle_flows(av) == ([], [])
    av["flows"][0] = {k: v for k, v in av["flows"][0].items() if k not in ("pixel_coupe", "mentions_opposition")}
    av["flows"][0].update(filtre_case_cochee=True)
    assert controle_flows(av) == ([], [])
    # chiffre de preuve sociale sans source
    av["flows"][0]["emails"][0].update(corps="Déjà 2 400 clients et une note de 4,8/5. " + c)
    assert any("chiffre_source" in x for x in controle_flows(av)[1])
    av["flows"][0]["emails"][0].update(chiffre_source="appli d'avis, 2026-11-28")
    assert controle_flows(av) == ([], [])
    sms = {"marche": "FICTIF", "flows": [{"id": "S", "declencheur": "paiement_abandonne", "base": "consentement", "sortie": "achat",
           "emails": [{"canal": "sms", "corps": "Marque : ton lot t'attend", "heure": "22:00", "jour": "dim"}]}]}
    e, _ = controle_flows(sms)
    assert any("STOP" in x for x in e) and any("plage du marché" in x for x in e)
    sms["flows"][0]["emails"][0].update(corps="Marque : ton lot t'attend. STOP au 36xxx", heure="09:00", jour="dim")
    e, a = controle_flows(sms)
    assert e == [] and any("prudente" in x for x in a)
    sms["flows"][0]["emails"][0].update(heure="9:00")  # heure sans zéro : acceptée
    assert controle_flows(sms)[0] == []
    sms["flows"][0]["emails"][0].update(heure="9h")
    assert any("illisible" in x for x in controle_flows(sms)[0])
    t = calcul_taux({"envois": 1000, "plaintes": 2, "desinscriptions": 6, "rebonds_durs": 5, "litiges_mois": 1,
                     "transactions_carte_mois": 150, "retours_mois": 9, "commandes_mois": 100, "provision_retours_pct": 5, "cm2_moyen": 12.5})
    assert t["plaintes_pct"] == (0.2, "ALERTE") and t["desinscriptions_pct"] == (0.6, "ROUGE")
    assert t["rebonds_durs_pct"] == (0.5, "vert") and t["litiges_mois_pct"] == (0.67, INSUF + " (lire chaque contestation une par une)")
    assert t["retours_pct"] == (9.0, "ALERTE") and t["ltv_marge_eur"] == (12.5, "HYPOTHÈSE 1 commande")
    assert calcul_taux({})["litiges_mois_pct"] == (None, "INCONNU")
    # planchers de volume
    petit = calcul_taux({"envois": 200, "plaintes": 1, "desinscriptions": 2, "litiges_mois": 1, "transactions_carte_mois": 20,
                         "retours_mois": 1, "commandes_livrees_mois": 10, "provision_retours_pct": 5})
    assert petit["plaintes_pct"] == (0.5, INSUF) and petit["desinscriptions_pct"] == (1.0, INSUF)
    assert petit["litiges_mois_pct"][1].startswith(INSUF) and petit["retours_pct"] == (10.0, INSUF)
    assert calcul_taux({"envois": 200, "plaintes": 2})["plaintes_pct"][1] == "ALERTE"
    # moins de 3 contestations : une par une, même au-dessus de 100 transactions (1/140 = 0,71 %)
    assert calcul_taux({"litiges_mois": 1, "transactions_carte_mois": 140})["litiges_mois_pct"][1].startswith(INSUF)
    assert calcul_taux({"litiges_mois": 2, "transactions_carte_mois": 150})["litiges_mois_pct"][1].startswith(INSUF)
    assert calcul_taux({"litiges_mois": 3, "transactions_carte_mois": 500})["litiges_mois_pct"] == (0.6, "ALERTE")
    assert calcul_taux({"litiges_mois": 3, "transactions_carte_mois": 150})["litiges_mois_pct"] == (2.0, "ROUGE")
    # cohorte saisonnière : janvier presque sans ventes, décembre jugé sur ses propres transactions
    s = calcul_taux({"litiges_mois": 3, "transactions_carte_mois": 110, "cohorte_contestations": 3, "cohorte_transactions_carte": 900})
    assert s["litiges_mois_pct"][1] == "ROUGE" and s["litiges_cohorte_pct"] == (0.33, "vert")
    ltv = calcul_taux({"cm2_moyen": 15.0, "commandes_par_client": 1.2, "fenetre_mois": 24, "remises_retention_par_client": 1.0, "couts_outils_sms_par_client": 0.5})
    assert ltv["ltv_marge_eur"] == (16.5, "mesurée sur 24 mois")
    assert calcul_taux({"cm2_moyen": 15.0, "commandes_par_client": 1.2})["ltv_marge_eur"][1].startswith("fenetre_mois manquant")
    assert remise_max(15.0, 11.0, 39.99) == (4.0, 10.0) and remise_max(8.0, 10.0, 24.99) == (0.0, 0.0)
    # TEST-85 : fausse rareté, faux chrono et remise non déclarée en EN et DE ; double opt-in DE et AT ; longueur en caractères
    def flux(marche, corps, **extra):
        return {"marche": marche, "offre": {"remise_max_pct": 0}, "flows": [{"id": "A3", "declencheur": "paiement_abandonne",
                "base": "consentement", "sortie": "achat", **extra, "emails": [{"delai_h": 1, "objet": "a", "objet_b": "b",
                "apercu": "c", "bouton": "d", "corps": corps}]}]}
    for m, t in (("GB", "Only 3 left in stock, offer ends in 10 minutes, 20% off today. " + c),
                 ("DE", "Nur noch 3 auf Lager, Angebot endet in 10 Minuten, 20% Rabatt. " + c * 3),
                 ("FR", "Plus que 3 en stock, l'offre expire dans 10 minutes, 20 % de réduction. " + c)):
        e = " ".join(controle_flows(flux(m, t, double_opt_in=True))[0])
        assert "stock" in e and "compte à rebours" in e and "remise annoncée" in e, (m, e)
    assert any("double_opt_in" in x for x in controle_flows(flux("AT", c * 3))[0])
    assert not any("double_opt_in" in x for x in controle_flows(flux("GB", c))[0])
    assert controle_flows(flux("DE", "Wir haben Ihren Warenkorb gespeichert. " * 12, double_opt_in=True)) == ([], [])  # 48 mots, 480 caractères
    assert any("caractères" in x for x in controle_flows(flux("DE", "Kurz.", double_opt_in=True))[1])
    print("test OK")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--test":
        test()
        return 0
    if argv[0] == "remise":
        opts = dict(zip(argv[1::2], argv[2::2]))
        try:
            eur, p = remise_max(float(opts["--cm2"]), float(opts["--plancher"]), float(opts["--panier"]))
        except (KeyError, ValueError):
            print("usage : remise --cm2 X --plancher Y --panier Z (euros)")
            return 2
        print(f"remise maximale : {eur} € soit {p} % du panier (remise_max_pct = {p})" + ("" if eur else " : aucune remise, la relance répond à l'objection"))
        return 0
    if argv[0] in ("flows", "taux") and len(argv) == 2:
        with open(argv[1], encoding="utf-8") as fh:
            data = json.load(fh)
        if argv[0] == "flows":
            e, a = controle_flows(data)
            for x in e:
                print("ERREUR  " + x)
            for x in a:
                print("ALERTE  " + x)
            print(f"{len(e)} erreur(s), {len(a)} alerte(s)")
            return 1 if e else 0
        for k, (v, etat) in calcul_taux(data).items():
            print(f"{k:22} {'INCONNU' if v is None else v:>8}  {etat}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
