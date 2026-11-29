# Plan d'OFFRE.md (sections numérotées citées par les autres skills)

À charger avant d'écrire ou de reprendre `<dossier de la boutique>/strategie/OFFRE.md`. Rédigé le 2026-11-28 pour ecom-offre 0.1.0, revu le 2026-11-28 (relecture d'opérateur), complété pour 0.3.0 (résumé de 25 lignes, annexe, fourchette, grille des écarts, barré de lot, roue et paiement) et pour 0.4.0 (litiges, sensibilité au devis, cotisations, réachats, Nouvel An chinois). Exemple rempli ligne par ligne : un cas réel non publié ici. Les numéros 0 à 9 ne changent jamais : la page, les pubs, Google et les e-mails les citent (contrat de lecture). Chaque chiffre porte son étiquette ; chaque section dit « fini quand ».

## En-tête du fichier
Titre, propriétaire (agent ou skill qui l'a écrit), date de la version, ligne « remplace la version du <date> » si c'est une reprise. Puis, obligatoires :
- **Verdict en une phrase** : l'offre tient, ou pas, et pourquoi. Si aucun palier ordinaire ne passe le meilleur CPA plausible : « pub froide perdante sur ce trafic » en tête, puis les trois choix (refaire l'offre : prix, contenu, coût ; réserver la pub au trafic qui mène au plus gros lot ; organique seulement).
- **Ligne de vérité, en fourchette** : « CPA plausible de A € (meilleur cas) à B € HT (central, lecture prudente) : profit par vente du palier présélectionné de X à Y € ; CM2 pondérée Z € ; ROAS d'équilibre du mix de paliers R (encaissé / pub HT) », sortie du script ; si le script dit le verdict sensible à ±0,5 point de conversion, les deux lectures sont écrites ; en pire cas TVA aussi tant que la case n'est pas tranchée. Jamais « perd Y € par vente » écrit comme un constat : c'est un ESTIMÉ sur un repère générique.
- **Résumé pour le propriétaire, 25 lignes au plus** : verdict, ligne de vérité, tableau des paliers à 6 colonnes (palier, prix, encaissé, CM2, CPA max HT, retenu ou non), puis les 3 décisions qui pèsent le plus en euros, chacune avec son coût et la proposition. Le reste des décisions va en fin de fichier. Si la boutique n'a pas été lue : la ligne « boutique non lue » passe avant le verdict (`lire-la-boutique.md` §5).
- **Longueur visée** : sections 0 à 9 en 12 Ko environ, hors bloc JSON ; les sorties brutes du script (tableaux complets, alertes, entrées fragiles) vont en annexe à la fin, citées par les sections. Mode court : seules les sections du tableau de SKILL §2 bis sont réécrites et datées, avec le résumé de tête.

