#!/usr/bin/env python3
"""Contrôle d'un flux produit avant Merchant Center (ecom-google 0.4.0, révision du 2026-11-28, nuit).

Lit un export CSV de Shopify (Produits > Exporter ; anciens en-têtes « Handle,
Variant Price... » ou nouveaux « URL handle, Price, Barcodes... », les deux acceptés)
ou un flux Google (colonnes id, title, brand, gtin, mpn, price...) et liste, ligne par
ligne, ce qu'il faut corriger.
Aucun appel réseau, aucune écriture : le fichier lu n'est jamais modifié.

Usage :
  python controle_flux.py export.csv          tableau Markdown sur la sortie standard
  python controle_flux.py --test              contrôles intégrés, affiche OK
Code de sortie : 0 = aucun BLOQUANT, 1 = au moins un BLOQUANT, 2 = fichier illisible.
Règles lues le 2026-11-28 sur support.google.com (title 6324415, gtin 6324461,
identifier_exists 6324478, age_group 6324463, gender 6324479, sale_price 6324471,
mpn 6324482, multipack 6324488, image_link 6324350, prix comparé de l'appli Shopify
15474557, annotations de solde 9017019, abus du réseau 6150118) ; en-têtes de l'export
Shopify lus sur help.shopify.com (using-csv) le 2026-11-28 ;
à revérifier avant le 2027-05-28.
"""
import csv
import io
import re
import sys

ALIAS = {
    "id": ["id", "Variant SKU", "SKU"],
    "handle": ["Handle", "URL handle", "item_group_id"],
    "title": ["title", "Title"],
    "brand": ["brand", "Vendor"],
    "status": ["Status"],
    "gtin": ["gtin", "Variant Barcode", "Barcodes", "Barcode"],
    "mpn": ["mpn", "Google Shopping / MPN"],
    "price": ["price", "Variant Price"],
    "compare": ["Variant Compare At Price", "Compare-at price"],
    "sale_price": ["sale_price"],
    "sale_dates": ["sale_price_effective_date"],
    "category": ["google_product_category", "Google Shopping / Google Product Category",
                 "Google: Google Product Category"],
    # Taxonomie Shopify (taxe US, catégorie de la boutique) : jamais la catégorie Google.
    "shop_cat": ["Product Category"],
    "no_id": ["identifier_exists", "Google Shopping / Custom Product", "Google: Custom Product"],
    "age_group": ["age_group", "Google Shopping / Age Group", "Google: Age Group"],
    "gender": ["gender", "Google Shopping / Gender", "Google: Gender"],
    # shortcut: en-tête de métachamp de couleur INCONNU (aucun export réel lu) ; tout en-tête
    # « ...colo(u)r/couleur... (product.metafields...) » est aussi pris, voir colonnes().
    "color": ["color", "Google: Color"],
    "multipack": ["multipack", "Google: Multipack"],
    "image": ["image_link", "Image Src", "Product image URL"],
    "opt1": ["Option1 Value"],
    "opt_names": ["Option1 Name", "Option2 Name", "Option3 Name"],
}
# Champs du produit que Shopify n'écrit que sur la 1re ligne d'un handle.
PRODUIT = ["title", "brand", "status", "category", "shop_cat", "no_id", "age_group", "gender", "image", "opt_names"]

# Un « % » ou un « -N » n'est une promo que dans le contexte d'une remise (« 100% coton », « lot - 2 » passent).
PROMO = re.compile(
    r"\b(promo\w*|soldes?|r[ée]duction|remise|offerte?s?|gratuite?s?|livraison|exp[ée]di\w*|"
    r"black\s*friday|cyber\s*monday|meilleur\s+prix|pas\s+cher|d[ée]stockage|free\s+shipping|discount)\b"
    r"|\d+(?:[.,]\d+)?\s*(?:€|eur\b|euros?\b)"
    r"|-\s?\d+\s?%|\d+\s?%\s?(?:de\s)?(?:r[ée]duc\w*|remise|off\b)", re.I)
