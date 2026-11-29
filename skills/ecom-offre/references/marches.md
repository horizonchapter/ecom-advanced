Version 0.7.0, 2026-11-28. À charger dès que l'offre se fait pour un marché que le projet nomme ou qu'il ne nomme pas : `calendrier-offres.md` (calendrier commercial français), `garantie-livraison.md` et `construire-offre.md` §6 (droit français) ne valent que pour la France. Marché, devise, statut fiscal, origine du fournisseur : lus dans le projet (`strategie/`, DECISIONS.md, `administratif/`), jamais « France » ni « micro-entreprise » par défaut ; rien d'écrit : poser la question ou présenter les options avec leur conséquence sur la marge (§1). Atlas général : `expert-ecom/references/marches-monde.md` (écrit par un autre agent ; absent : le dire). Étiquettes : VÉRIFIÉ seulement pour une page ouverte ce jour ; sinon ESTIMÉ ou HYPOTHÈSE ; INCONNU quand rien n'est trouvé.

# L'offre selon le marché

## 1. Les paramètres de marché à écrire dans OFFRE.md (section 3, bloc JSON) avant tout calcul
| Clé du bloc | Sens | Si absente |
|---|---|---|
| `marche` | pays ou zone de vente | demander ; le script alerte |
| `devise` | devise de vente et des montants du bloc | demander ; le script alerte |
| `tva_pire_cas_pct` (ou `taux_tva_vente_pct`, clé de pnl.py) | taux de TVA, GST ou taxe de vente à retirer du prix si la boutique y est assujettie | le script prend 20 % comme repli d'exemple, signalé : à remplacer |
| `statut_tva` | `franchise`, `assujetti` ou `taxe_en_sus` (prix hors taxe, taxe de vente ajoutée à la caisse : États-Unis, Canada) selon le statut lu dans `administratif/` ; même vocabulaire que `expert-ecom/scripts/pnl.py` | question au propriétaire |
| `origine` | `hors_UE` ou `importe` (pire cas) ; fournisseur dans la zone de vente : `UE`, `domestique`, `meme_zone` ou `local` (ni droits ni TVA du flux) | `hors_UE` dit comme pire cas |
| `seuil_forfait_douane` | valeur d'un colis au-delà de laquelle le forfait ou la franchise du marché ne vaut plus | 150 (valeur d'exemple) : à remplacer |
| `tva_import_tranchee` | décision écrite sur la TVA du flux d'import ; `non_applicable` si aucun import taxé | colonne pire cas TVA |
Aucune valeur n'est une décision tant qu'un fichier du projet ne la porte ; « défaut du pack » à côté d'un chiffre non sourcé.

## 2. Prix, devise et taxe : ce que le prix contient selon le marché
| Marché | Le prix affiché inclut-il la taxe ? | Conséquence sur la marge | Habitude de prix (ESTIMÉ, HYPOTHÈSE d'opérateur) |
|---|---|---|---|
| États-Unis | non : la taxe de vente s'ajoute à la caisse ; la boutique collecte seulement dans les États où elle a un « nexus » (seuil économique le plus fréquent : 100 000 $ de ventes, ou 200 opérations selon l'État ; Californie, New York, Texas : 500 000 $ ; Alabama et Mississippi : 250 000 $ ; extrait de recherche 2026 non ouvert, ESTIMÉ) | la marge se calcule sur le prix affiché ; la taxe est collectée pour l'État, pas un revenu | prix en .99 ou .95 ; paliers ronds en cadeau |
| Canada | non (TPS, TVH, TVP, TVQ selon la province) | idem ; seuil d'inscription à la TPS de 30 000 CAD de ventes canadiennes (ESTIMÉ) | .99 |
| Royaume-Uni | oui (TVA 20 %) ; une boutique étrangère vendant des envois de 135 £ ou moins collecte la TVA britannique à la caisse (régime en place depuis 2021, ESTIMÉ) | retirer la TVA du prix si la boutique est assujettie | .99 ou .95 |
| UE | oui (TVA du pays de livraison, de 17 % à 27 %) ; guichet unique (OSS et IOSS) pour les envois de 150 € ou moins | retirer la TVA du pays de livraison, taux différent par pays : une grille par pays ; seuil de 10 000 € de ventes transfrontalières à l'UE avant d'appliquer la TVA du pays du client (ESTIMÉ) | France .90 ou .99 ; Allemagne .95 ou .99 ; prix psychologiques courants |
| Suisse | oui (TVA 8,1 % : ESTIMÉ) ; seuil de 100 000 CHF (VÉRIFIÉ, estv.admin.ch, 28/11/2026) | idem | prix arrondis, souvent .00 ou .90 |
| Australie, Nouvelle-Zélande | oui (GST 10 % et 15 % : ESTIMÉ) ; vendeur étranger inscrit à partir de 75 000 AUD sur 12 mois (extrait ATO non ouvert, ESTIMÉ) | idem | .95 ou .99 |
| Golfe | oui (TVA 5 % et 15 % : ESTIMÉ) | idem ; prix en monnaie locale (AED, SAR) ou en dollars | prix ronds ; promotions fortes à date fixe |
| Amérique latine | oui, avec des impôts d'importation lourds au Brésil (INCONNU pour le détail) | les droits à la livraison cassent la marge ou la conversion : devis dédouané | paiement en N fois sans frais affiché |
Règles de calcul : (1) on compare toujours deux lignes, le prix toutes taxes comprises et le prix hors taxe ; (2) l'encaissé se lit après retrait de la taxe pour une boutique assujettie, sans retrait pour une franchise (le script le fait avec `tva_vente_pct`) ; (3) un prix en devise étrangère porte un taux de change daté et une marge de change (ESTIMÉ : 1 à 3 % de frais de conversion chez le prestataire, à lire dans la boutique) ; (4) un prix unique converti « au jour » varie : fixer des prix locaux par marché, jamais une conversion automatique non lue.

