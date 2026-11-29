# La pub selon le marché (tous les pays de vente en ligne)

Version 0.19.0, rédigé le 2026-11-28. À charger dès que le plan touche un pays, une devise ou une plateforme dont la règle change selon le pays. Profil complet des marchés (taille, paiements, droit, taxes, statut d'entreprise) : `expert-ecom/references/marches-monde.md` (écrit par un autre agent : renvoi au nom du fichier, jamais recopié ici). Ce fichier ne porte que ce qui change POUR LA PUB.

## 1. Le marché se lit, il ne se suppose pas
- Marché(s) cible(s), devise, langue, statut du vendeur et pays de facturation du compte pub : lus dans DECISIONS.md, OFFRE.md, STATE.md et `administratif/` de LA boutique. Aucun de ces points n'a de valeur par défaut dans ce skill.
- Un point absent : une question courte au propriétaire, ou les options avec leur conséquence (ex. « diffuser aux États-Unis : CPM le plus haut du tableau §2, taxe de vente à gérer, pas de frais Meta ; diffuser au Royaume-Uni : 2 % de frais Meta et de Google, TVA UK à prévoir »). Jamais « France » ni « franchise » écrits pour combler un trou.
- Un plan multi-pays : un ensemble ou une campagne par pays ou par langue (les CPM, la TVA, les frais et la créa diffèrent) ; le script `plan_test.py` se lance une fois par pays, avec `pays`, `tva_pub_pct`, `devise`.

## 2. CPM indicatifs par pays (Meta, e-commerce)
Source : Lebesgue, « Facebook Ads CPM by Country », benchmark e-commerce 2026, page datée du 27/07/2026, ouverte le 28/11/2026 (VÉRIFIÉ, source secondaire ; méthode, échantillon et période de calcul non publiés : ESTIMÉ pour tout usage de calcul). Valeurs en USD par 1 000 impressions.
| Niveau | Pays (CPM) |
|---|---|
| Très haut | États-Unis 16,08 ; Qatar 12,67 ; Arabie saoudite 12,01 |
| Haut | Royaume-Uni 11,81 ; Australie 11,63 ; Canada 11,47 ; Émirats 10,00 |
| Moyen-haut | Allemagne 9,05 ; Nouvelle-Zélande 9,01 ; Danemark 8,74 ; Autriche 8,63 ; Pays-Bas 8,58 ; Suisse 8,40 ; Irlande 8,26 ; Suède 8,12 ; Belgique 7,96 ; Finlande 7,72 ; Norvège 7,31 |
| Moyen | France 6,95 ; Espagne 6,65 ; Italie 6,06 ; Portugal 6,02 ; Japon 6,73 ; Singapour 7,21 ; Pologne 5,55 ; Tchéquie 5,70 |
| Bas | Mexique 3,92 ; Brésil 2,63 ; Chili 2,44 ; Colombie 2,00 ; Inde 1,36 |
- Un autre jeu de données (Superads, fenêtre glissante de 13 mois, ouverte via extrait) donne la France à 8,06 pour une moyenne mondiale de 20,59 : les deux sources ne se comparent pas (mesure et période différentes). Conclusion : l'ordre des pays est stable, la valeur absolue est une plage. Écrire « CPM X à Y, ESTIMÉ » et saisir `cpm` en trois cas dans le script ; remplacer par les CPM du compte dès le premier test.
- Un CPM haut n'est pas un mauvais marché : le panier, la marge et la conversion décident (CPA maximal, `seuils-economie.md`). Un CPM bas avec panier bas et paiement à la livraison très répandu (Golfe, Amérique latine) donne souvent un CPA réel plus dur : le taux de livraison effective entre dans le calcul (ESTIMÉ).
- Saison : novembre et décembre x 1,3 (règle du script), semaine Black Friday - Cyber Monday x 1,66 ; hors fêtes, les pics locaux (§8) comptent aussi.

## 3. Frais et taxes que la plateforme ajoute selon le pays
- **Meta, frais de localisation** : annoncés le 10/03/2026, en vigueur le 01/07/2026 : Royaume-Uni 2 %, France 3 %, Italie 3 %, Espagne 3 %, Autriche 5 %, Turquie 5 % (ESTIMÉ : presse spécialisée concordante via extraits de recherche, page d'aide Meta non ouverte). Calculés selon le pays de l'audience, pas celui du vendeur ; la TVA s'applique sur le total. Hors liste : 0 au 28/11/2026 ; revérifier chaque trimestre (le tableau `FRAIS_PAYS` du script).
- **Google Ads, surcharges** (VÉRIFIÉ, support.google.com/google-ads/answer/9750227, ouverte le 28/11/2026) : France 2 % puis 3 % au 01/01/2027 ; Italie 2,5 % puis 3 % au 01/01/2027 ; Espagne 3 % ; Autriche 5 % ; Royaume-Uni 2 % ; Turquie 4,5 % puis 2,25 % au 01/01/2027 ; Canada et Inde : plus de surcharge (Canada : supprimée depuis le 01/07/2025, abrogation de la taxe confirmée le 26/03/2026). Facturées selon les impressions ou clics servis dans le pays, quel que soit le pays du vendeur.
- **TVA ou taxe sur la pub** : facturée selon le pays de facturation du compte pub et le statut du vendeur ; elle devient un coût pour un vendeur non assujetti, et se récupère ou s'autoliquide pour un vendeur assujetti (règle exacte : `expert-ecom/references/marches-monde.md` et le comptable). Saisir `tva_pub_pct` : le script n'a plus de défaut sûr et compte 20 % avec alerte quand il est absent.
- **Devise** : le compte pub a une devise ; elle ne se change pas après création (HYPOTHÈSE d'opérateur : à vérifier dans l'aide de la plateforme) ; un compte en USD qui diffuse en Europe expose le vendeur au change. Saisir `devise` dans le plan.

## 4. Règles publicitaires par marché (à ouvrir sur la source officielle avant usage ; tout ESTIMÉ ici = connaissance d'opérateur non rouverte ce jour)
| Marché | Ce qui encadre la pub | Pièges propres |
|---|---|---|
| États-Unis | FTC Act, Endorsement Guides (divulgation d'un lien matériel : #ad lisible), règle FTC sur les faux avis et témoignages (en vigueur depuis oct. 2024) ; lois d'État sur le renouvellement automatique ; FDA et FTC pour les allégations de santé ; TCPA pour SMS | « made in USA » : règle stricte ; avant/après exigeant des preuves ; prix affichés hors taxe de vente (normal) ; Prop 65 en Californie |
| Royaume-Uni | Codes CAP et BCAP appliqués par l'ASA ; loi DMCC 2024 (pratiques commerciales, faux avis, prix, amendes proportionnelles au chiffre d'affaires) ; pubs alimentaires HFSS encadrées | prix TTC affichés ; « free » et comparatifs surveillés ; allégations santé : liste autorisée |
| Union européenne | Directive pratiques commerciales déloyales et son annexe de pratiques toujours interdites ; directive Omnibus : prix barré = prix le plus bas des 30 jours précédents (ESTIMÉ, à ouvrir) ; règlement allégations nutrition et santé ; règles cosmétiques | chaque pays ajoute sa couche : Allemagne (UWG, concurrence déloyale ; avertissements payants entre concurrents, ESTIMÉ), France (L121-1 et suivants, existant dans `conformite-pub.md`), Italie, Espagne, Pays-Bas (ACM) |
| Canada | Loi sur la concurrence (prix, déclarations trompeuses, prix à l'affichage) ; Québec : charte de la langue française, pub destinée aux moins de 13 ans interdite (ESTIMÉ) | bilinguisme au Québec ; prix en CAD hors taxes affichés selon la province |
| Australie | Australian Consumer Law (ACCC) ; produits thérapeutiques : règles TGA très strictes sur la pub | allégations de santé ou de perte de poids : risque élevé ; garanties légales non excluables |
| Nouvelle-Zélande | Fair Trading Act ; Advertising Standards Authority | prix TTC ; allégations vérifiables |
| Suisse | Loi contre la concurrence déloyale ; ordonnance sur l'indication des prix | prix TTC en CHF ; trois langues nationales |
| Golfe (Émirats, Arabie saoudite, Qatar, Koweït) | Licences ou permis pour les créateurs et la publicité par influence (Émirats : permis de publicité des créateurs ; Arabie saoudite : licence de créateur ; ESTIMÉ, à ouvrir) ; contenu soumis aux normes culturelles et religieuses | produits interdits ou restreints par pays ; paiement à la livraison très courant ; saison du Ramadan |
| Amérique latine (Brésil, Mexique, Chili, Colombie) | Brésil : code de la consommation, droit de rétractation de 7 jours, autorégulation CONAR ; Mexique : PROFECO (ESTIMÉ) | paiement local (Pix, boleto, OXXO), livraison lente et douane lourde pour un envoi international, devises volatiles |
Règle d'agent : pour un pays absent du tableau (Japon, Corée, Inde, Turquie, Afrique du Sud, Asie du Sud-Est...), écrire « règles non lues : INCONNU » et ne pas diffuser avant lecture de la source officielle du pays.

## 5. Catégories sensibles : ce qui change d'un pays à l'autre
| Catégorie | États-Unis | UE et Royaume-Uni | Australie, Canada | Golfe |
|---|---|---|---|---|
| Compléments, perte de poids, santé | allégations santé : FDA et FTC ; Meta et TikTok restreignent | listes d'allégations autorisées (UE : règlement 1924/2006, ESTIMÉ) ; Royaume-Uni : ASA | TGA (AU) très strict ; Santé Canada | souvent interdit ou licence |
| Cosmétique | allégations de soin = produit réglementé (FDA, ESTIMÉ) | personne responsable et notification (UE : CPNP ; UK : SCPN) | règles propres | enregistrement par pays |
| Alcool, vape, tabac, CBD | permis par État ; plateformes : interdit ou limité | UE : très encadré ; CBD : variable par pays | restrictions fortes | interdit en général |
| Enfants et bébés | COPPA, CPSC | normes jouets et puériculture, GPSR | règles propres ; Québec : pub aux moins de 13 ans interdite | contrôles à l'import |
| Armes et accessoires | interdit en pub chez Meta et TikTok | interdit | interdit | interdit |
| Produits d'adulte, paris, crypto | restreints ou interdits ; licences | restreints ; licences nationales | restreints | interdits |
Les catégories spéciales de Meta (crédit, emploi, logement, enjeux sociaux) limitent le ciblage aux États-Unis, au Canada et dans d'autres pays (ESTIMÉ) : une boutique de produits n'y entre normalement pas. Une pub refusée dans un pays peut passer dans un autre : jamais de contournement par un nouveau compte (`comptes-blocages.md`).

## 6. TikTok et TikTok Shop selon le pays
- **Boutique TikTok Shop** : annonce TikTok du 28/05/2026 (newsroom, ouverte via extrait : ESTIMÉ) : Autriche, Belgique, Pays-Bas et Pologne rejoignent le 15/06/2026 la France, l'Allemagne, l'Irlande, l'Italie, l'Espagne et le Royaume-Uni, soit 10 pays d'Europe, avec un compte vendeur pour « Vendre à travers l'Europe » (ESTIMÉ). Autres marchés d'après des blogs qui se contredisent : États-Unis, Asie du Sud-Est (Indonésie, Malaisie, Philippines, Singapour, Thaïlande, Vietnam) ; Japon, Mexique, Brésil : programme d'affiliation ou boutique, INCONNU ; Canada et Australie : INCONNU (non confirmé). La liste bouge : ouvrir la page vendeur officielle du pays avant tout plan, et la dater.
- **Conditions vendeur** (entité locale ou transfrontalière, documents, entrepôt, TVA) : propres à chaque pays, INCONNU tant que la page vendeur du pays n'est pas lue ; un statut d'entreprise qui n'existe pas dans le pays peut bloquer l'inscription.
- **Pubs** : GMV Max seul type de pub TikTok Shop depuis juillet 2025 (VÉRIFIÉ, `organique.md` §8) ; le reste du plan TikTok (hors boutique) vaut dans tous les pays où l'appli est disponible. Règles de contenu, de catégories et de mention publicitaire : celles du pays de diffusion.
- **Spark Ads et créateurs** : contrats et droits : droit du pays du créateur ; mention « Publicité » selon le pays (ASA, FTC, DGCCRF...).

## 7. Créa et page selon le marché
- Langue du pays, pas une traduction littérale : l'étude de cible se fait dans la langue des avis (`ecom-etude-cible/references/sources-avis-par-pays.md`) ; hooks écrits dans le registre du pays (tu, vous, Sie, du, tu/usted) ; humour, unités (cm contre pouces, kg contre lb, °C contre °F), format de date, devise et symbole.
- Prix : Amérique du Nord, prix hors taxe de vente ; UE, Royaume-Uni, Australie, Nouvelle-Zélande, Suisse, Golfe : prix toutes taxes comprises. Le prix de la pub est celui de la page et de la devise de la page.
- Livraison : annoncer un délai réaliste vers LE pays (douane, transporteur local) ; un délai de 3 à 4 semaines convient mal à un marché habitué à 2 jours (États-Unis, Royaume-Uni, Allemagne) : le dire franchement ou changer de fournisseur ; l'accord de livraison n'est pas un argument créatif.
- Paiement : montrer à la page les moyens du pays (`expert-ecom/references/marches-monde.md`) ; en Pologne, aux Pays-Bas, en Suisse ou en Allemagne, un checkout sans BLIK, iDEAL, Twint ou facture/Klarna perd des commandes (ESTIMÉ).
- Créateurs et UGC : un créateur du pays, avec sa voix ; un produit tourné par un seul acteur pour dix marchés s'use dans chacun.

## 8. Saison et calendrier par marché (dates à recalculer chaque année)
- Commun : Black Friday et Cyber Monday (fin novembre) ; Noël ; Saint-Valentin (14/02) ; soldes réglementés dans certains pays (France : calendrier légal ; Allemagne : plus de soldes d'État ; Royaume-Uni : Boxing Day, 26/12 ; Australie : Boxing Day et Click Frenzy ; Chine et Asie : Singles Day, 11/11).
- Fête des mères : États-Unis, Canada, Australie, Pays-Bas : mai ; Royaume-Uni et Irlande : mars ; France : fin mai ou juin ; Fête des pères : juin dans la plupart ; Australie : septembre ; Pays-Bas : Sinterklaas le 5/12 ; pays nordiques : Lucia le 13/12 (ESTIMÉ, dates à vérifier au calendrier du pays).
- Hémisphère sud (Australie, Nouvelle-Zélande, Brésil, Chili, Afrique du Sud) : saisons inversées ; un produit d'hiver se vend en juin-août ; Noël tombe en été.
- Ramadan et Aïd (Golfe) : période de forte achat et de CPM élevé ; le Ramadan 2027 commence autour du 8 février 2027 (ESTIMÉ, calcul astronomique, à confirmer par calendrier officiel).
- Saison de pub = CPM : multiplier par le coefficient mesuré du pays dès qu'on a un compte ; sans mesure, `coef_saison` écrit avec sa source.

## 9. Ce qui ne change pas d'un pays à l'autre
L'économie avant la créa, un test à la fois, la coupe et la garde écrites avant, le hook qui fait les vues et l'offre qui fait les ventes, rien de faux, le propriétaire seul lance et paie. Le script `plan_test.py` s'applique à tout pays, avec ses entrées (`pays`, `tva_pub_pct`, `devise`).

## 10. Reste INCONNU (au 2026-11-28)
CPM réels par pays pour un produit donné (aucun compte) ; liste exacte et conditions de TikTok Shop hors Europe ; règles publicitaires du Japon, de la Corée, de l'Inde, d'Asie du Sud-Est, d'Afrique ; barèmes des permis de créateur du Golfe ; revérifier : Meta et TikTok 2027-02-28 (TikTok Shop) puis 2027-05-28 ; frais de localisation chaque trimestre ; surcharges Google chaque 1er janvier. À inscrire dans `expert-ecom/references/regles-datees.md` par l'agent qui en est propriétaire.