## 0. En tête
- Date, étiquette d'ensemble (« non validé sur ventes réelles » tant que 0 commande), plafonds lus (budget et ROAS, DECISIONS.md de la boutique, avec leur date ; non écrits : défaut de `expert-ecom/references/parametres-projet.md`, dit comme tel), origine du fournisseur et statut fiscal (mêmes règles), case « TVA du flux d'import : tranchée le <date> par <qui> » (ou « à trancher »), fichiers lus avec leur date (`lire-la-boutique.md` §1), fichiers manquants et le skill qui les produit.
- **Mots du propriétaire** : une ligne par mot du propriétaire repris de retours.md (date, citation courte, ce qu'elle décide).
- Tableau des écarts aux 11 lignes fixes de `lire-la-boutique.md` §4 (nombre de modèles ou de variantes compris), chaque ligne « aligné » ou « écart », chaque écart avec la version retenue et ce qu'il reste à aligner ; nombre de mécaniques en place et lesquelles suspendre si plus de deux.
- Fini quand : aucun fichier lu sans date, les 11 lignes présentes, aucun écart sans version retenue.

## 1. Véhicule et prix d'entrée
- Point A et point B dans les mots comptés du client (étude section 5 et verbatims), public visé par chaque offre, prix d'entrée et ce qu'il fait entrer, prix du marché comparé (source datée).
- Fini quand : on sait à qui s'adresse chaque palier et pourquoi ce prix-là.

## 2. Paliers et coûts réels
- Par palier : unités, prix, prix par unité, contenu (variantes au choix), avantage en plus, transport du colis commun (devis daté ou HYPOTHÈSE), catégories douanières, valeur en douane, colis, bonus et son coût, port facturé, remise moyenne.
- Prix barré : aucun barré de baisse de prix ; un barré de LOT se contrôle sur les trois points de `construire-offre.md` §6 bis (N x prix unitaire affiché le même jour, dit sur la page, sans pourcentage ni mot de baisse) : conforme, il est cité (décision, date, « conforme à §6 bis ») ; non conforme, l'écart et sa correction vont dans les Décisions attendues. Le texte écrit par le skill reste « X € de moins qu'à l'unité ».
- Fini quand : chaque coût a une source ou une étiquette HYPOTHÈSE avec le pire cas calculé.

## 3. Marge par palier, CPA maximal, ROAS d'équilibre et présélection
- **Bloc ```` ```json ```` daté** : l'entrée complète du script (`couts-par-palier.md` §6). Le script lit ce bloc : `python scripts/offre.py OFFRE.md --trafic=<source>`.
- Sortie du script par source de trafic, en central, en pire cas colis séparés (sans devis) et en **pire cas TVA (colonnes « CM2 pire cas TVA » et « CPA max HT pire cas TVA » obligatoires tant que la case TVA est vide)**.
- Ligne « mix des paliers : attendu (HYPOTHÈSE) ou réel lu le <date> » et, dessous, les trois ROAS du mix de paliers (équilibre, cible, perte de 20 %), plus le plafond du coût d'un ajout au panier (sortie du script, `juge-rpv.md` §2 ; ce n'est pas le MER de la boutique), avec la date du prochain recalcul (2 semaines ou prochain changement d'offre).
- Offre en place et offre proposée côte à côte (contenu, prix, port, garantie, bonus, CM2, ROAS d'équilibre calculés) quand on refait l'offre : jamais un ROAS « annoncé » par une source.
- Sous le tableau : roue en deux colonnes (part attendue et 100 %), sensibilités (un point de frais de paiement ; +10 % sur achat et transport ; ±0,5 point de conversion du meilleur cas, avec la tranche de prix retenue, `couts-par-palier.md` §5 bis), code créateur par source (remise + commission) s'il y en a un, taux de paiement et sa source (forfait lu, ou HYPOTHÈSE), litiges (taux, frais, coût par palier), cotisations (somme et ses termes datés), CPA maximal avec réachats seulement si `reachat_60j` est mesuré sur 30 clients.
- La ligne `palier | CM2 € par commande | ordinaire (règle de la grille) | retenu ou non, pourquoi`, la présélection par source de trafic (règle du trafic froid comprise), la baisse de conversion tolérée qui la justifie, la CM2 pondérée, l'écart avec la décision du propriétaire s'il y en a une, la position face au plafond de ROAS et au CPA plausible.
- Fini quand : la présélection est calculée et dite (ou « aucune : pub froide perdante »), le bloc JSON est présent et daté.

## 4. Paquet de valeur et bonus
- Chaque bonus : ce qu'il est (nommé exactement), l'objection comptée à laquelle il répond, son coût, sa catégorie, son état (existe, à créer, par qui), « ne pas annoncer avant qu'il existe », et le test « avec ou sans lui » prévu en section 9.
- Options de panier (`construire-offre.md` §7 bis) : chacune, son service réel, son prix, « non cochée », ou « aucune ».
- Fini quand : aucun bonus affiché n'est encore à créer.

## 5. Garantie et retours
- Promesse exacte, durée, conditions, qui paie le retour, adresse de retour, socle légal cité à part, retour partiel d'un lot (prix par unité payé), port standard remboursé en rétractation, rupture d'une variante, coût des renversements forts (sortie du script), décisions attendues du propriétaire.

## 6. Livraison et seuil de gratuité
- Port par palier, seuil et la sortie du script (panier qui l'atteint juste, CM2), délai affiché et sa source, option rapide, réglages Shopify que l'agent boutique doit faire.

## 7. Raison d'acheter maintenant et calendrier
- Ligne d'urgence en place (exacte), et le calendrier par période (dates, mécanique, fin, préparations), dates limites calculées par script ; produit venu de Chine : fermeture du Nouvel An chinois et date limite de commande au fournisseur (`calendrier-offres.md` §5 bis) ; précommande : date d'expédition écrite, débit, annulation (§5 ter) ; une saison propre au produit sur le modèle de `exemples/calendrier-saison-ski-2027.md`.

## 8. Après paiement
- Moments utilisés (panier, après paiement, remerciement, e-mail), offre de chacun avec sa formulation exacte (sans barré ni pourcentage sur une boutique neuve) et le texte du bouton (« Ajouter pour X € »), prix plancher et prix retenu, 2e offre (seulement après un oui et après 30 commandes, `apres-paiement.md` §2) ou « aucune », transmission de la commande au fournisseur après la fenêtre, cohérence avec les paliers, appli nécessaire et son coût (accord du propriétaire).

## 9. Tests prévus et juge
- Tests classés (un changement par test), hypothèse, variantes, mesure (profit par visiteur ; profit après pub pour 1 000 impressions si l'offre est écrite dans la créa), méthode de mesure par version (UTM, attribut de panier, `juge-rpv.md` §4 bis), méthode du prix d'entrée (§4 ter), seuil (30 commandes par offre ET 20 % d'écart) ou date d'arrêt, décision prévue ; pour chacun : « non jugeable avant N commandes cumulées », N et la durée estimée ; ce que le budget de pub écrit (le plafond de la boutique) peut et ne peut pas juger ; écart détectable avec le trafic attendu ; repères de budget des formations écrits à côté du plafond, jamais à sa place ; « valeur client non mesurée » tant que le réachat à 60 jours n'est pas mesuré sur 30 clients (`juge-rpv.md` §2 bis).

## Fin du fichier
« Décisions attendues du propriétaire » (numérotées, classées par euros en jeu, chacune avec son coût ou son risque ; les 3 premières reprises dans le résumé de tête), « À relire dans Shopify » (si la boutique n'a pas été lue), « Ce qui ferait changer l'offre » (devis, premières ventes, réponse du SIE sur la TVA...), puis « Annexe : sorties du script » (commande lancée, date, tableaux et alertes bruts).