## 3. Coût de livraison, droits et douane par marché (la ligne « transport » et « droits » du bloc JSON)
| Marché | Ce qui change | Étiquette |
|---|---|---|
| États-Unis | exonération de droits sur les petits colis supprimée : suspension de l'exonération « de minimis » (800 $) pour les envois hors voie postale par décision du 24 juin 2026, pour les envois postaux à partir du 24 juillet 2026 ; droits de douane du tarif en vigueur payés à l'import (sujets à variation rapide) ; devis dédouané, boutique ou transporteur déclarant | ESTIMÉ (extraits Federal Register et cabinets, non ouverts) ; à revérifier avant chaque offre |
| Union européenne | droit forfaitaire de 3 € par article distinct (par code tarifaire) pour les colis de 150 € ou moins, du 1er juillet 2026 au 1er juillet 2028, payé par le vendeur ou l'importateur ; TVA via IOSS ou à la livraison ; au-dessus de 150 € : droits normaux | VÉRIFIÉ (commission.europa.eu, 28/11/2026) pour le forfait ; la France annonce un frais de traitement distinct par colis : INCONNU ici, ligne à rouvrir |
| Royaume-Uni | exonération de droits de 135 £ en cours de suppression (annoncée le 13/07/2026, date d'effet INCONNUE : la page ne la donne pas) ; la TVA s'applique déjà à toutes les valeurs | VÉRIFIÉ (gov.uk) pour l'annonce |
| Canada | franchise limitée aux envois de 20 CAD ou moins ; au-delà, droits et taxes à l'import (ESTIMÉ) | ESTIMÉ |
| Australie | GST collectée par la boutique pour les envois de 1 000 AUD ou moins ; au-dessus, perçue à la frontière | ESTIMÉ (extrait ATO non ouvert) |
| Suisse | petits envois exonérés tant que la boutique n'est pas assujettie ; au-delà du seuil, tout envoi porte la TVA suisse | VÉRIFIÉ (estv.admin.ch) pour le seuil |
| Golfe, Amérique latine | seuils de franchise et droits propres à chaque pays | INCONNU : devis transporteur obligatoire |
La livraison offerte au-delà d'un seuil se calcule en devise et par marché : seuil = au-dessus du panier moyen de ce marché (`garantie-livraison.md` §3, qui suit la même méthode) ; la valeur de ce seuil n'est jamais copiée d'un marché à l'autre (États-Unis : seuils souvent de 50 à 100 $, Europe : 50 à 100 €, HYPOTHÈSE d'opérateur à tester).
Mode de livraison à l'étranger : DDP (la boutique paie droits et taxes, prix « tout compris » au client) ou DDU (le client paie à la livraison : refus de colis et mauvaise note fréquents, HYPOTHÈSE d'opérateur) ; l'offre écrit lequel et le coût des deux.

## 4. Moyens de paiement et coût (ligne `paiement_pct` et `paiement_fixe`)
Chaque moyen a son coût propre : cartes, PayPal, paiement fractionné (Klarna, Afterpay, Affirm), iDEAL, Bancontact, BLIK, TWINT, Pix, paiement à la livraison. Valeurs : lues dans le tableau de bord du prestataire pour CE pays (jamais une moyenne d'un autre pays) ; sans lecture, HYPOTHÈSE avec l'écart ±1 point dans les sensibilités du script. Le paiement fractionné coûte souvent plus que la carte (HYPOTHÈSE d'opérateur : 3 à 6 % du panier) mais relève le panier ; il se chiffre comme une mécanique. Paiement à la livraison : ajouter frais du transporteur, taux de refus (HYPOTHÈSE d'opérateur 15 à 30 % selon le marché) et retour du colis dans le coût par commande réelle. Les moyens par marché : `ecom-page-produit/references/marches.md` §4.

## 5. Garantie, retours et rétractation : la promesse selon le droit du pays
| Marché | Droit minimal que l'offre ne peut pas retirer | Conséquence sur l'offre |
|---|---|---|
| UE | 14 jours de rétractation pour la vente à distance (délai étendu à 12 mois si l'information manque), garantie légale de conformité de 2 ans, bouton de rétractation en ligne depuis le 19 juin 2026 (VÉRIFIÉ, source secondaire : hlc.com) | une garantie commerciale s'ajoute, ne remplace pas ; frais de retour : le consommateur peut les supporter s'il en est informé ; produit personnalisé exclu |
| Royaume-Uni | 14 jours d'annulation (Consumer Contracts Regulations) ; droits du Consumer Rights Act sur la qualité | idem |
| États-Unis | aucun droit fédéral de rétractation ; la politique de retour est une promesse commerciale à tenir, publiée ; garantie écrite soumise à la loi Magnuson-Moss | le « satisfait ou remboursé » est un choix d'offre, donc un coût à chiffrer ; son absence réduit la conversion (HYPOTHÈSE d'opérateur) |
| Canada | variable par province (Québec : loi de protection du consommateur) | politique écrite par province si ventes ciblées |
| Australie, Nouvelle-Zélande | garanties du consommateur non excluables ; interdit d'écrire « pas de remboursement » | la garantie de l'offre s'ajoute ; ne jamais la contredire |
| Suisse | pas de rétractation légale pour la vente en ligne de biens (ESTIMÉ) | retour = promesse commerciale |
| Golfe, Amérique latine | règles locales (Brésil : 7 jours de rétractation à distance, ESTIMÉ) | INCONNU : à instruire par pays |
Le coût d'un retour (port aller et retour, remise en stock ou perte, perte du produit) entre dans le CM2 du palier ; un taux de retour par niche est lu dans la boutique, jamais pris d'un autre marché (HYPOTHÈSE d'opérateur : la mode a le taux le plus haut, la consommable le plus bas).

## 6. Calendrier commercial selon le marché (remplace le calendrier français hors France)
| Événement | Marchés | Repère (ESTIMÉ ; dates à recalculer par script pour l'année) |
|---|---|---|
| Black Friday et Cyber Monday | États-Unis (origine), UE, Royaume-Uni, Australie, Canada, Brésil ; « White Friday » dans le Golfe | quatrième vendredi de novembre ; ventes de pic de l'année dans la plupart des marchés |
| Boxing Day | Royaume-Uni, Canada, Australie, NZ | 26 décembre |
| Fête des mères | États-Unis, Canada, Australie : deuxième dimanche de mai ; Royaume-Uni : dimanche de la mi-carême (mars) ; France : dernier dimanche de mai ; Allemagne : deuxième dimanche de mai ; Espagne : premier dimanche de mai | fêtes différentes : jamais une date commune |
| Fête des pères | États-Unis, Canada, Royaume-Uni : troisième dimanche de juin ; Australie et NZ : début septembre ; Allemagne : Ascension | idem |
| Saint-Valentin | presque partout le 14 février | |
| Ramadan et Aïd | Golfe et pays musulmans : dates lunaires qui avancent d'environ 11 jours par an | pic de ventes cadeaux, produits maison et mode ; calendrier lunaire à lire |
| 11.11 (jour des célibataires) | Asie, repris dans le Golfe | |
| Soldes d'État | France (fenêtres fixées par la loi), Italie et Espagne (régionales), Allemagne et Royaume-Uni : aucune fenêtre légale | une boutique qui s'adresse à la France n'annonce « soldes » que dans les fenêtres légales |
| Retour à l'école | États-Unis : août ; Royaume-Uni : septembre ; Australie : janvier | |
| Saint-Nicolas, Sinterklaas | Pays-Bas, Belgique : 5 décembre | cadeaux avant cette date |
| Fête des enfants | Pologne : 1er juin | |
| Noël | hémisphère nord : hiver ; Australie et NZ : été | produits de saison inversés |
| Date limite de commande | par transporteur et par pays | script `calendrier-offres.md` §5 avec le délai du transporteur du pays, pas celui de la France |
Une offre « événement » pour plusieurs marchés : une version par marché, avec sa date et sa devise.

## 7. Statut juridique de la vente et ce que cela change pour l'offre (le propriétaire décide ; l'agent chiffre)
| Statut | Effet sur l'offre | Étiquette |
|---|---|---|
| Micro-entreprise (France) | plafond de chiffre d'affaires annuel ; franchise de TVA tant qu'il n'est pas dépassé : pas de TVA de vente à retirer, mais aucune TVA récupérable ; vendre dans d'autres pays de l'UE au-delà de 10 000 € de ventes transfrontalières impose la TVA du pays du client (guichet unique) | ESTIMÉ ; règle chiffrée à relire : `expert-ecom/references/statut-fiscal-fr.md` |
| Société en France (SASU, SAS, SARL) | TVA de vente reversée, TVA d'achat et de pub récupérée ; charges sociales du dirigeant hors du CM2 | ESTIMÉ |
| Société américaine (LLC) | collecte de taxe de vente par État selon les seuils, numéro EIN, compte bancaire américain, paiements en dollars, pas de TVA ; retour d'argent vers un résident étranger : fiscalité à instruire (INCONNU, avis d'un comptable) | ESTIMÉ |
| Société britannique (Ltd) | immatriculation possible à distance ; TVA à 20 % au-dessus du seuil d'inscription (90 000 £ en 2024 : ESTIMÉ, à rouvrir) | ESTIMÉ |
| Société dans un autre pays (UAE zone franche, Estonie...) | coûts d'ouverture, domiciliation, comptabilité : non chiffrés ici | INCONNU |
Ouvrir une société à l'étranger : jamais décidé ni exécuté par l'agent (création de compte, argent) ; il écrit la comparaison chiffrée (coûts d'ouverture et de tenue, TVA, banque, paiements) et la soumet au propriétaire (décision-business pour le verdict). Un statut non écrit dans le projet : question, jamais hypothèse silencieuse.

## 8. Règles de publicité qui contraignent l'offre (par marché)
Une promesse d'offre (garantie, essai, « gratuit », prix barré) doit passer les règles de la plateforme ET du pays. Meta, Google et TikTok ont des politiques par catégorie (santé, finance, produits restreints) et par pays ; TikTok Shop n'est ouvert que dans certains pays (liste : à lire sur la plateforme à la date, INCONNU ici). Compléments : `ecom-ads/references` et `expert-ecom/references/regles-datees.md`. Allégations de santé, avant/après, remises « jusqu'à » et durées de promotion : règles de la zone (UE : annonce de réduction par rapport au prix le plus bas des 30 jours ; Royaume-Uni : prix tout compris et interdiction des faux avis depuis le 6 avril 2025, ESTIMÉ ; États-Unis : prix de comparaison réel et publicité véridique, règle des avis de la FTC en vigueur, pénalité civile pouvant dépasser 50 000 $ par infraction, extrait de recherche non ouvert, ESTIMÉ).

## 9. Règles datées de ce fichier (à reporter dans `expert-ecom/references/regles-datees.md`)
Forfait de 3 € dans l'UE (VÉRIFIÉ, 2026-11-28, à revérifier 2027-01-15) ; fin de l'exonération britannique (annoncée 2026-07-13, date d'effet INCONNUE, 2027-01-15) ; suspension de l'exonération « de minimis » aux États-Unis (ESTIMÉ, 2026-11-28, 2027-01-15) ; bouton de rétractation UE (2026-11-28, 2027-02-01) ; seuil suisse (2026-11-28, 2027-03-01) ; tous les autres taux et seuils de ce fichier : ESTIMÉ, 2026-11-28, à revérifier 2027-03-01.

## 10. Ce qui reste INCONNU
Frais de traitement nationaux en plus du forfait européen ; date d'effet de la fin de l'exonération britannique ; taux de refus du paiement à la livraison dans le Golfe et en Amérique latine ; droits d'importation du Brésil et du Mexique ; règles locales de rétractation hors UE et Royaume-Uni ; exonération et seuils des pays nordiques hors UE.
