Version 0.7.0, 2026-11-29. 12 cartes d'identité FICTIVES, une par famille de niche, pour montrer le GENRE d'une bonne identité (jamais un modèle à copier, anti-copie, règle commune 9). Tous les noms sont inventés pour l'exemple : AUCUN n'a été vérifié (ni INPI, ni EUIPO, ni USPTO, ni domaine) ; ils passent le filtre mécanique `controle_marque.py --nom` (critères 1 à 3 seulement), rien de plus. Les contrastes sont MESURÉS par `controle_marque.py --contraste` le 2026-11-29 (VÉRIFIÉ, calcul). Polices : noms de la bibliothèque Google Fonts, licence et disponibilité à relire sur fonts.google.com avant usage (ESTIMÉ, connaissance d'opérateur). Classes de Nice et pièges : `niches.md` ; ton : `ton-de-marque.md` ; méthode de nom : `nom-pas-a-pas.md`.

## Comment lire une carte (et en fabriquer une)
Une bonne identité de boutique tient en 6 réponses : (1) le NOM, avec son procédé et ce qu'il évite ; (2) le MOT du produit qui reste devant dans la pub ; (3) UNE forme de logo qui tient à 32 px ; (4) DEUX couleurs de marque + UNE couleur d'action, toutes mesurées ; (5) DEUX polices ; (6) UNE phrase témoin de ton. Une carte qui dépasse ça est trop chargée pour un palier 0.

| # | Niche | Nom fictif et procédé | Mot du produit devant | Logo | Texte sur fond (ratio) | Action sur blanc (ratio) | Polices | Phrase témoin |
|---|---|---|---|---|---|---|---|---|
| 1 | Beauté, soin | **Lanuo** : mot inventé, 2 syllabes, aucun mot de santé | « sérum visage » | wordmark minuscules, point de couleur sur le « o » | #2B2A33 sur #F7F1EA (12,64:1) | #8A3B4F (7,45:1) | Cormorant Garamond + Inter | « Une routine de trois gestes, pas de promesse miracle. » |
| 2 | Bien-être | **Sunai** : mot inventé, sonorité douce, sans « cure » ni « soin » | « coussin chauffant » | wordmark + croissant simple | #1E3D36 sur #F3EFE6 (10,3:1) | #A24A2A (5,92:1) | DM Sans + Lora | « Fait pour le canapé, testé par des gens fatigués. » |
| 3 | Mode | **Tavea** : mot inventé, se décline en collections | « legging taille haute » | monogramme T en cercle (fonctionne en favicon) | #14213D sur #FFFFFF (15,97:1) | #0F6B5C (6,41:1) | Manrope + Playfair Display (titres) | « Une coupe, quatre tailles testées, pas de surprise. » |
| 4 | Bijoux | **Oriss** : évocateur (reflet), sans mot de métal précieux | « bague acier » | wordmark majuscules espacées | #3A2E2A sur #FAF5EF (12,08:1) | #7A4B1F (7,36:1) | Cormorant Garamond + Work Sans | « Matière écrite sur la fiche, nickel dit, retours clairs. » |
| 5 | Maison, déco | **Kelma** : mot inventé, survit à d'autres pièces | « lampe de chevet » | symbole : arche, plein, tient en noir et blanc | #1B1B1B sur #F2EDE4 (14,77:1) | #9A6A12 (4,73:1) | Space Grotesk + Libre Baskerville | « Ce qui se pose, se range, se garde. » |
| 6 | Cuisine | **Poivo** : mot inventé voisin du son « poivre », 2 syllabes | « moulin électrique » | wordmark arrondi, un grain comme point | #243B53 sur #F4F7FA (10,7:1) | #1D6FB8 (5,23:1) | Nunito + Merriweather | « Moins de bruit, moins de vaisselle, mêmes repas. » |
| 7 | Animaux | **Mouno** : onomatopée inventée, ne cible aucune race | « gamelle anti-glouton » | wordmark + empreinte stylisée (testée à 32 px) | #2E2A26 sur #FBF6EE (13,23:1) | #B5472B (5,38:1) | Poppins + Lora | « On a regardé manger de vrais chiens avant de vous la vendre. » |
| 8 | Bébé et enfant | **Petio** : mot inventé doux, ne vise pas un enfant de moins de 13 ans | « veilleuse nomade » | forme ronde simple, aucun personnage sous licence | #22313F sur #EEF3F1 (11,86:1) | #2F7D5B (4,99:1) | Nunito + DM Sans | « Âge, matière et normes écrits avant la photo. » |
| 9 | Sport, outdoor | **Rivo** : court, énergique, sans sport précis | « sac étanche » | wordmark gras + une diagonale | #2A2A2A sur #FFFFFF (14,35:1) | #C2410C (5,18:1) | Montserrat + Inter | « Testé sous la pluie, pas dans un studio. » |
| 10 | Tech, gadgets | **Zenko** : mot inventé, évoque la clarté sans décrire | « support de téléphone magnétique » | wordmark + point de couleur | #1F2933 sur #F5F7FA (13,75:1) | #3F5BDB (5,63:1) | Outfit + Inter | « Compatibilité listée modèle par modèle, sans exception cachée. » |
| 11 | Jardin | **Verda** : emprunt de langue voisine, nature sans « bio » | « jardinière autonome » | wordmark + feuille unique, deux courbes | #222B22 sur #F1F4EC (13,15:1) | #3E7C3A (5,06:1) | Lora + Work Sans | « Ce qui pousse sur un balcon, pas sur un catalogue. » |
| 12 | Cadeaux, abonnement | **Offri** : mot inventé, se dit sans effort quand on offre | « coffret découverte » | wordmark + ruban simple | #3B2A3A sur #FBF4F6 (12,27:1) | #B0305A (6,15:1) | Poppins + Playfair Display | « Un cadeau qui arrive à temps, ou un remboursement. » |
Autres niches (bijoux haut de gamme, produit à plus de 100 €, auto-moto, digital) : appliquer la méthode ci-dessous ; premiers repères dans `niches.md` et `types-de-produit.md` §1. Pas de carte tant qu'aucun cas n'a été fait : « niche non couverte » dit en tête (`niches.md`).

## Ce que chaque carte évite (diagnostic d'ancien)
- **Beauté et bien-être** : mot de santé ou de promesse dans le nom (statut de médicament), « anti-âge », « traite ».
- **Mode** : nom qui enferme une pièce ; couleur de marque qui disparaît sur les photos ; tailles sans mesures.
- **Bijoux** : nom d'un métal, « or » ou « 925 » sans preuve ; couleur d'action en or lisible à 3:1 seulement.
- **Maison** : symbole détaillé qui se bouche à 32 px.
- **Cuisine** : « sans BPA » sans essai ; nom descriptif (« Moulin-Express » : non déposable).
- **Animaux** : race dans le nom ; allégation vétérinaire.
- **Bébé et enfant** : personnage sous licence ; « sûr » sans preuve ; couleur flashy qui ressemble à une pub pour enfants (règles sur les données de moins de 13 ans, `marches.md`).
- **Sport** : « homologué » sans norme ; nom d'un sport qui ferme la gamme.
- **Tech** : ressemblance avec un grand nom (consonance en Z, X, K) ; compatibilité floue.
- **Jardin** : « bio » non prouvé ; calendrier de saison oublié.
- **Cadeaux et abonnement** : délai garanti non tenable ; renouvellement masqué.
- **Toutes** : couleur d'action identique aux autres éléments (le bouton se perd), texte sous 4,5:1, deux polices de plus que deux.

## Fabriquer la carte d'une nouvelle niche (6 gestes)
1. Nom : `nom-pas-a-pas.md`, de l'étape 1 à l'étape 9 ; garder 1 + 2 réserves.
2. Mot du produit : le mot du client (ETUDE-CIBLE section 6), pas un mot de la marque.
3. Logo : wordmark d'abord ; le symbole seulement s'il passe `--logo` à 32 px, en noir et blanc.
4. Couleurs : 2 de marque + 1 d'action ; chaque paire texte-fond passe `--contraste` à 4,5:1 ou plus ; le bouton d'achat sur blanc à 3:1 ou plus (`logo-couleurs.md` §5).
5. Polices : une pour les titres, une pour le texte, licence lue.
6. Phrase témoin : une phrase vérifiable (aucune promesse que l'échantillon n'a pas prouvée).
