# Veille gratuite pas à pas, marché par marché

Version 0.6.0, rédigé le 2026-11-29. À charger pour la porte 1 dès qu'un pays est visé et qu'aucun outil payant n'est autorisé. Complète `veille-produit.md` (lecture d'une annonce, d'une boutique, tableur) : ici, l'ORDRE des gestes, ce que chaque pays rend visible, et la preuve minimale par pays. Marché lu dans les fichiers de LA boutique, jamais supposé. Ce qui est dit des pays est ESTIMÉ (guides tiers et savoir d'opérateur, 2026-11-29, pages officielles non rouvertes) sauf mention VÉRIFIÉ : se rouvrir avant une décision, revérifier le 2027-05-29.

## 1. Les 8 gestes (90 minutes par candidat, dans cet ordre, chaque geste peut arrêter les suivants)
1. **Mots du client (10 min)** : 3 façons de nommer le produit dans la langue du pays (pas la traduction du nom d'usine), tirées des titres de la place de marché locale et des avis. Écrire les 3 mots ; toute la suite s'en sert.
2. **Place de marché du pays (15 min)** : classement des meilleures ventes de la catégorie, nombre d'avis, prix à payer, 5 avis de 2 et 3 étoiles lus (défauts qui reviennent). Prix pas dans la fourchette du prix visé ou produit absent du classement : noter, continuer. Produit présent dans 10 annonces qui répètent la même promesse : saturation.
3. **Courbe de recherche (10 min)** : Google Trends réglé sur le pays et la langue, 5 ans, les 3 mots du geste 1 comparés entre eux. Pic de décembre chaque année : produit saisonnier, passer par `saisonnalite.md` avant tout.
4. **Bibliothèque Meta (20 min)** : `veille-produit.md` §2 ; filtrer par pays visé ; chercher par domaine ; compter les annonceurs distincts.
5. **Bibliothèque Google (10 min)** : Ads Transparency Center, domaine de chaque annonceur du geste 4, région du pays (`veille-produit.md` §4). Un annonceur absent de Google n'est pas un mauvais signe : il vend peut-être uniquement par la vidéo.
6. **TikTok (15 min)** : Commercial Content Library si le pays est dans l'Espace économique européen, en Suisse ou au Royaume-Uni (VÉRIFIÉ ailleurs dans ce skill, `veille-produit.md` §4) ; ailleurs, Creative Center et boutiques TikTok Shop du pays si elles existent. Rien de lisible : écrire « TikTok non lu, pays hors bibliothèque ».
7. **Deux captures espacées (5 min le jour 0, 5 min le jour 14)** : voir §3, obligatoire hors UE et Royaume-Uni.
8. **Une ligne de tableur par candidat** : `exemples/veille-produit-modele.csv`, avec pays, date, nombre d'annonceurs, date de la plus ancienne pub active, prix du marché, état de la porte 1.
Arrêt anticipé : après le geste 2, aucun produit comparable en vente dans le pays ET aucune recherche au geste 3 = « marché vide » ou « pas de désir » ; on ne conclut pas encore (`niches-pieges.md` §2, piège 2) : on cherche un signe de désir ailleurs (même produit dans un pays voisin de même langue) avant d'écrire REFUSÉ.

## 2. Ce que chaque marché rend visible, et la preuve minimale de la porte 1
| Marché | Pubs Meta lisibles | Autres bibliothèques | Places de marché à lire (savoir d'opérateur) | Preuve minimale (HYPOTHÈSE d'opérateur) |
|---|---|---|---|---|
| Union européenne | actives ET terminées, un an après la dernière diffusion, avec portée, âge, sexe, lieu et payeur (ESTIMÉ) | TikTok Commercial Content Library, Google Ads Transparency | Amazon du pays, Cdiscount (France), Otto et Zalando (Allemagne), bol (Pays-Bas, Belgique), Allegro (Pologne), Etsy pour le personnalisé | porte 1 de `validation-5-portes.md` §1 telle quelle |
| Royaume-Uni | idem UE (ESTIMÉ : guides tiers) | TikTok Commercial Content Library, Google | Amazon UK, eBay, Etsy, OnBuy, Argos pour les prix | idem UE |
| États-Unis | seulement les pubs ACTIVES ; aucune pub terminée, aucun payeur (ESTIMÉ) | Google Ads Transparency ; TikTok Creative Center et TikTok Shop US | Amazon US (Best Sellers, Movers & Shakers), Walmart, Target, Etsy, eBay | 3 annonceurs actifs avec deux captures (§3) ET une courbe stable ou montante ET le produit dans une place de marché avec plus de 100 avis |
| Canada | pubs actives seulement (ESTIMÉ) | Google Ads Transparency | Amazon.ca, Walmart.ca, Canadian Tire, Etsy ; deux langues : relire en français pour le Québec | idem États-Unis, dans la langue de la page visée |
| Australie, Nouvelle-Zélande | pubs actives seulement (ESTIMÉ) | Google Ads Transparency | Amazon AU, Kogan, eBay AU, The Iconic (mode), Trade Me (Nouvelle-Zélande) | idem États-Unis, saison inversée (`saisonnalite.md` §4) |
| Golfe (Émirats, Arabie saoudite) | pubs actives seulement, souvent en arabe ET en anglais | Google Ads Transparency ; TikTok selon le pays | Noon, Amazon (AE, SA), Namshi (mode), Carrefour en ligne | idem États-Unis, plus : paiement à la livraison possible chez les annonceurs (taux de refus à la marge) |
| Amérique latine (Brésil, Mexique, Chili, Colombie) | pubs actives seulement | Google Ads Transparency ; TikTok Shop selon le pays | Mercado Libre (premier indicateur), Amazon BR et MX, Shopee selon le pays, Americanas | idem États-Unis, plus : délai et douane du pays (`recherche-par-marche.md` §4) |
Deux colonnes de plus se lisent dans l'aide de chaque outil avant usage : la liste des pays couverts change sans préavis. Une case « ESTIMÉ » devient VÉRIFIÉ seulement quand la page d'aide de l'outil a été ouverte et que le fait y est ; un guide d'agence ne suffit pas pour une décision d'argent.

## 3. Hors UE et Royaume-Uni : remplacer l'historique manquant
Une pub terminée n'est pas visible : on ne sait ni combien l'annonceur en coupe, ni ce qui a vécu 3 semaines. On construit l'historique soi-même :
1. Jour 0 : pour chaque annonceur retenu, capture de la liste de ses pubs actives avec la date « active depuis » de chacune et le nombre de variantes ; noter le jour et l'heure.
2. Jour 14 (au moins) : même capture. Une pub encore là et déjà vue au jour 0 a vécu au moins 14 jours ; une pub disparue a été coupée ; une pub nouvelle est une créa relancée.
3. Lecture : au moins 2 annonceurs avec une pub vivante au jour 14 ET au moins une créa nouvelle chez l'un d'eux = les deux fenêtres de `veille-produit.md` §2 bis sont remplies sans outil payant. Aucune pub vivante : la porte 1 reste ORANGE, jamais VERTE, tant que le jour 14 n'est pas passé.
4. Le jour 14 se planifie en tête de fiche (« reprise de la veille le <date> ») ; l'agent ne lance pas de tâche planifiée lui-même.
Cas pressé (saison courte) : un seul passage + 2 annonceurs avec « active depuis » de plus de 30 jours (date lue sur la pub) donne ORANGE, pas VERTE, et la fiche écrit le coût d'attendre (jour 14) en jours de saison perdus.

## 4. Pièges de lecture propres au pays
- Un produit à succès aux États-Unis dont aucun annonceur n'existe encore au Royaume-Uni ou en Allemagne n'est pas « libre » : cherche la raison (règle de produit, taxe, prise électrique, langue) avant de crier à l'opportunité. Raison trouvée en 10 minutes dans `recherche-par-marche.md` §3 : porte légale ROUGE ; sinon ORANGE « fenêtre ouverte, raison inconnue ».
- Pays avec deux langues (Canada, Belgique, Suisse) : un annonceur local peut passer par une page par langue ; compter UN annonceur, deux pages.
- Annonceur qui cible plusieurs pays avec une seule pub : sa pub compte pour le pays visé seulement si le pays figure dans sa portée lisible (UE, Royaume-Uni) ou si le prix et la devise de sa page sont ceux du pays (hors UE).
- Prix lu en devise du pays, taxe comprise ou non selon le pays (États-Unis, Canada : hors taxe de vente ; UE, Royaume-Uni, Australie : taxe comprise) : on ramène tous les prix du tableau à la même base avant de comparer.
- Fêtes locales : un pic de recherche peut être une fête du pays (Thanksgiving, Singles Day, Ramadan, rentrée) ; le même produit vendu hors de la fête n'a pas cette courbe.

## 5. Quand s'arrêter
Après 90 minutes sans 3 annonceurs, sans prix du marché et sans courbe, la fiche écrit « porte 1 non mesurée : <ce qui manque> » et passe à un autre candidat (mode a) ; elle ne prolonge pas la veille. Ce qui a été lu va dans le tableur avec sa date : la veille de la semaine suivante repart d'une ligne, pas de zéro.
