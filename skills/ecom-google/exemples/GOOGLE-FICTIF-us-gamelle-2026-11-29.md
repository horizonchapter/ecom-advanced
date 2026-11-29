# GOOGLE-2026-11-29 (exemple FICTIF, boutique américaine en anglais, LLC, accessoire d'animal)

Boutique inventée « Kennel Row » : gamelle ralentisseuse à 29 USD (2 pour 49 USD), vendue aux États-Unis par une société de type LLC, fournisseur en Chine, stock dans un entrepôt américain. Écrit pour montrer le skill rejoué HORS France : devise, taxe, identifiants, port par pays. Toutes les entrées chiffrées sont HYPOTHÈSE ; elles viennent du cas de généralité américain (`porte2.py` : CM2 13,78 et 25,66 USD) et ne se recopient pas. Script rejoué le 2026-11-29 : `python -B scripts/controle_flux.py exemples/export-demo-us-gamelle.csv` (fichier de démonstration, « flux non jugé »).

## 0. Verdict, mode, fichiers lus
**Verdict : Merchant Center propre et fiches gratuites d'abord (0 USD) ; Shopping payant au lot de 2 gamelles seulement, car le CPC plafond de la gamelle seule (0,17 USD) est trop bas pour une enchère américaine à mesurer (INCONNU).**
Mode : PRÉPARATION (boutique sous mot de passe, commande test pas faite). Lus (fictifs) : OFFRE.md, MARQUE.md, FICHE-PRODUIT (palier mené : 2 gamelles), STATE.md, DECISIONS.md (plafond de test 150 USD, HYPOTHÈSE), fiche entreprise (nom de la LLC, EIN, adresse, État). Manque : politique de retour écrite, UPC du fournisseur (INCONNU).

## 1. Grille de cohérence (écarts seulement, 7 endroits lus)
| Point | Écrit où | Décision (date) | Verdict | Correction |
|---|---|---|---|---|
| Prix hors taxe | page : 29 USD ; paiement : 29 USD + taxe au calcul ; flux : 29 USD | règle du marché : prix hors taxe de vente (`marches-google.md` §3) | OK | taxe réglée dans Merchant Center ou la plateforme : réglage lu à la liaison |
| Délai de livraison | page : « 2 à 5 jours » ; OFFRE.md : « 3 à 7 jours ouvrables » | OFFRE.md, 2026-11-25 | BLOQUANT | page alignée sur OFFRE.md |
| Retours | page : « retours faciles » ; aucune politique écrite | aucune décision | BLOQUANT | politique écrite (délai, frais, état du produit), même mot partout, avant la liaison |
| Entité vendeuse | pied de page : adresse absente ; fiche entreprise : adresse présente | fiche entreprise (VÉRIFIÉ, fictif) | À CORRIGER | recopier le nom de la LLC et l'adresse, jamais « attendre » une valeur déjà écrite |
| Mention « Prop 65 » (Californie) | absente | règle du marché, ESTIMÉ | À CORRIGER | lire si la matière appelle un avertissement avant la liaison (`expert-ecom/references/reglementation-par-type.md` §4 bis) |

## 2. Flux et 3. Catégorie
Script : 2 BLOQUANT (barré de lot à 58 USD ; code de contrôle faux sur le tapis à lécher), 7 À CORRIGER, 7 AVERTISSEMENT. Le script accepte l'UPC à 12 chiffres, valide la clé : le code faux est détecté. Catégorie retenue : Animals & Pet Supplies > Pet Supplies > Dog Supplies > Dog Bowls & Feeders (HYPOTHÈSE : taxonomie anglaise à relire dans la liste Google du jour, VÉRIFIÉ pour l'existence du principe). Identifiants : UPC réel du fabricant, sinon `identifier_exists=false` (jamais inventé). Lot de 2 : lot identique = `multipack` : sa règle pour les États-Unis est INCONNUE ici, à lire dans l'aide Google 6324488 avant d'envoyer le lot ; sinon l'unité seule.

## 4. Titres (HYPOTHÈSE : mots comptés à refaire)
Avant : « FREE SHIPPING!!! BEST Lick Mat Anxiety Relief Dogs Cats Cure ». Après : « Slow Feeder Dog Bowl for Fast Eaters, Non-Slip, 2 Cups - Kennel Row » (mot du client d'abord, marque en dernier, aucune promesse de santé : « anxiety relief » et « cure » écartés tant qu'aucune preuve ne les couvre).

## 6. Plan Google
Marche 0 : fiches gratuites (0 USD). Rapprochement de la marge : CM2 de décision de `porte2.py` : 13,78 USD (1 gamelle) et 25,66 USD (2 gamelles) ; pas de TVA de pub, donc CPA maximal HT égal au CM2. CPC plafond = CPA maximal x conversion Shopping attendue de 1,2 % (HYPOTHÈSE) : 0,17 USD (1 gamelle), 0,31 USD (2 gamelles). Repère de CPC Shopping du marché américain : INCONNU (aucune source ouverte ce jour : le Planificateur de mots clés et l'onglet « statistiques d'enchères » donnent la fourchette réelle). ROAS cible à saisir = ROAS d'équilibre (2,10 pour 1 gamelle, 1,91 pour 2) x (1 + surcharge du pays) ; surcharge pour les États-Unis : aucune dans la liste de Google (`marches-google.md` §4) : 2,10 et 1,91.
Budget d'un test, s'il a lieu : 3 CPA diffusables du lot de 2 = 3 x 25,66 = 76,98 USD sur 7 jours, soit 11,00 USD par jour ; dans le plafond de 150 USD de DECISIONS.md. Gamelle seule : 41,34 USD sur 7 jours mais CPC plafond trop bas : non lancé.
Dépense déjà faite en pub Meta : lue dans PLAN-PUBS ; la somme des deux reste sous 150 USD ou « dépasse le plafond, accord du propriétaire requis ».

## 7. Mesure
Commande test : pas faite. Rien ne part en payant sans valeur vue (USD, taxe exclue) dans l'outil de mesure ; Consent Mode : à régler selon l'État du visiteur (`mesure-google.md`).

## 8. Gestes du propriétaire
1. Écrire la politique de retours et aligner page, paiement, CGV. 2. Fournir l'UPC du fabricant ou confirmer son absence. 3. Lire les réglages de taxe et de livraison par État dans Merchant Center. 4. Retirer le mot de passe, faire la commande test. 5. Décider d'ouvrir le compte Google Ads vide (planificateur), optionnel.

## 9. Règles datées citées
Catégories, attributs et pays lus sur support.google.com/merchants le 2026-11-28 (via `marches-google.md`) ; taxes et règles de retour américaines à relire dans l'aide du pays ; à revérifier le 2027-05-28.
