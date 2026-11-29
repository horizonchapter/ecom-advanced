# Photos et vidéos de la boutique : règles, spécifications, shot list

À charger pour « quelles photos faire », « shot list », « brief de tournage », avant toute galerie, et dès que l'échantillon arrive. Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`). Règle mère (arbitrage commun 12) : vraies photos d'abord. La shot list REMPLIE d'une boutique s'écrit dans son dossier `strategie/` (ex. `strategie/SHOT-LIST-AAAA-MM-JJ.md`), jamais dans ce skill ; un contre-exemple joué : un cas réel non publié ici.

## 1. Règles de décision (avant de tourner)
1. **L'image 1 résout le problème principal du visiteur** : le produit seul s'il sait déjà ce que c'est ; la scène, le mécanisme ou la démonstration s'il doit comprendre ; pour un produit à effet visuel ou dont on achète la réaction des autres (drôle, déguisement, cadeau à effet), la photo ou la vidéo RÉELLE du produit porté, condition de publication (grille, blocage 13). Type par type : `types-produits.md`.
2. **Une image à l'échelle et une image portée ou en usage sur toute fiche** (repères Baymard : `types-produits.md` §1).
3. **Une image = une idée**, au plus 6 mots écrits dessus, lisibles à 390 px.
4. **Même fond, même lumière** sur toute la galerie ; une image d'un autre style se refait, elle ne se « rattrape » pas au filtre.
5. **Toute image du produit est comparée à l'échantillon** avant publication ; sans échantillon, elle reste en brouillon. Une image plus belle que le produit livré fabrique des retours.
6. **Ce qui n'est pas filmé n'est pas promis** : chaleur, anti-buée, tenue, temps d'utilisation ne s'écrivent que mesurés sur l'échantillon.