# Allégations de santé ou de soin (motif n°1 de refus d'un cosmétique ou d'un produit de bien-être), EN, DE, FR, ES, IT.
# shortcut: liste courte d'opérateur (HYPOTHÈSE), à compléter quand un refus réel cite un autre mot.
SANTE = re.compile(
    r"\b(cures?|heals?|healing|treats?|treatment|anti[\s-]?(?:ag(?:e)?ing|wrinkles?|acne|aging)|wrinkles?|"
    r"weight\s*loss|fat\s*burn\w*|detox\w*|(?:pain|anxiety|stress)\s*relief|clinically\s+proven|miracle|"
    r"heil\w*|anti[\s-]?falten|falten\w*|abnehm\w*|schmerz\w*|klinisch\s+(?:getestet|bewiesen)|wunder\w*|entgift\w*|"
    r"gu[ée]ri\w*|soigne\w*|anti[\s-]?(?:[âa]ge|rides)|rides|minceur|perte\s+de\s+poids|cliniquement|miracul\w*|"
    r"cura\w*|antiarrugas|arrugas|adelgaz\w*|milagro\w*|rughe|antirughe|dimagr\w*|miracol\w*)\b", re.I)
# Promesse de résultat à prouver (effacer, immédiat, définitif) : avertissement, pas un refus sûr.
RESULTAT = re.compile(
    r"\b(remover|eliminat\w*|erase\w*|instant\w*|permanent\w*|entfern\w*|beseitig\w*|sofort\w*|dauerhaft\w*|"
    r"[ée]limin\w*|efface\w*|imm[ée]diat\w*|d[ée]finiti\w*|elimina\w*|instant[áa]ne\w*)\b", re.I)
MOTS_VIDES = {"pour", "avec", "sans", "with", "from", "your", "pack", "für", "fuer", "und", "mit", "ohne", "para", "con",
              "senza", "dans", "lot"}
SYMBOLE_FORT = re.compile(r"[!★☆✓✔❤♥→#*™®©]")
SEPARATEUR = re.compile(r"[|·•]")
LOT = re.compile(r"\b(lot|duo|trio|bande|pack|multipack)\b|^\s*\d+\s*$|\b\d+\s*(x|pi[eè]ces?|paires?|bougies?|unit[ée]s?)\b", re.I)
VETEMENT_IDS = {"166", "167", "184", "187", "1604", "1786", "5192", "5193", "5194"}
SANS_VARIANTE = {"", "default title"}
UNITE = re.compile(r"^\s*(solo|unit[ée]|1|x\s?1|1\s?x)\s*$", re.I)  # l'unité d'un menu « Lot » n'est pas un lot


def gtin_probleme(code):
    """Renvoie None si le GTIN est valable, sinon la raison (règles de l'aide 6324461)."""
    if "e+" in code.lower():
        return "GTIN abîmé par un tableur (notation 6,97E+12) : reprendre l'export brut de Shopify"
    if not code.isdigit() or len(code) not in (8, 12, 13, 14):
        return "GTIN de longueur ou de caractères invalides (8, 12, 13 ou 14 chiffres)"
    corps, cle = code[:-1], int(code[-1])
    somme = sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(corps)))
    if (10 - somme % 10) % 10 != cle:
        return "clé de contrôle fausse : code mal recopié ou inventé"
    # Préfixes lus sur la forme à 13 chiffres (un GTIN-14 perd son indicateur, un UPC-12 gagne un 0).
    z = code[1:] if len(code) == 14 else code.zfill(13)
    if len(code) > 8 and (z[0] == "2" or z[:2] in ("02", "04", "05", "98", "99")):
        return "préfixe réservé (usage interne en magasin ou coupon) : pas un vrai GTIN"
    return None


def colonnes(entetes):
    trouve = {}
    bas = {h.strip().lower(): h for h in entetes}
    for cle, alias in ALIAS.items():
        noms = []
        for a in alias:
            a = a.lower()
            noms += [h for b, h in bas.items() if b == a or b.startswith(a + " (")]
        if noms:
            trouve[cle] = noms
    meta = [h for h in entetes if "metafields" in h.lower() and re.search(r"colou?r|couleur", h, re.I)]
    if meta:
        trouve.setdefault("color", []).extend(meta)
    return trouve


def valeur(ligne, cols, cle):
    vals = [(ligne.get(h) or "").strip() for h in cols.get(cle, [])]
    if cle == "opt_names":
        return " ".join(vals)
    return next((v for v in vals if v), "")


