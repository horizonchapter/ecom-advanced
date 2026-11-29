# Lire avant d'écrire : fichiers du projet, mots du propriétaire, boutique en ligne

À charger au geste 1 de la procédure (SKILL §2), avant toute offre neuve ou reprise. Rédigé le 2026-11-28 pour ecom-offre 0.1.0, complété le 2026-11-28 pour 0.3.0 (grille fixe des écarts, forfait et paiements, boutique non lue) et pour 0.4.0 (MON-ENTREPRISE.md, frais de litige, mots d'une boutique réelle sortis vers `exemples/`). But : relever les écarts sans rien demander au propriétaire ; chaque fichier lu est cité avec sa date dans OFFRE.md section 0.

## 1. Fichiers à lire, dans cet ordre, et ce qu'on y cherche
1. `STATE.md` et `DECISIONS.md` du projet : prix, paliers, livraison, garantie, roue, cadeau, plafonds, marché. La dernière décision écrite fait foi.
2. `DECISIONS.md` du projet : plafond de budget et de ROAS, marché visé, avec leur date.
3. **`retours.md` de 02-ecommerce et du dossier de la boutique** : les mots exacts du propriétaire sur les prix, les packs, la garantie, la livraison, la roue. Ils pèsent comme des décisions écrites (règle commune 3). Chercher au moins : « pack », « bande », « offert », « remise », « rembours », « jours », « roue », « barré ». Chaque mot repris va sur une ligne de la section 0 : date, citation courte, ce qu'elle décide.
4. L'OFFRE.md existant (date de version), l'étude (sections 0, 5, 12, 13 et 15 seulement), la FICHE-PRODUIT, MARQUE.md, FOURNISSEUR.md ou le devis.
5. La boutique en ligne (§2), quand un connecteur Shopify en lecture existe.
6. `administratif/MON-ENTREPRISE.md` (ou son équivalent) : statut, cotisations, versement libératoire, ACRE, pour la somme `cotisations_pct` (`couts-par-palier.md` §1).
Les mots relevés d'une boutique réelle ne s'écrivent jamais ici : ils vieillissent. Ils vont dans OFFRE.md section 0 avec leur date.

## 2. Boutique en ligne : lecture seule, requêtes à lancer
Le connecteur Shopify sert à LIRE ; aucune mutation, aucune remise créée, aucun réglage changé (ecom-offre écrit, l'agent boutique ou le propriétaire active). Avant chaque requête, vérifier les noms de champs avec l'outil de schéma du connecteur (API Admin GraphQL 2026-10 lue le 2026-11-28 ; revérifier le 2027-05-28).
- **Remises en place** : requête `discountNodes` (automatiques et codes, titre, statut, dates, combinaisons). `automaticDiscountNodes` est déprécié (VÉRIFIÉ, shopify.dev, lu le 28/11/2026). On en tire : remise de lot réelle par quantité, codes qui circulent (`remise_moyenne`), remises cumulables qui rendent un palier moins cher que l'affiché.
- **Livraison** : requête `deliveryProfiles` (zones, méthodes, tarifs, conditions de montant ou de poids). Avec la livraison pilotée par les marchés, le paiement ignore les profils du marchand (VÉRIFIÉ, shopify.dev, DeliveryProfile, lu le 28/11/2026) : lire aussi les réglages de marché. On en tire : port réel par palier, seuil de gratuité réel, ligne « offerte » sans condition.
- **Prix des variantes** : `products` avec `variants` (`price`, `compareAtPrice`) (ESTIMÉ, noms à confirmer par le schéma). Un `compareAtPrice` rempli sur une boutique neuve = prix barré affiché, à signaler (règle unique d'`ecom-page-produit/references/legal-fr.md`).
- **Politiques** : `shop` puis ses politiques de remboursement et d'expédition (ESTIMÉ, champ à confirmer par le schéma). On en tire : durée de retour, qui paie le retour, conditions (« non portée »).
- **Forfait et paiements** : forfait de la boutique (`shop` puis son plan, ESTIMÉ, champ à confirmer par le schéma) et moyens de paiement actifs (Shopify Payments ou passerelle tierce, PayPal). Sans réponse du connecteur : réglages Paiements de l'admin, lus par l'agent boutique ou le propriétaire. On en tire `paiement_pct` et `paiement_fixe` (`couts-par-palier.md` §4 bis).
- **Ventes** (dès qu'il y en a) : commandes de la période avec quantités et remises, pour la part réelle de chaque palier (`part`) et la remise moyenne réelle.

## 3. Compter les mécaniques en place
Après lecture, compter ce qui parle de prix sur la boutique : paliers, seuil de livraison offerte, cadeau de palier, roue, codes, prix barré, offre après paiement, minuteur. Plus de deux = écart en section 0, avec ce qu'on propose de suspendre et le coût de chacune sorti du script (`construire-offre.md` §4).

## 4. Grille fixe des écarts, puis ce qu'on en fait
On compare chaque ligne entre OFFRE.md existant, DECISIONS.md, STATE.md, retours.md, l'étude, la FICHE-PRODUIT, FOURNISSEUR et la boutique. Chaque ligne reçoit « aligné » ou « écart » dans OFFRE.md section 0 : une ligne absente du tableau est une ligne oubliée, pas une ligne alignée.
1. Prix de chaque palier et quantités vendues (palier implicite du panier compris : 3 unités quand les cartes disent 1, 2 et 4).
2. **Nombre de modèles, variantes ou visages vendus** (catalogue annoncé, cliquable sur la page, en stock chez le fournisseur). Un écart ici change le mix and match, la rupture d'une variante et les visuels.
3. Port par palier, seuil de livraison offerte (texte du site, réglages Shopify, OFFRE.md).
4. Délai de livraison affiché et délai mesuré (échantillon, commande test).
5. Garantie : durée, conditions, qui paie le retour.
6. Bonus et cadeaux promis (texte du site contre objet existant).
7. Roue, codes et remises automatiques en place.
8. Marché et langue visés.
9. Frais de paiement : forfait Shopify, passerelle, part des cartes hors Europe, frais de litige (`couts-par-palier.md` §4 bis et §4 ter).
10. Dates : ouverture, événement, fin d'offre.
11. Nombre de mécaniques en place (§3).
Pour chaque écart : la version de chaque source avec sa date, la version retenue (la décision écrite la plus récente du propriétaire, sauf interdit), ce qu'il reste à aligner et qui le fait. Une décision du propriétaire ne se change jamais en silence : écart, coût calculé, proposition, dans « Décisions attendues du propriétaire ».

## 5. Boutique non lue
Connecteur absent ou en erreur : on écrit quand même, mais la première ligne d'OFFRE.md dit « boutique non lue le <date> (cause) : réglages pris de <fichier, date> ». Chaque valeur reprise d'un fichier porte « VÉRIFIÉ (<fichier> du <date>), non relu dans Shopify ». Ces valeurs forment la liste « à relire dans Shopify » des Décisions attendues ; la première lecture du connecteur remplace la liste et relance le script le jour même.
