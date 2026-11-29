# Mesurer le niveau de conscience et le stade de sophistication

Version : 0.17.0 (historique : CHANGELOG.md). Charger pour la section 7 de l'étude (toujours). Les deux échelles viennent de Schwartz (*Breakthrough Advertising*, 1966 ; livre non ouvert, résumés lus le 28/11/2026 : ESTIMÉ) ; leur croisement appliqué à l'e-commerce est repris d'une formation. Règle : on MESURE sur les données, on ne devine pas, et on date le résultat.
En bref :
1. Deux mesures de conscience, jamais une : pub froide (commentaires C, forums) et arrivée sur la page (§ 1).
2. Sources d'avant l'achat seulement ; pays et langue visés seulement.
3. Stade du marché sur 20 pubs et 10 boutiques, contrôlé par un second agent, daté (§ 2).
4. Le croisement conscience x stade donne le format de pub, la longueur et le type de page proposé (§ 3).
5. Rendu de la section 7 : dernière ligne du fichier.

## 1. Niveau de conscience du client (colonne « conscience » du codage)
| Niveau | Signes dans les données | Ce que la pub et la page font d'abord |
|---|---|---|
| N1 Unaware | Aucun manque dit avant l'achat ; achat pour une occasion prévue ; commentaire qui raconte une envie sans nommer de manque (« il me faut ça pour le séjour ») | Raconter une scène de vie, pas le produit |
| N2 Problem aware | Il nomme le problème ; fils de forum qui se plaignent | Nommer la cause, désigner le coupable |
| N3 Solution aware | Il compare des familles de solutions ; recherches « idée + occasion » | Comparatif contre ses tentatives, et la raison de leur échec |
| N4 Product aware | Il hésite entre marques ; « c'est quoi la différence avec... » ; « vu sur les réseaux » | Preuve, mécanisme, garantie, offre |
| N5 Most aware | Il connaît la marque, demande un code | L'offre en direct, la date de livraison |
Règle de source : la conscience se mesure sur des sources d'AVANT l'achat (commentaires sous les pubs et vidéos, suggestions de recherche, fils de forum où l'on cherche une solution). Un avis écrit après l'achat se code N/A, sauf s'il raconte l'avant (« vue plusieurs fois sur les réseaux » = N4 à l'arrivée).
Source d'avant l'achat qui ne parle ni du produit ni de sa catégorie (fil sur les déguisements en général, sur la buée) : elle se code, compte pour la pub froide seulement si elle parle du même travail (même occasion, même problème), écrite à part (« autre sujet ») ; jamais pour l'arrivée sur la page.
Deux mesures, jamais une seule (le visiteur de la page n'a pas le niveau du public froid) :
- **Pub froide** : le public qui voit la pub sans l'avoir cherchée. Sources : commentaires classe C sous les pubs concurrentes, fils de forum. Sans aucun commentaire : INCONNU ; une inférence s'écrit à part, en HYPOTHÈSE, jamais à la place de la mesure.
- **Arrivée sur la page** : d'où vient le visiteur (vidéo, recherche produit, reciblage). Sources : verbatims qui racontent la découverte, requêtes produit dans les suggestions de recherche.
Méthode :
1. Coder chaque verbatim d'avant l'achat avec un niveau. Le niveau dominant = le plus fréquent sur les fiables, écrit en n/N, pour chacune des deux mesures.
2. Lire 30 commentaires sous les 3 pubs concurrentes les plus anciennes encore actives (une pub qui tourne longtemps est probablement rentable : ESTIMÉ (annoncé comme pratique courante, sans mesure)).
   - Coder seulement les commentaires qui disent un manque, une comparaison ou une question : question sur le problème (N2), comparaison (N3), question sur marque, taille, délai, entretien du produit (N4), demande de code (N5).
   - Un rire seul, un emoji ou un « trop drôle » est une réaction, pas une conscience : N/A, compté à part comme signe d'arrêt du pouce.
   - Un commentaire qui hésite entre deux niveaux s'écrit avec les deux (« N2 ou N4 ») et ne compte pour aucun tant que la base est sous 10.
   - Si les outils gratuits rendent 0 commentaire : `collecte.md` § 6 (le propriétaire colle les commentaires).
3. Regarder ce que les gens tapent (suggestions de recherche Google et TikTok, gratuites) : requête produit = N4 ; requête occasion = N3 pour le travail « cadeau ».
4. Écrire les deux résultats en n/N avec l'étiquette, la date et ce que chacun change (froid : registre de la pub ; arrivée : ordre et longueur de la page).
Règle dure : un hook qui nomme le problème n'est jamais N1 ; montrer le produit en action avant 3 s reste permis en N1.
**Pays visé seulement.** Un produit qui se vend fort aux États-Unis peut arriver trop tôt en Europe : le public n'a pas encore appris à quoi il sert (ESTIMÉ, constat d'un praticien). Le niveau se mesure donc sur les sources du pays et de la langue visés ; des commentaires américains disent seulement ce que le marché pourrait devenir (HYPOTHÈSE, écrite à part). Un N1 dominant dans le pays visé = pubs qui éduquent, plus chères à convertir : le signaler aussi à ecom-recherche-produit (porte « demande »).
**Mesurer oui, répartir non (arbitrage de deux repères de formation, 28/11/2026).** Un repère conseille, au passage à l'échelle, de viser tous les niveaux, sinon on épuise le public déjà conscient à coups de remises ; un autre repère du même auteur dit de ne pas travailler la répartition par niveau avant un très gros volume, l'algorithme distribuant lui-même des créas variées (ESTIMÉ, annoncés par une formation). Décision du skill : le niveau mesuré pilote toujours le type de hook et la longueur de la page ; aucun quota de créas par niveau n'est fixé avant un angle GAGNANT ; en mode COMPLET avant le passage à l'échelle, la section 12 propose au moins un angle par niveau atteignable dans le pays (N1 à N5, chacun avec sa scène comptée ou À TESTER), pour élargir le public au lieu de remiser.
Conséquence pour lire le marché : une pub statique avec un code de remise qui marche chez un concurrent touche un public N5 que d'autres (souvent de grandes marques) ont déjà éduqué ; elle ne prouve pas que le marché froid est N5.

## 2. Stade de sophistication du marché
| Stade | Ce qu'on voit | Ce qu'il faut |
|---|---|---|
| 1 Marché vierge | Peu de concurrents, promesses simples | Une promesse simple, directe |
| 2 Course aux promesses | Surenchère (« le plus », « garanti ») | Agrandir, chiffrer, dramatiser la promesse |
| 3 Promesses saturées | Tout le monde promet pareil, on n'y croit plus | Un mécanisme nouveau, nommé |
| 4 Mécanismes saturés | Chacun a son « secret » | Un mécanisme amplifié, plus précis |
| 5 Méfiance générale | Prix cassés, « arnaque » en commentaire, copies | Identité et appartenance : le client achète qui il est |
Méthode de mesure (environ une heure, outils gratuits) :
1. Bibliothèque publicitaire Meta à la main (et TikTok Commercial Content Library quand la niche se joue sur TikTok, `analyse-concurrents.md` § 1), 20 à 30 minutes, pays du marché, le plus de mots-clés possible (nom de catégorie, synonymes, occasions). Les outils payants ratent au moins 30 % des annonceurs : ESTIMÉ (annoncé par une formation).
2. Relever 20 pubs actives et 10 boutiques : promesse principale (titre, 1re phrase, texte sur l'image), prix, offre.
3. Classer chaque promesse de 1 à 5. Contrôle : un second agent classe 5 promesses tirées au hasard sans voir le premier classement ; l'écart s'écrit (« 4 sur 5 identiques »). Plus d'un écart sur 5, ou pas de second agent : le stade sort en ESTIMÉ, jamais en mesuré.
4. Stade du marché = le plus fréquent ; noter aussi le plus haut atteint par le leader.
5. Signes qui font monter d'un stade : promesses identiques ; guerre de lots ; commentaires « même chose sur AliExpress », « arnaque » ; vocabulaire « nouveau », « V2 », « original » ; formules de surenchère partout sur les pubs et les pages (garanti, vu à la télé, temps limité, dernière chance, nouveau et amélioré) : c'est le bruit d'un marché au moins au stade 2, et dès que tout le monde les pose, au stade 3. Ces formules se comptent dans le relevé ; elles n'entrent jamais dans nos hooks (§ 4 du SKILL.md). Décision : écrire les deux (« 2 mesuré, 3 avec les signes ») ; le stade le plus haut pilote le registre des pubs et de la page, car une promesse trop simple pour le marché brûle l'argent (règle 3 du SKILL.md).
6. Dater : un stade n'est vrai qu'à une date.
7. Relevé d'un autre agent : réutilisable s'il a moins de 14 jours et liste ses pubs et boutiques (annonceur, date, promesse) ; sinon le refaire. Écrire son âge et son auteur. Les 14 jours sont un *seuil du skill, non validé sur ventes*, choisi parce que les créas déclinent en 2 à 3 semaines (ESTIMÉ, `ecom-ads/references/usure-innovation.md`). Relevé récent mais incomplet (annonceurs et dates sans la promesse de chaque pub) : le stade sort en ESTIMÉ, écrit « promesses non classées pub par pub », et le relevé à refaire va dans les 3 choses qui manquent.
8. Sans accès à la bibliothèque Meta (pas de navigateur) : stade = celui des boutiques seules, écrit « pubs non relevées », et le filtre 6 des angles passe en « non vérifié ».
Erreur la plus fréquente : une promesse de stade 1 sur un marché de stade 3 ou 4. Un marché saturé n'est pas mauvais : la saturation prouve qu'il y a de l'argent, elle impose un registre plus haut. Type de titre par niveau et registre par stade : `expert-ecom/references/copy/titres-et-formules.md` § 2 et § 3.

## 3. Le croisement donne le format et la longueur
| | Marché jeune (1-2) | Marché saturé (3-5) |
|---|---|---|
| Client peu conscient (N1-N2) | Scène de vie + promesse simple | Contenu qui raconte et explique (style article ou « explicatif ») + mécanisme nommé |
| Client très conscient (N4-N5) | Page produit + offre forte | Preuve, mécanisme amplifié, garantie, identité ; offre en appoint |
Repère pratique (ESTIMÉ, règle d'expert de la recherche interne du 28/11/2026, non mesurée) : un produit d'impulsion drôle et peu cher se vend surtout en N1 à N3 ; l'offre (N5) sert au reciblage et aux fêtes.
**Type de page proposé** (l'étude propose, ecom-page-produit décide) :
- produit visuel, compris en 2 s, client N4-N5 : fiche produit ;
- beaucoup de variantes (goûts, coloris, modèles) : page de collection ;
- catégorie inconnue du client (N1 dominant sur la catégorie) ou santé et bien-être : page éducative. Produit qui crée sa catégorie : elle définit le produit avant d'en vanter le bénéfice (définition, mécanisme, mode d'emploi en 3 étapes, usages par situation), prix au moment de l'offre ;
- marché qui compare (N3, stade 3 et plus) : page en liste de raisons ;
- marque monoproduit déjà installée : page d'accueil. Jamais pour une boutique qui lance un seul angle.
Repère tiré de 17 pages d'exemple d'une formation, captures 2024-2025 (ESTIMÉ : structures observées, aucun chiffre de conversion).
- **Une page par avatar** : dès que 2 avatars ont chacun une scène FONDÉE et des niveaux de conscience différents, proposer une page par avatar (même produit, angle et ordre différents). Un concurrent qui scale envoie ses pubs vers des pages distinctes selon le profil visé (vu dans une démonstration de veille, ESTIMÉ, un cas).
Exemple fictif (pour la forme, jamais une réponse à reprendre) : gourde isotherme, froid N3 sur 18/40 commentaires fiables (« laquelle tient vraiment 24 h ? »), arrivée N4 sur 6/40 ; stade 3 mesuré sur 20 pubs. Conséquence : pub froide = comparatif contre ce qu'il a déjà essayé, puis mécanisme nommé ; page = preuve du mécanisme, garantie, courte.

## Ce que l'étude rend (section 7)
`conscience pub froide (n/N, dont fiables, ou INCONNU) + preuve [id] · conscience à l'arrivée sur la page (n/N) + preuve · stade du marché + date + nombre de pubs et boutiques relevées + âge du relevé · stade du leader · format de la pub, longueur et type de page proposés qui en découlent (un par avatar si deux avatars FONDÉS)`
