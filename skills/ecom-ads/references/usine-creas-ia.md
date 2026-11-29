# Usine à créas avec l'IA : produire vite sans mentir sur le produit (0.16.0, 2026-11-28)

À charger pour « usine à créas IA », « génère-moi 10 statiques », « fais des visuels de pub avec l'IA », « vidéo IA ». Principe d'opérateur : l'IA ne devient bonne qu'avec des références réelles, des règles écrites et des corrections accumulées dans le même dossier de boutique ; le gain vient du journal des corrections, pas d'un prompt. Toute dépense d'outil ou de crédits API = accord du propriétaire pour CET achat (interdit de l'agent). Principes repris d'une formation (voir SOURCES.md), réécrits en règles ; ni sa chaîne d'étapes ni ses gabarits ne sont repris.

## 1. Pourquoi c'est rentable pour un petit compte
Au palier Micro de Motion, le quart des comptes qui produit le plus lance 4,8 créas par semaine contre 2,8 en moyenne (VÉRIFIÉ, Motion Creative Benchmarks 2026, lu le 28/11/2026 ; association, pas une cause prouvée). À budget égal, la différence se fait sur la capacité de production. Les statiques « texte seul » et « produit + texte » sont en tête des types de visuels de la même étude (VÉRIFIÉ, runneth.com, lu le 28/11/2026) : ce sont aussi les plus faciles à produire.

## 2. Règle n°1 : le produit réel d'abord
- Produit en main : photographier le VRAI produit sous tous les angles (porté, matière, paquet, à l'échelle) ; l'IA ne touche que le décor, la lumière et la mise en scène.
- Produit pas encore reçu (mode préparation) : visuels de travail seulement, marqués « visuel de travail, non publiable » dans leur nom de fichier ; aucune pub lancée avec un produit généré (ecom-ads, mode préparation).
- Si l'IA change la forme, la couleur, le motif imprimé, le logo ou les coutures, alors l'image ment sur le produit livré : elle part à la corbeille, jamais en pub.

## 3. Règles de l'usine (un dossier `media/ia/` par boutique)
Pas de recette à suivre pas à pas : des règles « si... alors » qui protègent trois choses, la vérité du produit, la lisibilité du test et la mémoire de l'usine.

**Vérité du produit**
- Si une matière, une technologie, une certification ou une protection n'est pas visible sur le produit réel ni écrite par le fournisseur, alors elle n'entre ni dans une image ni dans un texte. On l'écrit une fois dans une page « ce qui est vrai / ce qui est inconnu / ce que l'IA ne touche jamais » rangée dans le dossier, et chaque génération la relit.
- Si aucune image nette du produit réel détouré n'a été validée par le propriétaire, alors rien n'est généré pour la pub : toutes les images repartent de cette image de référence, jamais d'une génération précédente (la dérive s'accumule).
- Si MARQUE.md manque, alors on le dit (ecom-marque le produit) et on n'invente pas de charte. Sinon, la charte de la boutique porte aussi sa liste de ce qu'on refuse de voir (exemple fictif Lisière : chambre de catalogue trop parfaite, mains déformées, livres de marques réelles, faux luxe).

**Lisibilité du test**
- Si deux créas du lot ne diffèrent que par le décor ou le titre, alors Meta les traite presque comme une seule (ESTIMÉ, consensus d'agences sur Andromeda) : avant de générer, chaque créa du lot s'écrit en une ligne (rôle TOFU, MOFU ou BOFU, angle de l'étude, ouverture, preuve, offre d'OFFRE.md) et deux lignes diffèrent sur au moins 4 des 6 axes (angle, ouverture, personne, décor, format, preuve).
- Si un champ de la demande de génération est vide (rôle, angle, texte de 8 mots au plus, place du produit, preuve, ratio, interdits), alors on ne génère pas : un champ vide laisse l'outil inventer.
- Si un format manque (1:1, 4:5, 9:16), alors on recompose l'image pour ce format, on ne la recadre pas ; le texte reste dans la zone sûre (`execution-video.md` §2).
- Si un lot suivant part des résultats, alors chaque nouvelle créa nomme sa créa source, ce qui est gardé, la seule variable changée et l'hypothèse qui peut perdre.

**Mémoire de l'usine**
- Si une image est ratée, alors on écrit pourquoi avant de relancer, on dit ce qui est validé et on ne change qu'une chose.
- Chaque correction qui a marché devient une règle numérotée de la charte, avec sa date : c'est l'actif réutilisable, même en changeant d'outil. Le nom de fichier porte la version de la charte (`AAAAMMJJ_produit_angle_hookNN_format_vN_charte-vK`).
- Si la créa passe le contrôle du §5, alors seulement elle sort du dossier de travail.

## 4. Vidéo IA
- L'IA vidéo sert aux petites retouches, aux plans d'illustration animés (mécanisme, dessin animé) et aux assemblages ; elle ne remplace pas une scène de vie avec le produit livré.
- Des références (images, vidéos) donnent plus de réalisme qu'un prompt seul. ESTIMÉ (annoncé par un praticien, live du 02/10/2026).
- Les noms d'outils cités par les formations sont des rôles, pas des recommandations d'achat ; prix INCONNU ; tout abonnement ou crédit = accord du propriétaire. Préférer le paiement à l'usage tant qu'on ne sait pas combien on génère.
- Voix : jamais cloner la voix d'une personne réelle sans accord écrit. Musique générée : vérifier que l'offre de l'outil permet l'usage commercial ; jamais imiter un artiste réel.
- Refusé : récupérer des plans sur les réseaux pour les « remixer ». À la place : plans tournés avec le produit, banques sous licence notée, animation générée et étiquetée, UGC sous contrat.

## 5. Contrôle d'une créa générée (un « non » = on refait)
1. Produit identique au réel (forme, couleurs, motif, proportions), comparé à l'image maîtresse.
2. Chaque lettre relue : l'IA déforme encore les mots, les logos et les mains (HYPOTHÈSE de prudence).
3. Texte lisible sur téléphone, 8 mots au plus.
4. Prix et offre identiques à OFFRE.md (section citée, date).
5. Aucune preuve qu'on n'a pas (avis, chiffre, presse, client).
6. Personne ou scène réaliste générée : étiquette IA (`conformite-pub.md`), jamais présentée comme un client ou une photo de client.
7. Charte et liste noire respectées ; planche d'aperçu jamais publiée (10 fichiers séparés).

## 6. Scripts en série avec l'IA
- L'IA écrit à partir de l'étude (verbatims, coupable, mécanisme, objections), de la charte, de la page de vérité et de la conformité ; protocole d'écriture : `expert-ecom/references/copy/protocole-ia.md`.
- Si on demande du texte final d'emblée, alors on obtient 10 variantes du même script : on demande d'abord une grille de concepts (rôle, angle, ouverture déclinée en tonalité directe, curieuse, contre-intuitive ou identitaire, preuve à l'image), relue par un autre agent (doublons de fond, promesses interdites, preuves inexistantes), puis un script par concept retenu au format du SKILL §7.
- Si toutes les structures viennent d'un seul annonceur, alors on le calque : croiser au moins 3 sources (même problème, même niche, autre niche).
- L'IA ne prédit pas la gagnante : le pré-test des 15 spectateurs simulés juge la clarté et la conformité (lisible sans le son, objet visible avant 3 s), le marché juge la performance.
