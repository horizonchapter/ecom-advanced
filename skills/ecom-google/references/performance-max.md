# Performance Max : quand, structure, réglages, lecture honnête

Chargé pour « Performance Max », « PMax », « je lance une PMax ? ». Rédigé le 2026-11-28, étiquettes corrigées le même jour, complété le soir (seuils de passage côte à côte, PMax sans priorité automatique sur Shopping standard, page 15535462 ouverte). Bonnes pratiques Google pour les commerçants lues par la recherche G sur support.google.com/google-ads/answer/11546049 le 2026-11-28 ; revérifier le 2027-05-28.

## 1. La réponse courte à « je lance une PMax ? »
Petit budget : faire d'abord le calcul de `pmax-petit-budget.md` §1 (conversions attendues en 14 jours, durée possible du plafond) ; il peut répondre « non » seul.
Non tant que le compte n'a pas 15 conversions sur 30 jours (seuil de Google pour le ROAS cible en Shopping et Search, VÉRIFIÉ 6268637 ouverte le 2026-11-28 ; la page ne donne pas de seuil PMax : le reprendre ici est une HYPOTHÈSE de méthode), une mesure contrôlée et une vidéo propre (`google-ads-petit-compte.md`, étapes 3 et 4). Avant : Shopping standard au CPC manuel, qui montre les requêtes et coûte ce qu'on décide. Une PMax sur un compte vide dépense pour apprendre, et un budget de 150 € ne lui laisse rien apprendre.

Deux seuils de passage, côte à côte (aucun n'est une moyenne de l'autre) : 15 conversions sur 30 jours, seuil où Google rend le ROAS cible possible (VÉRIFIÉ, 6268637) ; environ 50 achats et 7 jours rentables d'affilée en Shopping standard, seuil prudent d'une agence (ESTIMÉ, méthode d'agence lue le 2026-11-28). Règle retenue pour un petit compte : le seuil de Google ouvre la discussion, celui de l'agence la décision, parce qu'une PMax mal nourrie dépense sur YouTube et Display sans qu'on lise pourquoi (HYPOTHÈSE de méthode).

## 1 bis. PMax et Shopping standard dans le même compte
Depuis octobre 2024, quand une PMax et une campagne Shopping standard du même compte visent le même produit, la PMax n'a plus la priorité automatique : c'est le classement d'annonce (Ad Rank) qui décide ; la priorité des mots-clés Search reste (VÉRIFIÉ, support.google.com/google-ads/answer/15535462, ouverte le 2026-11-28 ; annoncé par la presse spécialisée en octobre 2024). Garder un Shopping standard à côté d'une PMax est donc un choix valable, pas une erreur ; il garde la lecture des requêtes et le CPC manuel sur les produits qu'on surveille.

## 2. Structure de départ
- Une campagne, un budget ; on ne sépare que pour un autre pays, une autre langue, un autre ROAS cible ou des produits prioritaires (VÉRIFIÉ, 11546049).
- Dans la campagne, un groupe d'éléments (textes, images, vidéos, signaux, produits) par public ou thème distinct de l'étude (ex. bande de copains, couple, cadeau). Une fête = un nouveau groupe planifié, l'evergreen n'est pas touché (VÉRIFIÉ, 11546049).
- Groupes de produits découpés par étiquettes (`flux-produit.md` §7) : marge forte d'abord, produits sans impression relancés à part (ESTIMÉ, pratique d'opérateur).
- Monter en charge en dupliquant un groupe d'éléments qui marche plutôt que toute la campagne : une campagne neuve repart de zéro en apprentissage (ESTIMÉ, deux sources tierces dont une méthode d'agence lue le 2026-11-28).
- Le titre gagnant d'un test en Shopping standard (`flux-produit.md` §3) passe ensuite dans le flux qui nourrit la PMax ; on ne teste pas les titres dans la PMax, qui ne montre pas assez les requêtes (HYPOTHÈSE de méthode).

## 3. Flux seul ou complète
- « Flux seul » (aucun texte, image ni vidéo ajoutés) : Google fabrique alors des annonces avec le texte du flux et peut dépenser hors Shopping (ESTIMÉ, presse spécialisée 2026). Réservé par des opérateurs aux comptes à 50 à 100 conversions par mois (ESTIMÉ).
- Petit compte : Shopping standard, ou PMax avec des éléments soignés. Google annonce en moyenne 12 % de conversions en plus quand au moins une vidéo est fournie (VÉRIFIÉ que Google l'écrit ; effet réel ESTIMÉ). Sans vidéo fournie, Google en génère une, souvent médiocre (ESTIMÉ) : fournir une vraie vidéo verticale et une horizontale (ecom-ads).

## 4. Réglages qui protègent un petit budget
- Signaux d'audience : liste de clients consentants si elle existe (le signal le plus utile selon Google, VÉRIFIÉ) ; sinon segments personnalisés bâtis sur les mots de l'étude. Un signal guide, il ne restreint pas.
- Thèmes de recherche : les mots hors marque de l'étude (jusqu'à 50 par groupe depuis 2025, ESTIMÉ, presse citant Google).
- Marque exclue de la PMax (liste de marques de la campagne), et Search marque à part. L'exclusion couvre le Réseau de Recherche, Shopping et YouTube ; une case permet de garder les annonces Shopping sur les recherches qui contiennent la marque exclue (VÉRIFIÉ, support.google.com/google-ads/answer/14505308, ouverte le 2026-11-28 ; la page ne décrit pas d'option « annonces texte seules »). Petit compte : case décochée tant que la Search marque tourne à part, pour que le ROAS de la PMax ne vive pas de la marque.
- Mots-clés négatifs au niveau de la campagne (ouverts à la PMax en 2025, ESTIMÉ) et lecture du rapport des termes de recherche chaque semaine.
- Extension d'URL finale : Google conseille de la laisser (VÉRIFIÉ) ; un opérateur prudent exclut les pages qui ne vendent pas (blog, CGV, contact) sur un petit budget (ESTIMÉ, arbitrage).
- Objectif « nouveaux clients » en mode valeur (favoriser sans exclure) ; le mode « nouveaux clients seulement » demande un budget dédié (VÉRIFIÉ, 11546049).

## 5. Lire une PMax sans se mentir
- Une PMax qui vit de la recherche du nom de la boutique affiche un beau ROAS et n'apporte aucun client neuf : regarder la part des conversions sur requêtes de marque avant tout chiffre.
- Juger au MER du mois et au nombre de nouveaux clients (expert-ecom), pas au ROAS de la campagne.
- Comparer à Shopping standard par une expérience Google à budget égal ; Google annonce +25 % de valeur de conversion à ROAS égal pour ceux qui sont passés à la PMax (chiffre de Google : ESTIMÉ sur le fond).
- Aucune décision avant 6 semaines (Google conseille au moins six semaines de diffusion pour une PMax avec flux, VÉRIFIÉ, support.google.com/google-ads/answer/13776350, ouverte le 2026-11-28), sauf dépense sur des requêtes absurdes ou mesure cassée (coupe immédiate).