def est_vetement(cat):
    c = cat.lower()
    m = re.match(r"\s*(\d+)", c)
    return "apparel" in c or "vêtements" in c or bool(m and m.group(1) in VETEMENT_IDS)


def controler(texte):
    lecteur = csv.DictReader(io.StringIO(texte.lstrip("﻿")))
    cols = colonnes(lecteur.fieldnames or [])
    if "title" not in cols and "handle" not in cols:
        raise ValueError("colonnes inconnues : ni 'title' ni 'Handle' (export Shopify ou flux Google attendu)")
    shopify = "handle" in cols and any(h.strip().lower() in ("handle", "url handle") for h in cols["handle"])
    lignes, memo, gtins, ignores, offres = [], {}, {}, {}, {}
    for n, ligne in enumerate(lecteur, start=2):
        r = {c: valeur(ligne, cols, c) for c in ALIAS}
        if shopify:
            base = memo.setdefault(r["handle"], {})
            for c in PRODUIT:
                if r[c]:
                    base.setdefault(c, r[c])
                else:
                    r[c] = base.get(c, "")
            if not r["price"] and not r["opt1"]:
                continue  # ligne d'image seule dans l'export Shopify
        if r["status"] and r["status"].lower() != "active":
            ignores.setdefault(r["handle"] or f"ligne {n}", (n, r["status"]))
            continue  # brouillon ou archivé : l'appli Google ne l'envoie pas
        ident = r["id"] or r["handle"] or f"ligne {n}"
        pb = []

        def ajoute(gravite, quoi, faire):
            pb.append((n, ident, gravite, quoi, faire))

        t = r["title"]
        variante = r["opt1"] if r["opt1"].lower() not in SANS_VARIANTE and not UNITE.match(r["opt1"]) else ""
        lot = bool(variante and (LOT.search(variante) or LOT.search(r["opt_names"])))
        if not t:
            ajoute("BLOQUANT", "titre vide", "écrire le titre (flux-produit.md §3)")
        else:
            if len(t) > 150:
                ajoute("BLOQUANT", f"titre de {len(t)} caractères (150 au plus)", "couper ; les 70 premiers portent le sens")
            elif len(t) < 70:
                # 150 est un plafond, pas une cible (flux-produit.md §3) : on vérifie, on ne remplit pas.
                ajoute("AVERTISSEMENT", f"titre de {len(t)} caractères (moins de 70)", "vérifier s'il reste un mot prouvé ou compté (flux-produit.md §3 bis), sinon lever par la phrase « aucun autre mot prouvé » ; jamais de remplissage")
            m = PROMO.search(t)
            if m:
                ajoute("À CORRIGER", f"promo, prix ou livraison dans le titre : « {m.group(0)} »", "retirer ; une remise passe par sale_price, la livraison par les réglages")
            m = SANTE.search(t)
            if m:
                ajoute("À CORRIGER", f"allégation de santé ou de soin dans le titre : « {m.group(0)} »", "retirer ; décrire l'objet, la matière, l'usage (flux-produit.md §3, refus-suspensions.md)")
            m = RESULTAT.search(t)
            if m:
                ajoute("AVERTISSEMENT", f"promesse de résultat dans le titre : « {m.group(0)} »", "garder seulement si la page la prouve ; sinon mot neutre (objet, usage)")
            mots = [w.lower() for w in re.findall(r"[^\W\d_]+", t) if len(w) >= 4 and w.lower() not in MOTS_VIDES]
            redits = sorted({w for w in mots if mots.count(w) > 1})
            racines = {}
            for w in set(mots):
                racines.setdefault(w[:5], set()).add(w)
            bourre = [sorted(v) for v in racines.values() if len(v) > 3]
            if redits or bourre:
                ajoute("À CORRIGER", "bourrage de mots-clés : " + ", ".join(redits + [w for b in bourre for w in b]), "un mot par idée ; un seul nom du produit, le plus cherché (flux-produit.md §3)")
            caps = [w for w in re.findall(r"[^\W\d_]+", t) if len(w) >= 4 and w.isupper()]
            if caps:
                ajoute("À CORRIGER", f"majuscules d'insistance : {', '.join(caps)}", "casse normale")
            if SYMBOLE_FORT.search(t):
                ajoute("À CORRIGER", f"symbole interdit : « {SYMBOLE_FORT.search(t).group(0)} »", "retirer (aucun ® sans marque enregistrée)")
            if SEPARATEUR.search(t):
                ajoute("AVERTISSEMENT", f"séparateur « {SEPARATEUR.search(t).group(0)} » dans le titre", "virgule ou tiret")
            if r["brand"] and re.search(r"(?<!\w)" + re.escape(r["brand"]) + r"(?!\w)", " ".join(t.split()[:3]), re.I):
                ajoute("AVERTISSEMENT", "marque dans les 3 premiers mots du titre", "marque à la fin tant que personne ne la cherche (flux-produit.md §3)")
            if variante and variante.lower() not in t.lower():
                ajoute("AVERTISSEMENT", f"valeur de variante « {variante} » absente du titre", "la variante va dans le titre ET dans son attribut (flux secondaire si l'appli n'envoie que le titre du produit)")
        if lot and not r["multipack"]:
            ajoute("À CORRIGER", f"variante de lot « {variante} » sans multipack ni image de lot", "multipack si lot identique ; lot au choix : image du lot + nombre dans le titre, sinon n'envoyer que l'unité (flux-produit.md §5)")
        if not r["brand"]:
            ajoute("À CORRIGER", "marque vide", "nom de la boutique (MARQUE.md) sur chaque ligne")
        try:
            prix = float(r["price"].replace(",", ".").split()[0]) if r["price"] else 0.0
        except ValueError:
            prix = 0.0
        if prix <= 0:
            ajoute("BLOQUANT", "prix absent ou nul", "prix de OFFRE.md, identique au site et au paiement")
        if not r["image"]:
            ajoute("BLOQUANT", "image absente", "photo propre sans texte, 500 x 500 px au moins")
        # shortcut: une cellule « Barcodes » à plusieurs codes n'est jugée que sur le premier, à revoir sur un export réel.
        g, v = re.split(r"[,;]", r["gtin"])[0].replace(" ", ""), r["no_id"].lower()
        mpn = r["mpn"]
        # Shopify : Custom Product = TRUE vaut identifier_exists=false.
        sans_id = v in ("true", "vrai", "yes", "oui") if shopify else v in ("false", "no", "non")
        if g:
            raison = gtin_probleme(g)
            if raison:
                ajoute("BLOQUANT", raison, "vrai code du fabricant, ou rien ; jamais inventé ni acheté à un revendeur")
            elif g in gtins:
                ajoute("À CORRIGER", f"GTIN déjà utilisé ligne {gtins[g]}", "un GTIN par variante")
            gtins.setdefault(g, n)
            if sans_id:
                ajoute("BLOQUANT", "GTIN fourni ET identifier_exists=false", "garder l'un des deux, selon le document du fournisseur")
        elif mpn and sans_id:
            ajoute("À CORRIGER", "MPN fourni ET identifier_exists=false (produit personnalisé)", "garder la vraie référence fabricant avec la marque, ou retirer le MPN s'il a été inventé (flux-produit.md §4)")
        elif mpn and not r["brand"]:
            ajoute("À CORRIGER", "MPN sans marque", "MPN = marque du fabricant + sa référence ; jamais un MPN seul")
        elif not sans_id and not mpn:
            ajoute("À CORRIGER", "ni GTIN, ni MPN, ni identifier_exists=false", "code réel du fournisseur, sinon référence fabricant réelle (MPN + marque), sinon identifier_exists=false (flux-produit.md §4)")
        if r["compare"]:
            if lot:
                ajoute("BLOQUANT", f"barré de lot envoyé à Google (compare-at {r['compare']} devient le prix de base)", "neutraliser par une règle de flux Merchant Center ou un flux secondaire, sans toucher Shopify (flux-produit.md §5)")
            else:
                ajoute("À CORRIGER", f"prix barré envoyé à Google (compare-at {r['compare']} devient le prix de base)", "retirer, sauf prix facturé 30 jours sur 200 (Google) ET prix de référence légal du pays (UE : plus bas prix des 30 jours avant la baisse, directive Omnibus ; ailleurs : règle du pays, marches-google.md)")
        if r["sale_price"] and not r["sale_dates"]:
            ajoute("À CORRIGER", "sale_price sans dates", "sale_price_effective_date avec début, fin et fuseau")
        try:
            solde = float(r["sale_price"].replace(",", ".").split()[0]) if r["sale_price"] else 0.0
        except ValueError:
            solde = 0.0
        if solde and prix > 0 and not 5 <= (1 - solde / prix) * 100 <= 90:
            ajoute("AVERTISSEMENT", f"remise de {round((1 - solde / prix) * 100)} % hors de 5 à 90 %", "annotation de solde non affichée par Google (9017019) ; la règle des 30 jours vaut quand même")
        cle_offre = (t.lower(), r["opt1"].lower(), r["price"], r["image"])
        if t and cle_offre in offres and offres[cle_offre] != ident:
            ajoute("À CORRIGER", f"offre identique à {offres[cle_offre]} (titre, variante, prix, image)", "un article = une offre ; jamais de copie pour tester un titre (abus du réseau, 6150118)")
        offres.setdefault(cle_offre, ident)
        cat = r["category"]
        vetement = (bool(cat) and est_vetement(cat)) or (not cat and bool(r["shop_cat"]) and est_vetement(r["shop_cat"]))
        if not cat and r["shop_cat"]:
            ajoute("AVERTISSEMENT", f"catégorie Google non fixée (« Product Category » = taxonomie Shopify : {r['shop_cat'][:40]})", "remplir Google Shopping / Google Product Category si des attributs en dépendent (flux-produit.md §2)")
        elif not cat:
            ajoute("AVERTISSEMENT", "catégorie absente : Google la choisit seul", "la donner si des attributs en dépendent (flux-produit.md §2)")
        elif cat.strip().startswith("3550") and not re.search(r"lunette|goggle|masque de ski", t, re.I):
            ajoute("BLOQUANT", "catégorie 3550 (lunettes de ski) pour un produit qui n'est pas des lunettes", "la catégorie qui suit l'objet vendu (flux-produit.md §2), à trancher")
            vetement = bool(re.search(r"bonnet|chaussette|gant|écharpe|pull|robe|t-shirt|tour de cou|vêtement", t, re.I))  # un vêtement mal classé : ses attributs manqueront
        if vetement:
            for attr in ("age_group", "gender"):
                if not r[attr]:
                    ajoute("BLOQUANT", f"{attr} absent (vêtements et accessoires : requis dans la plupart des pays, voir marches-google.md §6)", "adult ou kids ; male, female ou unisex, en anglais")
            if not r["color"] and not re.search(r"couleur|color|coloris", r["opt_names"], re.I):
                ajoute("AVERTISSEMENT", "couleur absente sur un vêtement", "couleur dominante réelle par variante")
        lignes += pb
    for h, (n, statut) in ignores.items():
        lignes.append((n, h, "INFORMATION", f"produit ignoré (statut {statut})", "non envoyé tant qu'il n'est pas actif"))
    return lignes


