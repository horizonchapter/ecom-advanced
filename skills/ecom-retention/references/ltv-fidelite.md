# LTV, réachat, fidélité, parrainage

À charger pour LTV, cohortes, réachat, fidélité, parrainage, abonnement. Rédigé le 2026-11-28 (0.1.0). Définitions : `expert-ecom/references/glossaire.md` §7 (LTV de marge, cohorte). Les offres (prix d'un lot famille, d'une précommande) se chiffrent avec ecom-offre.

## 1. LTV : la calculer, ne jamais la supposer
- **LTV de marge** = CM2 moyen d'une commande x commandes d'un client en 12 mois (24 mois pour un produit de saison) - remises de rétention accordées par client - coûts d'outils et de SMS ramenés par client (abonnements et crédits du mois / clients actifs) - cadeaux de parrainage par client. En chiffre d'affaires, elle ment ; sans ces coûts, elle gonfle et justifie un CPA trop haut : on la garde en marge nette de rétention.
- **Avant 6 mois de données** : commandes par client = 1 (HYPOTHÈSE prudente). Le CPA maximal reste celui d'une commande (`expert-ecom/references/economie-unitaire.md`).
- **Monter le CPA maximal sur la LTV** seulement si : cohorte d'au moins 100 clients, suivie au moins 6 mois, taux de réachat mesuré, et trésorerie qui tient le délai de retour sur investissement (`expert-ecom/references/tresorerie.md`). Sinon, refusé. HYPOTHÈSE d'opérateur sur les seuils.
- Calcul par script : `python scripts/retention.py taux <fichier>` (champs `cm2_moyen`, `commandes_par_client`, `fenetre_mois` (12, ou 24 pour un produit de saison ; affichée dans la sortie), `remises_retention_par_client`, `couts_outils_sms_par_client` ; cadeaux de parrainage comptés dans les remises).

## 2. Cohortes (où lire)
- Rapport des cohortes de l'admin Shopify (gratuit, `expert-ecom/references/outils-couts.md` §2) : clients du mois M, part qui recommande à M+1, M+3, M+6, M+12.
- Une cohorte de moins de 30 clients ne se lit pas (HYPOTHÈSE : une commande de plus ou de moins change le taux de plusieurs points).
- Repère tiers, tous secteurs : réachat moyen de 25 à 28 % (ESTIMÉ, Rivo, Opensend et une étude de boutiques Shopify, recherche G du 28/11/2026). Un produit d'hiver de faible prix sera très en dessous (HYPOTHÈSE) : ne jamais planifier sur ce repère.

## 3. Leviers de réachat pour un produit peu renouvelé (produit saisonnier ou durable)
Dans l'ordre de valeur probable (HYPOTHÈSE à mesurer) :
0. **L'upsell après paiement** : c'est le premier achat de rétention, fait dans la minute qui suit le paiement. Deux recettes annoncées par une vidéo de formation lue le 28/11/2026 (ESTIMÉ ; le chiffre d'affaires annoncé par l'auteur pour une seule appli n'est pas vérifiable) : le même produit avec une remise d'entrée, tant que l'avatar est mal connu ; puis le complément qui corrige un défaut du premier produit, plus fort mais qui demande de bien connaître le client. L'offre, son prix et son prix de référence sont décidés par ecom-offre (une remise affichée part du prix réellement pratiqué, L.112-1-1) ; ce skill en mesure l'effet sur la LTV, les retours et les contestations. Contrôles propres à la rétention : la confirmation A1 porte aussi l'article ajouté (ou un second e-mail de confirmation part), le délai de rétractation vaut pour lui, le relevé bancaire montre un débit de plus que le client doit reconnaître (descripteur, MARQUE.md), et un taux de contestations « non reconnue » qui monte après l'installation fait couper l'appli (HYPOTHÈSE d'opérateur). Appli : accord du propriétaire.
1. **Le lot** : un groupe achète en une fois ce qu'un client seul n'achèterait jamais ; c'est la vraie LTV de la première saison (ecom-offre).
2. **Le cadeau** : un acheteur pour soi devient offreur à Noël suivant ; segment « pour qui » (`campagnes-segments.md` §4).
3. **Des modèles inédits à chaque saison**, vendus aux clients déjà acquis : on fabrique le réachat par la nouveauté, pas par l'abonnement (idée de la recherche A §13, en nos mots).
4. **Le parrainage simple** (§5).
5. **La précommande des nouveautés** pour les anciens clients, seulement avec un délai écrit et tenable et un paiement clair (ESTIMÉ : règles de livraison et d'information, `expert-ecom/references/legal-vente-fr.md` §1).

## 4. Fidélité à points : non, pas maintenant
Première saison : refusée (peu de réachats, appli payante, complexité, promesse à tenir). À rouvrir quand la boutique compte au moins 300 clients et que le réachat à 6 mois d'une cohorte dépasse 10 % (HYPOTHÈSE d'opérateur). Avant cela, un e-mail VIP manuel fait le même travail (`flows-email.md` C3).

## 5. Parrainage
- Mécanique : lien ou code personnel partagé par le client lui-même ; les deux récompenses (parrain, filleul) n'existent que si la marge du palier les paie (calcul : `scripts/retention.py remise`).
- Versement après l'achat du filleul, une fois le délai de rétractation et de retour passé (anti-abus).
- La boutique n'écrit jamais au filleul avant qu'il ait lui-même consenti (`legal-email-sms.md` §6).
- Refusé : parrainage qui récompense un avis, faux parrains, récompense promise qui n'existe pas encore.

## 6. Abonnement
Hors sujet pour un produit qui ne s'use pas (il ne s'abonne pas). Pour un produit consommable plus tard : pas d'abonnement sans un historique de 1 000 à 5 000 commandes (ESTIMÉ, repère de formation cité par la recherche A §13 : vague de contestations au premier prélèvement), résiliation simple et en ligne, client prévenu avant chaque prélèvement, relevé bancaire qui montre la marque. Les règles françaises de résiliation en ligne sont à relire avant tout projet (HYPOTHÈSE, non vérifiées ici).