## 2. Droits, visages, IA (bloquant)
- Visuels tournés par nous, ou du fournisseur avec son autorisation écrite d'usage commercial (vignettes de variantes comprises). Sans autorisation : `[VISUEL À PRODUIRE]` dans le rendu, jamais l'image. Aucune photo ni vidéo d'une autre boutique, d'un concurrent, de TikTok ou d'une base d'espionnage (contrefaçon et droit à l'image ; `expert-ecom/references/pratiques-refusees.md`).
- Tout visage identifiable = accord écrit gardé dans le dossier de la boutique, pour la boutique ET pour la pub payante si elle le reprend. Enfant : accord écrit des deux parents si possible, d'au moins un sinon (HYPOTHÈSE juridique prudente, à faire valider).
- Créateur payé : droits d'usage négociés et écrits (supports, durée, territoire, pub payante oui ou non) ; « usage illimité » sans durée = à faire valider (HYPOTHÈSE juridique). Brief et prix des créateurs : ecom-ads.
- Brouillon, maquette, mise en situation : utiliser les vraies photos et visuels du produit qui existent déjà dans le dossier media de la boutique ; un bloc gris seulement si aucune image n'existe ; un test de visiteurs sur une page sans photo ne mesure pas la page.
- **Images générées par IA** : le propriétaire les fait ou les commande (DECISIONS.md) ; le skill ne lance aucun générateur. Permises pour le décor, l'ambiance et le schéma du mécanisme. Jamais à la place de la démonstration, de la mesure, d'une variante à choisir, ni d'une personne présentée comme cliente. Une scène de personnes qui portent le produit est une démonstration : générée, elle ne va jamais en image 1 ni dans la buybox, même en brouillon montré à des visiteurs ; plus bas, étiquette « Illustration » discrète dans un coin. Sans photo réelle portée, image 1 = la meilleure photo réelle ou autorisée du produit lui-même. Transparence sur les contenus générés : obligations de l'article 50 du règlement européen sur l'IA, en vigueur depuis le 02/08/2026 (ESTIMÉ, `legal-fr.md`).
- **Des visuels et des textes à nous servent aussi de défense** : contre une boutique copie de la nôtre, la demande de retrait (formulaire DMCA de Shopify, hébergeur, registraire) décrit point par point ce qui est copié ; elle n'a de force que si nos photos et nos textes sont originaux, sinon elle se retourne (ESTIMÉ, procédé annoncé par une formation). Veille et dossier de signalement : ecom-marque ; envoi = le propriétaire. Télécharger les images d'un concurrent en levant leur protection : refusé (analyser, oui ; réutiliser, non).
- Droits du produit lui-même (motif, visage imprimé, marque d'un tiers) : `legal-fr.md`, ligne « Droits du produit vendu » ; doute = NON PUBLIABLE.

## 3. Spécifications techniques
- **Fichier envoyé à Shopify** : carré 2048 x 2048 px recommandé, 5000 x 5000 px (25 mégapixels) au plus, moins de 20 Mo (VÉRIFIÉ, help.shopify.com « Product media types », lu le 28/11/2026 ; revérifier le 2027-05-28). La version SERVIE au mobile se mesure sous 200 Ko (HYPOTHÈSE de méthode : repère de poids pour l'image 1, à confirmer par le LCP mesuré) (outils du navigateur, onglet réseau, sur l'aperçu) ; Shopify sert un format compressé lui-même, on n'envoie pas un fichier déjà dégradé.
- Galerie : 6 à 8 images carrées (SKILL.md §3) ; ratio des médias forcé en carré dans le thème (`mise-en-oeuvre-shopify.md` §5). Un gabarit de formation donne 800 x 800 px (ESTIMÉ) : trop petit pour le zoom, on garde les 2048 x 2048 recommandés par Shopify (VÉRIFIÉ ci-dessus), le poids servi se règle par la mesure, pas par la taille envoyée.
- Pubs et réseaux : vertical plein écran et format du fil, tailles exactes et zones masquées dans ecom-ads (`references/plateformes.md`). On tourne en vertical ET on garde une marge pour recadrer en carré.
- Texte alternatif d'environ 125 caractères (ESTIMÉ, repère courant des guides d'accessibilité, aucune limite connue chez Shopify), avec le mot que le client tape, qui décrit ce qu'on voit (pas une liste de mots-clés).
- Téléphone : mode photo standard, aucun filtre « beauté », objectif principal (l'ultra grand-angle déforme les visages), mise au point et exposition verrouillées.
- Lumière : une fenêtre de jour à côté (jamais le soleil en direct sur l'objet) ou deux lampes diffuses ; une feuille de carton blanc en face renvoie la lumière (HYPOTHÈSE de matériel à 0 €).
- Vidéo : 1080p ou 4K, 30 images/s, stabilisée, son d'ambiance enregistré ; sous-titres incrustés si quelqu'un parle ; vidéo de galerie compréhensible sans le son.

## 4. Shot list générique (à adapter avec `types-produits.md`, dans l'ordre de prise)
Regroupée par poste de prise, pour tourner chaque poste d'une traite.
- **Poste table (fond uni, même lumière)** : l'objet net de face, puis tourné d'un quart ; la matière en très gros plan ; le détail qui le distingue (impression, mécanisme) ; l'objet à côté d'un mètre ou d'un objet que tout le monde connaît ; chaque variante alignée sur le même fond ; chaque lot d'OFFRE.md posé ensemble ; le colis réel ouvert tel qu'il arrive (pas un montage) ; l'emballage cadeau si l'angle existe.
- **Poste main et corps (accords écrits)** : l'objet tenu ; l'objet porté ou utilisé plein cadre ; deux gabarits différents si la taille compte ; l'avant/après vrai, même angle et même lumière, seulement si le produit transforme quelque chose.
- **Poste terrain** : l'objet sur son lieu d'usage réel ; le groupe si l'angle est collectif ; le fondateur si le propriétaire l'accepte (page À propos).
- **Vidéos** : une démonstration de 10 à 20 s qui se comprend son coupé (image 2 de la galerie) ; le geste filmé d'un seul plan, sans montage (c'est la preuve) ; un tour de l'objet de 5 s ; l'ouverture du colis réel ; la mesure au mètre en direct ; l'ancienne solution et la nôtre filmées avec le même cadre ; les réactions de vraies personnes pour un produit à effet ; trois débuts différents de 3 s pour tester les pubs (ecom-ads).

## 5. Écrire la shot list d'une boutique (livrable dans `strategie/`)
Une ligne par plan : `n° | plan (qui, où, geste) | usage (image n de la galerie, accueil, pub, bloc) | condition (échantillon, accord écrit, mesure, après test) | fait ou non`. On numérote dans l'ordre de PRISE (tout ce qui se fait au même endroit ensemble), pas dans l'ordre de la page. Chaque plan est relié au bloc de la page qu'il débloque ; un bloc sans son plan fait reste absent de la page (SKILL.md §2).

## 6. Erreurs de débutant
1. Photos du fournisseur sans autorisation écrite, ou retouchées au point de ne plus ressembler au produit.
2. Pas d'image à l'échelle, pas d'image portée.
3. Galerie aux fonds et lumières différents.
4. Image IA de personnes en image 1.
5. Vidéo qui ne se comprend qu'avec le son.
6. Shot list écrite dans l'ordre de la page : le tournage prend deux fois plus de temps.