def rendu(lignes):
    sortie = ["| Ligne | Produit | Gravité | Problème | Correction |", "|---|---|---|---|---|"]
    ordre = {"BLOQUANT": 0, "À CORRIGER": 1, "AVERTISSEMENT": 2, "INFORMATION": 3}
    for l in sorted(lignes, key=lambda x: (ordre[x[2]], x[0])):
        sortie.append("| " + " | ".join(str(c).replace("|", "/") for c in l) + " |")
    nb = {k: sum(1 for l in lignes if l[2] == k) for k in ordre}
    sortie.append(f"\nTotal : {nb['BLOQUANT']} BLOQUANT, {nb['À CORRIGER']} À CORRIGER, {nb['AVERTISSEMENT']} AVERTISSEMENT"
                  f" ; {nb['INFORMATION']} produit(s) non actif(s) ignoré(s).")
    return "\n".join(sortie)


def test():
    assert gtin_probleme("4006381333931") is None
    assert "clé" in gtin_probleme("4006381333932")
    assert gtin_probleme("036000291452") is None
    assert gtin_probleme("96385074") is None
    assert gtin_probleme("9780000000002") is None  # ISBN 978 : valable
    assert "longueur" in gtin_probleme("12345")
    assert "tableur" in gtin_probleme("6.97123E+12")
    for reserve in ("2000000000008", "0400000000008", "0500000000005", "0200000000004"):
        assert "préfixe" in gtin_probleme(reserve), reserve
    assert PROMO.search("Bougie 100% cire de soja - Brume") is None
    assert PROMO.search("Bougie lot - 2 têtes") is None
    assert PROMO.search("Bougie -50%") and PROMO.search("Bougie 20 % de réduction")
    shop = (
        "Handle,Title,Vendor,Status,Option1 Name,Option1 Value,Variant Price,Variant Compare At Price,"
        "Variant Barcode,Image Src,Google Shopping / Google Product Category,Google Shopping / Custom Product,"
        "Google Shopping / Age Group,Google Shopping / Gender\n"
        "rieur,Bougie parfumée cèdre en cire de soja - Brume,Brume,active,Modèle,Rieur,24.99,,,a.jpg,1786,TRUE,adult,unisex\n"
        "rieur,,,,,Papy,24.99,34.99,4006381333932,,,,,\n"
        "rieur,,,,,,,,,b.jpg,,,,\n"
        "promo,BONNET PROMO -50% livraison offerte !,,active,Modèle,Papy,0,,,,3550,,,\n"
        "lot,Bougie parfumée soja - Brume,Brume,active,Lot,Duo,39.99,49.98,,c.jpg,,TRUE,,\n"
        "brouillon,Bougie jaune - Brume,Brume,draft,Lot,Solo,24.99,,,d.jpg,,TRUE,,\n"
        "brouillon,,,,,Duo,0,,,,,,,\n"
    )
    l = controler(shop)
    quoi = [(x[0], x[2], x[3]) for x in l]
    assert {g for n, g, _ in quoi if n == 2} == {"AVERTISSEMENT"}, quoi  # ligne propre : couleur et titre court seulement
    assert any(n == 2 and "moins de 70" in q for n, _, q in quoi)
    assert any(n == 3 and "clé" in q for n, _, q in quoi)
    assert any(n == 3 and "GTIN fourni ET" in q for n, _, q in quoi)
    assert any(n == 3 and g == "À CORRIGER" and "prix barré" in q for n, g, q in quoi)  # unité : pas un lot
    assert any(n == 3 and "« Papy » absente du titre" in q for n, _, q in quoi)
    assert not any(n == 4 for n, _, _ in quoi)  # ligne d'image seule ignorée
    assert any(n == 5 and "promo" in q for n, _, q in quoi)
    assert any(n == 5 and "majuscules" in q for n, _, q in quoi)
    assert any(n == 5 and "symbole" in q for n, _, q in quoi)
    assert any(n == 5 and "marque vide" in q for n, _, q in quoi)
    assert any(n == 5 and g == "BLOQUANT" and "prix" in q for n, g, q in quoi)
    assert any(n == 5 and "3550" in q for n, _, q in quoi)
    assert any(n == 5 and "age_group absent" in q for n, _, q in quoi)  # contrôle vêtement après catégorie fausse
    assert any(n == 6 and g == "BLOQUANT" and "barré de lot" in q for n, g, q in quoi)
    assert any(n == 6 and "sans multipack" in q for n, _, q in quoi)
    assert any(n == 6 and "« Duo » absente du titre" in q for n, _, q in quoi)
    solo = ("Handle,Title,Vendor,Option1 Name,Option1 Value,Variant Price,Image Src,Google Shopping / Custom Product\n"
            "u,Bougie parfumée soja - Brume,Brume,Lot,Solo,24.99,a.jpg,TRUE\n")
    assert sorted(x[3][:18] for x in controler(solo)) == ["catégorie absente ", "titre de 28 caract"]  # l'unité d'un menu « Lot » n'est ni un lot ni une variante à nommer
    copie = solo + "v,Bougie parfumée soja - Brume,Brume,Lot,Solo,24.99,a.jpg,TRUE\n"
    assert any("offre identique à u" in x[3] for x in controler(copie))
    assert not any("offre identique" in x[3] for x in controler(solo))
    assert [g for n, g, _ in quoi if n in (7, 8)] == ["INFORMATION"], quoi  # brouillon : une ligne, rien d'autre
    goo = ("id,title,brand,gtin,price,sale_price,image_link,google_product_category,identifier_exists,age_group,gender\n"
           "A1,Brume bougie parfumée | " + "x" * 140 + ",Brume,,24.99 EUR,19.99 EUR,a.jpg,166,,adult,\n")
    q = [x[3] for x in controler(goo)]
    assert any("150 au plus" in s for s in q) and any("sale_price sans dates" in s for s in q)
    assert any("gender absent" in s for s in q) and any("ni GTIN" in s for s in q)
    assert any("3 premiers mots" in s for s in q) and any("séparateur" in s for s in q)
    assert "Total : " in rendu(controler(goo))
    assert not any("remise de" in s for s in q)  # 20 % : dans la plage
    peu = goo.replace("19.99 EUR", "24.49 EUR")
    assert any("remise de 2 %" in x[3] for x in controler(peu))
    # Marque en 2e ou 3e mot : vue (règle des 3 premiers mots) ; marque en fin : rien.
    milieu = solo.replace("Bougie parfumée soja - Brume", "Bougie Brume parfumée cèdre")
    assert any("3 premiers mots" in x[3] for x in controler(milieu))
    assert not any("3 premiers mots" in x[3] for x in controler(solo))
    # Nouveaux en-têtes Shopify (help.shopify.com, 2026-11-28) : même lecture que les anciens.
    neuf = ("URL handle,Title,Vendor,Status,Product category,Option1 name,Option1 value,Price,Compare-at price,"
            "Barcodes,Product image URL,Google Shopping / MPN,Google Shopping / Custom Product,"
            "Couleur (product.metafields.shopify.color-pattern)\n"
            "n,Bougie parfumée cèdre en cire de soja - Brume,Brume,Active,Apparel & Accessories > Clothing Accessories,"
            "Taille,Unique,24.99,,,a.jpg,YT-RIEUR-01,,rouge\n")
    qn = [x[3] for x in controler(neuf)]
    assert any("taxonomie Shopify" in m for m in qn), qn  # Product category n'est pas la catégorie Google
    assert any("age_group absent" in m for m in qn)  # vêtement reconnu par la catégorie Shopify
    assert not any("ni GTIN" in m for m in qn)  # MPN + marque = identifiant valable
    assert not any("couleur absente" in m for m in qn)  # couleur lue dans le métachamp
    assert not any("prix absent" in m or "image absente" in m for m in qn)
    mpn_perso = neuf.replace(",YT-RIEUR-01,,", ",YT-RIEUR-01,TRUE,")
    assert any("MPN fourni ET" in x[3] for x in controler(mpn_perso))
    # TEST-85 : allégations par langue, promesse de résultat, bourrage de mots-clés
    def q_titre(titre):
        return [x[3] for x in controler(solo.replace("Bougie parfumée soja - Brume", titre))]
    assert any("allégation" in m for m in q_titre("Under Eye Patches Dark Circle Cure, Anti Ageing - Lumo"))
    assert any("allégation" in m for m in q_titre("Augenpads gegen Falten, Hydrogel - Lumo"))
    assert any("allégation" in m for m in q_titre("Patchs yeux anti-rides hydrogel - Lumo"))
    assert any("promesse de résultat" in m for m in q_titre("Dark Circle Remover Patches - Lumo"))
    assert any("bourrage" in m for m in q_titre("Kabelmanagement Kabelkanal Kabelbox Kabelhalter Kabelorganizer"))
    assert any("bourrage" in m for m in q_titre("Cable box cable organiser cable tidy"))
    assert not any("allégation" in m or "bourrage" in m or "promesse" in m for m in q_titre("Bougie parfumée soja - Brume"))
    assert not any("loi française" in x[4] for x in l)  # message neutre, valable hors France
    try:
        controler("a,b\n1,2\n")
        raise AssertionError("colonnes inconnues acceptées")
    except ValueError:
        pass
    print("OK")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--test":
        test()
        sys.exit(0)
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
            resultat = controler(f.read())
    except (OSError, ValueError, UnicodeDecodeError, csv.Error) as e:
        print(f"Fichier illisible : {e}")
        sys.exit(2)
    print(rendu(resultat))
    sys.exit(1 if any(l[2] == "BLOQUANT" for l in resultat) else 0)
