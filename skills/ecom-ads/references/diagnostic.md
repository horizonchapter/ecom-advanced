# Diagnostic d'une pub vidéo à partir de ses chiffres (0.16.0, 2026-11-28)

Les repères ci-dessous sont des ordres de grandeur d'usage courant, ESTIMÉS, pas des règles. Ils varient selon le produit, le prix, le pays et la période. La vraie référence est la médiane de TES propres pubs : dès 10 pubs suivies, comparer à cette médiane.

Principe : « le hook, c'est les 3/4 de la pub » est vrai pour les VUES, faux pour les VENTES. On lit les 4 chiffres dans l'ordre (accroche, rétention, clic, conversion) et on ne change que le premier maillon faible.

## Définitions (toujours dire laquelle on utilise)
| Mesure | Calcul | Ce qu'elle juge |
|---|---|---|
| Hook rate | lectures de 3 secondes / impressions (Meta) ; vues de 2 secondes / impressions (TikTok) | les 2 à 3 premières secondes |
| Hold rate | ThruPlay / lectures de 3 secondes (ThruPlay = vidéo vue jusqu'au bout ou au moins 15 s) | la suite de la vidéo, parmi ceux que le hook a retenus |
| Courbe de rétention | part des spectateurs encore là à chaque seconde | la seconde exacte du drop |
| CTR lien | clics sur le lien / impressions | l'envie d'en savoir plus, l'angle et l'offre |
| CPM | dépense / impressions x 1 000 | le coût de l'audience, la qualité perçue de la pub |
| CPC lien | dépense / clics sur le lien | CPM et CTR combinés |
| Passage clic-vue | vues de la page de destination / clics sur le lien | la vitesse de la page sur mobile (sous 60 % : page en cause) |
| Coût par vue de page | dépense / vues de la page de destination | le vrai coût d'un visiteur, à comparer au coût maximal par vue (`seuils-economie.md` §4) |
| Taux d'ajout au panier | ajouts au panier / visites de la page | la page produit et l'offre |
| Taux de conversion | achats / visites de la page | la page, l'offre, le paiement |
| CPA | dépense / achats | à comparer au CPA maximal |
| ROAS | chiffre d'affaires / dépense | à comparer au ROAS d'équilibre |

Hook rate et hold rate ne sont pas des mesures natives de Meta : ce sont des calculs personnalisés à créer dans le gestionnaire à partir de « lectures de 3 secondes », « ThruPlay » et « impressions » (définitions lues le 2026-11-27 dans l'aide Meta Business, « About Video Ad Metrics », en extrait). Certains comptes et certains prompts calculent le hold rate en ThruPlay / impressions : les valeurs sont alors bien plus basses. Écrire la formule utilisée en tête de chaque diagnostic et ne jamais comparer deux pubs calculées autrement. Le hook rate TikTok (2 s) gonfle par construction : ne jamais le comparer à celui de Meta (VÉRIFIÉ (source secondaire : recherche du chantier, 28/11/2026)).

## Repères de départ (ESTIMÉS, sources non officielles)
Hook rate sous 25 % = faible, au-dessus de 30 % = solide (une moyenne de 25,44 % sur 88 329 pubs vidéo de vente Meta est citée par un fournisseur, 2026 : ESTIMÉ, source non ouverte). Hold rate (sur lectures de 3 s) : 10 à 15 % = correct, en dessous = faible ; les sources publient de 12 à 50 % et se contredisent : comparer à sa propre médiane. CTR lien sous 1 % = faible.
Repères du PDF  (produit de 40 à 60 € en Europe, ESTIMÉ, lus dans ses tableaux le 28/11/2026) : ils recoupent ceux-ci (CTR sous 1 % faible ; CPM au-dessus d'environ 25 € cher) et ajoutent un CPC lien, bon sous environ 0,80 €, mauvais au-dessus d'environ 2 € ; un auteur de vidéo juge le premier jour d'une CBO à un CPC sous environ 1,30 à 1,40 € (ESTIMÉ, `recettes-operateurs.md` §1). Leurs bornes de CPA et de ROAS ne sont pas reprises : sans lien avec la marge, elles sont fausses pour un autre prix ; le juge reste le CPA maximal calculé. Ces repères classent un symptôme, ils ne coupent rien seuls (1 000 impressions à 1 % = 10 clics : bruit).
Un seul repère par mesure. Le hold rate « sur impressions » vaut hook rate x hold rate (30 % x 15 % = 4,5 %) : un « 5 % sur impressions » lu ailleurs décrit donc une bonne pub, pas un minimum ; ne pas mélanger les deux bases. Taux de conversion d'une boutique à produit unique : très variable ; repère de boutique ÉTABLIE souvent entre 1 et 4 % ; boutique NEUVE sans avis : 0,5 à 2,5 %, central 1,2 % (ESTIMÉ, `expert-ecom/references/economie-unitaire.md` §5). Jamais le repère d'une boutique établie pour une boutique neuve.
Pas de conclusion sous environ 1 000 impressions par pub pour le hook rate, ni sous une centaine de visites pour le taux de conversion, ni sur le CPA sous le nombre minimal d'achats écrit avant le test (repère ESTIMÉ : 5 par pub ; seuils-economie.md §5). Sous ces volumes : « pas assez de données », la dépense qui manque pour conclure, et la décision prise sur les indicateurs avancés (coût par ajout au panier et par paiement commencé, seuils-economie.md §4).

## Juges du compte, au-dessus de la pub
| Mesure | Calcul | Ce qu'elle juge | Alerte |
|---|---|---|---|
| MER | CA net Shopify / dépense marketing TTC de toutes les plateformes | la santé du compte entier : seul juge final avec le solde bancaire | sous le MER d'équilibre calculé (`expert-ecom/references/economie-unitaire.md` §2), jamais sous un « 2 » de formation |
| Coût par nouveau client, MER nouveaux clients | dépense pub / nouveaux clients ; CA des premières commandes / dépense pub | si la pub recrute encore ou si le compte vit de ses anciens clients | coût par nouveau client au-dessus du CPA maximal de la 1re commande (`seuils-economie.md` §2 bis) |
| Marge de contribution après pub | (CA - coût produit livré - autres coûts variables - pub) / CA | le profit réel par vente | danger sous environ 15 % (ESTIMÉ, guide d'opérateur) |
| RPV et profit par visiteur | CA / sessions ; CM2 total / sessions | l'offre et le tunnel entier, ajouts après paiement compris | se compare entre deux offres (`ecom-offre/references/juge-rpv.md`), jamais la conversion seule |
ROAS de la créa, ROAS de la campagne, ROAS du compte et MER ne disent pas la même chose : on décide de haut en bas (compte, campagne, créa), jamais l'inverse.

## Règle de rôle (avant de couper)
Une créa se juge sur SON rôle : une TOFU sur hook rate, hold rate et CTR ; une BOFU sur le profit ; une statique d'offre en froid (compte sans reciblage, `media-buying.md` §5) sur le CTR lien et le CPC ou le coût par vue de page, jamais sur un hook rate. Une TOFU aux bons chiffres d'engagement qui nourrit les ventes d'une BOFU ne se coupe pas parce que son ROAS est moyen (`media-buying.md` §6). Si toute la dépense part sur une statique BOFU non rentable, alors ce sont les TOFU qui ne retiennent pas : on retravaille les vidéos.

## Pièges de lecture
1. Bon hook rate, zéro vente : accroche appât, sans lien avec la suite (`hooks.md` §0).
2. CPA bas sur un produit souvent retourné : produit toxique ; lire remboursements et litiges avant de féliciter.
3. « Meta dépense tout sur les TOFU puis bascule sur les BOFU » ne veut rien dire seul : ce schéma n'apparaît qu'après plusieurs milliers d'euros (ESTIMÉ, un praticien).
4. Hook rate comparé à un repère public : un hook rate se compare à SON compte et à la même formule ; les moyennes publiées (25,44 % sur 88 329 pubs vidéo de vente, médiane de 30,5 % sur 60 marques) sont ESTIMÉ (annoncées par Billo et MHI Growth Engine, pages non ouvertes).
5. Délai de livraison de 20 jours ou plus : il freine la conversion avant tout le reste (ESTIMÉ, un praticien) ; aucune pub ne corrige un délai.
6. Pub qui prend toute la dépense 3 à 4 jours sans rentabilité : mécanisme mal compris ou appel faible, on l'itère avant de la couper.

## Base des ventes
Les deux bases se trompent en sens contraire (`structure-campagne.md` §3) : Meta (vue à 1 jour, conversions modélisées) compte souvent plus que Shopify ; les UTM en dernier clic comptent moins, surtout pour les TOFU. Donc : le compte se juge au MER ; chaque pub se lit sur les deux bases côte à côte, plus les réponses « comment nous avez-vous connus ? » ; une TOFU n'est jamais coupée sur la seule base UTM. Écrire les bases utilisées et la fenêtre d'attribution en tête du diagnostic.
Valeur client : coût par nouveau client et MER sur nouveaux clients chaque semaine (`seuils-economie.md` §2 bis) ; réachat INCONNU tant que Shopify n'a pas 90 jours de clients ; aucun CPA jugé « rentable sur la durée » avant.

## Arbre de décision
1. **Hook rate faible** : le souci est dans les 3 premières secondes. Vérifier dans l'ordre (grille de analyse-10s.md) : mouvement dès l'image 0, une seule chose à regarder, texte lisible en 1 seconde et hors interface, la cible se reconnaît dans la scène, émotion, curiosité, solution montrée trop tôt, mots du client, lien clair avec le produit, forme déjà vue partout dans la niche (usure). Action : 3 nouvelles OUVERTURES (hooks.md) de familles différentes sur la même suite (si le propriétaire écrit ses hooks : 3 briefs qui nomment le point raté et le type à essayer).
2. **Hook rate correct, hold rate faible** : le hook promet quelque chose que la suite ne tient pas, ou la suite est lente. Lire la courbe : la seconde du drop. Action : resserrer 3 à 10 s, montrer le mécanisme au lieu de le dire, couper tout plan de plus de 2 secondes sans information, placer une relance (révélation, « VS », drop musical) avant le drop. Ne pas refaire le hook.
3. **Hook et hold corrects, CTR lien faible** : on regarde mais on ne veut pas le produit, ou le moment produit est trop faible (le produit n'est pas la cause de la réaction). Action : tester un autre angle de l'étude, rendre le produit responsable de la chute, montrer l'offre et la garantie plus tôt.
4. **CTR correct, peu d'ajouts au panier** : la page ne tient pas la promesse de la pub (message différent, prix surprise, page lente, taille ou livraison floues). Action : aligner le haut de page sur le hook gagnant (même mot, même scène, même prix), passer la grille de ecom-page-produit.
5. **Ajouts au panier corrects, peu d'achats** : frais ou délai découverts tard, paiement express absent, manque de confiance. Action : frais et délai visibles dès la page, moyens de paiement, garantie près du bouton. Si la page est propre, c'est l'offre : changer l'offre ou le prix (ecom-offre ; un opérateur juge le changement 2 à 3 jours après, ESTIMÉ), jamais en cours de test.
6. **Tout est correct mais CPA au-dessus du CPA maximal** : la pub fonctionne, c'est l'économie qui ne tient pas. Action : panier moyen (lots, présélection : règle d'ecom-page-produit, la carte à la plus forte marge en euros par commande parmi les lots qu'un acheteur ordinaire peut vouloir), prix, coût produit. Renvoyer à decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) ; refaire des pubs n'y changera rien.
7. **CPM très haut avec de bons taux** : audience trop étroite, période chère (novembre et décembre : coefficient de saison, `seuils-economie.md` §7) ou pub mal notée. Action : élargir, comparer aux autres pubs de la même semaine et au CPM des 30 jours d'avant avant de conclure.
8. **Résultats qui baissent sur une pub ou une échelle qui gagnait** : lire d'abord fréquence, portée et CPM, puis le ROAS. Fréquence des 7 derniers jours comparée à celle des 30 jours, jamais à un seuil fixe : fréquence en hausse, portée qui stagne et CTR en baisse = poche saturée ; CPM en hausse avec fréquence stable = enchère plus chère (saison, concurrence), pas la créa. Puis les signes d'usure-innovation.md (étiquette de fatigue, CTR en baisse plusieurs jours, hook rate en baisse) sur 7 jours contre 30 jours. Action : monter d'un niveau sur l'échelle d'innovation, ou ouvrir une nouvelle poche (`scaling.md` §4), au lieu de refaire la même pub ou de baisser le budget sur un seul mauvais jour.

## Diagnostic organique (avant de payer), lu par le propriétaire à J+2
Statistiques TikTok et Instagram de NOS vidéos : durée moyenne vue et part vue en entier ; courbe de rétention (elle donne la vraie seconde du drop) ; sources de trafic, visites du profil, clics sur le lien en bio ; partages et commentaires par vue. Comparer à la médiane du compte. Seuil pour PROPOSER de pousser une vidéo en pub (ESTIMÉ, à régler sur 10 vidéos) : vues à J+2 au moins 2 fois la médiane du compte et part vue en entier au-dessus de la médiane, avec un son commercial ou sous licence (execution-video.md §3). Compte neuf : sous 3 vidéos publiées, aucune médiane, aucune proposition de pousser (publier d'abord) ; de 3 à 9 vidéos, médiane provisoire des vidéos publiées, étiquetée HYPOTHÈSE ; à 10, médiane du compte. Aucun seuil en vues absolues : il serait inventé. Le geste de payer reste celui du propriétaire.

## Signaux qualitatifs (gratuits, à noter avec les chiffres)
- Commentaires qui réclament la suite : envie de série (format feuilleton).
- Commentaires « déjà vu », « encore cette pub » : usure.
- Questions répétées (taille, délai, prix) : objection à traiter dans la pub ET à côté du bouton de la page.
- Beaucoup de vues, peu de clics, commentaires sur la blague et pas sur le produit : le moment produit est trop faible.

## Suivi hebdomadaire (colonnes de `strategie/SUIVI-PUBS.md`, rempli chaque lundi)
- Une ligne par pub et par semaine : nom (`AAAAMMJJ_produit_angle_hookNN_format_vN`), page d'arrivée, dates, dépense affichée, impressions, portée, fréquence sur 7 jours, CPM, hook rate et hold rate (formules écrites), CTR lien, vues de page, ajouts au panier, paiements commencés, achats Meta (7 jours clic, 1 jour vue) et commandes Shopify par UTM côte à côte, nouveaux clients et coût par nouveau client, CPA et ROAS sur chaque base, score de retours clients.
- Une ligne compte : MER, MER sur nouveaux clients, réponses à « comment nous avez-vous connus ? », colonnes d'attribution incrémentale si elles sont affichées (lecture directionnelle).
- Un onglet pour les vidéos organiques (vues à J+2, part vue en entier, médiane du compte).
- Comparaisons : 7 jours contre les 30 jours d'avant ; jamais un seuil fixe de fréquence ou de CPM.

## Rendu
Formule utilisée · base des ventes (Shopify par UTM ou Meta) et fenêtre d'attribution · chiffres reçus (N/A pour les absents) · volume suffisant ou non · seconde du drop si la courbe est fournie · cause la plus probable en 1 phrase · preuve · 3 actions classées · ce qu'on ne peut pas conclure.
