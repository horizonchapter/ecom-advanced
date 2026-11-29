# GOOGLE-2026-11-28 (exemple FICTIF, boutique de bougies, consommable qu'on rachète)

Boutique inventée « Brume » (bougie parfumée en cire de soja, 34 € TTC, rachat attendu), écrite pour montrer la FORME d'un livrable et le regard d'ancien sur un type de produit différent du contre-exemple. Chiffres inventés ou HYPOTHÈSE : ils ne se recopient pas. Démonstration du script : `python -B scripts/controle_flux.py exemples/export-demo-bougie.csv` (fichier de démonstration, pas un export réel). Aucun compte relié, créé ni payé.

## 0. Verdict, mode, fichiers lus
**Verdict : Merchant Center propre et fiches gratuites d'abord (0 €) ; Shopping payant possible seulement quand le réachat est mesuré, car le CPC plafond d'une première commande est tendu face au repère du marché.**
Mode : PRÉPARATION (boutique sous mot de passe, commande test pas faite). Lus (fictifs) : OFFRE.md, MARQUE.md, ETUDE-CIBLE section 6 (mots : « bougie parfumée soja », « bougie cèdre »), FICHE-PRODUIT, STATE.md, DECISIONS.md, fiche entreprise. Manque : GTIN du fournisseur (INCONNU).

## 1. Grille de cohérence (écarts seulement)
| Point | Écrit où | Décision (date) | Verdict | Correction |
|---|---|---|---|---|
| Délai de livraison | page : « 2 à 3 jours » ; OFFRE.md : « 5 à 8 jours ouvrables » | OFFRE.md, 2026-11-20 | BLOQUANT | page alignée sur OFFRE.md avant la liaison |
| Retours | page : 30 jours ; CGV : 14 jours | DECISIONS.md, 2026-11-25 : 30 jours | BLOQUANT | CGV alignées |
| Opérateur responsable UE visible | absent de la fiche | règle expert-ecom, HYPOTHÈSE juridique | À CORRIGER | nom et adresse de l'opérateur sur la fiche |

## 2. Flux et 3. Catégorie
Script sur l'export de démonstration : 4 BLOQUANT, 6 À CORRIGER, 14 AVERTISSEMENT (barrés de lot, code de contrôle faux, catégorie 3550 sur une bougie, « livraison offerte » dans un titre). Catégorie retenue : Maison et jardin > Décoration > Bougies (VÉRIFIÉ pour l'existence, taxonomie fr-FR) ; `identifier_exists=false` tant que le fournisseur n'a pas fourni de code réel.

## 4. Titres (HYPOTHÈSE : mots comptés à refaire)
Avant : « Bougie Cèdre · Maison ». Après : « Bougie parfumée cèdre en cire de soja, 180 g - Brume » (mot du client d'abord, marque en dernier, contenance prouvée par la fiche).

## 6. Plan Google
Marche 0 : fiches gratuites (0 €). Rapprochement de la marge : marge avant marketing 17 € (HYPOTHÈSE fictive), divisée par 1,2 de TVA de pub = CPA maximal HT 14,17 €. CPC plafond : 14,17 € x 1,2 % de conversion (HYPOTHÈSE) = 0,17 €, soit à peine plus que la moitié du repère de CPC Shopping du marché (0,29 à 0,36 €, ESTIMÉ) : le Shopping payant sur la première commande est tendu. Variante propre au consommable : si le réachat mesuré à 90 jours dépasse un seuil écrit avec ecom-offre, le CPA maximal monte et le verdict change ; avant mesure, aucune planification sur le rachat.
Budget d'un test, s'il a lieu : 3 CPA diffusables = 42,51 € sur 7 jours, dans le plafond.

## 7. Mesure
Commande test : pas faite. Rien ne part en payant sans valeur vue dans l'outil de mesure.

## 8. Gestes du propriétaire
1. Aligner la page et les CGV (écarts du §1). 2. Fournir le code réel du fournisseur ou confirmer son absence. 3. Faire la commande test après retrait du mot de passe. 4. Décider du compte Google Ads vide (planificateur, sans paiement) : optionnel.

## 9. Règles datées citées
Catégories et attributs lus ce jour sur support.google.com/merchants ; à revérifier le 2027-05-28.
