# Peu de texte : ce qui devient une image, une icône, une ligne, un accordéon ; puces, microcopy, FAQ

Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`). Principe : si la page ne se comprend pas par ses titres et ses images seuls, elle est trop écrite, car le visiteur d'une pub survole (ESTIMÉ, annoncé par un praticien ; un repère de formation n'est jamais une garantie). La page la plus courte de l'échantillon (Doofus, 4 titres de section en tout, VÉRIFIÉ 28/11/2026) vend un produit d'impulsion avec 3 bénéfices d'une ligne. Les règles d'écriture communes au pack (titres, frameworks, preuves, mots) sont dans la base : `expert-ecom/references/copy/` ; ce fichier dit comment elles s'appliquent à la page.

## 1. Test de chaque phrase
Avant de garder une phrase, se demander dans l'ordre :
1. Peut-elle devenir une image ? Alors image.
2. Peut-elle devenir 2 à 4 mots sous une icône ? Alors icône.
3. Répond-elle à une objection ou installe-t-elle une croyance de l'étude ? Non : on la retire.
4. Tient-elle en une ligne de téléphone (35 à 40 caractères, ESTIMÉ) ? Sinon on coupe, ou elle va dans un accordéon.
Contrôle de l'histoire : lire uniquement les intertitres, dans l'ordre ; à eux seuls ils doivent faire la vente (désir, preuve, objection levée, offre). Sinon on refait les titres avant de toucher au texte.

## 2. Ce qui doit être une IMAGE, une ICÔNE, une LIGNE, un ACCORDÉON
- **Image** : la scène du résultat (le moment que l'avatar veut vivre) ; la preuve que ça va (porté, en usage, de près) ; la comparaison avec ce que le client a déjà, côte à côte (Maison Corval montre « 2 fois plus compact » en image, VÉRIFIÉ 28/11/2026) ; le contenu du colis ; les variantes côte à côte. Une image = une idée, au plus 6 mots écrits dessus, lisibles à 390 px.
- **Icône avec 2 à 4 mots** : livraison, retours, paiement sécurisé, garantie, usages (Loop, VÉRIFIÉ 28/11/2026), étapes d'utilisation (Snov, VÉRIFIÉ 28/11/2026), caractéristiques pratiques (lavable, taille en cm). Icônes sobres au trait du thème, jamais d'emoji.
- **Une ligne** : titre (2 lignes au plus), promesse, chaque bénéfice, le prix et le prix unitaire, la garantie, la date de livraison, la première phrase de chaque réponse de FAQ.
- **Accordéon fermé** : matière et entretien, dimensions détaillées, détails de livraison et de retour, FAQ complète. Baymard classe les sections repliées verticalement parmi les mises en page sûres sur mobile pour les fiches riches et déconseille les sous-pages (extraits de recherche, pages non ouvertes en entier : ESTIMÉ).
- **Rien sur la fiche** : histoire de la marque en long (page À propos), texte SEO de 500 mots, message de bienvenue, liste de caractéristiques sans bénéfice, le même argument dans 3 sections.

## 3. Règles chiffrées (ESTIMÉ, mise en situation du 28/11/2026)
- Premier écran : environ 80 mots au plus, hors menu et barre d'annonce. Détail de ce qui compte : `premier-ecran.md`.
- Paragraphes : 2 lignes au plus.
- Bénéfices : 2 ou 3 dans le premier écran (2 tiennent dans 664 px de hauteur visible avec une buybox ordinaire, `premier-ecran.md`), 4 au plus dans la buybox ; un bénéfice n'est jamais un prix ni une caractéristique seule. Au-delà de 3 puces au-dessus du bouton, le bouton sort même de l'écran complet de 844 px sur une buybox ordinaire (calcul de la recherche I du pack sur une maquette de formation, ESTIMÉ).
- Sous environ 50 € : 7 blocs au plus après la buybox (HYPOTHÈSE à tester) ; un bloc sans son image réelle est retiré, pas montré vide.
- Une question, un argument : une seule fois sur la page (la mini FAQ ne se répète pas dans la FAQ). **Carte des infos logistiques** (règle du SKILL.md §2) : délai = barre d'annonce + ligne sous le bouton ; retours = ligne sous le bouton + encadré ; vendeur, expédition, frais à la réception = ligne de confiance + page d'aide. Pas de frise de livraison sur la fiche, bloc final sans date, date limite d'occasion à la place de la date de livraison et non en plus.
- Une ligne dont l'information manque est retirée, comme un bloc : jamais un intitulé suivi d'un vide (« À payer à la livraison : » sans réponse a été lu comme un paiement surprise par la plupart des visiteurs du test de visiteurs simulés, ESTIMÉ).
- Un chiffre vrai à la place d'un adjectif chaque fois que possible (LastObject : un chiffre d'usage concret plutôt qu'un adjectif, VÉRIFIÉ 28/11/2026).
- Les mots du client, jamais traduits ; niveau de lecture d'un enfant de 8 à 10 ans (ESTIMÉ, annoncé par la formation un praticien) : phrase courte, mot courant, une idée par phrase.
- Tutoiement ou vouvoiement : un seul sur toute la page, celui de l'acheteur réel (un cadeau acheté par un parent ou un grand-parent peut demander un ton neutre) ; la section « pour offrir » garde la même personne grammaticale.
- Une seule unité commerciale nommée partout, et un mot distinct pour la variante (« la bouteille », « 8 couleurs »), le même partout ; jamais un mot de variante qui peut se lire comme une quantité d'articles.

## 4. Titre et sous-titre
- **Titre (H1)** = le nom que le client tape + ce qui le distingue, 8 mots au plus (arbitrage commun) ; **sous-titre ou promesse** = le désir n°1 dans les mots du client. Jamais l'inverse : un bénéfice seul sans le nom du produit fait rater la compréhension et la recherche.
- Contrôle du titre avant de le garder : `expert-ecom/references/copy/titres-et-formules.md` (spécificité, mot client, test « et alors ? », test du concurrent, conformité). Trois propositions livrées, le propriétaire tranche.
- Ordre émotionnel puis rationnel : le haut de page continue l'émotion de la pub ; le bas fournit les arguments que l'acheteur se donnera pour se justifier (matière, mesures, garantie). Passer d'une pub qui fait rire à une fiche purement technique coupe l'envie (ESTIMÉ, repère d'une formation).

## 5. Puces qui vendent
- Forme : un **bénéfice ressenti** + le **comment** en 3 à 6 mots ou un chiffre. Exemples (produits fictifs, à écrire seulement si l'échantillon le prouve) : « Froid jusqu'au soir : double paroi inox » ; « Sans odeur de chien : tissu lavable à 40 ° » ; « Charge en 20 min : batterie de 5 000 mAh ».
- Double test : enlever le bénéfice, il doit rester une caractéristique vraie ; enlever la caractéristique, le bénéfice doit rester crédible. Une puce qui échoue à l'un des deux sort.
- Descendre de la caractéristique au bénéfice, puis au bénéfice du bénéfice, puis à l'émotion ; la puce s'arrête au bénéfice ; l'émotion, le lecteur la trouve sans qu'on la nomme (on écrit « on te reconnaît de loin », pas « tu seras fier »).
- Une puce par désir ou objection comptée dans l'étude ; jamais deux puces qui disent la même chose ; jamais un prix dans une puce.

## 6. Fascinations (puces de curiosité) : usage limité
- Une fascination annonce une réponse et la garde pour plus loin. Permise en page dédiée et en e-mail ; **interdite dans la buybox et le premier écran** (le visiteur doit tout comprendre sans cliquer).
- Chaque fascination est tenue plus bas dans la même page ; une curiosité non tenue coûte la confiance. Jamais une fascination qui sous-entend un secret médical, une caractéristique personnelle du lecteur ou un résultat non prouvé.

## 7. Microcopy (les petits textes qui font ou défont la vente)
- **Bouton** : verbe + objet ou prix (« Ajouter au panier · 39,99 € »), jamais « Envoyer » ou « Valider ».
- **Ligne sous le bouton** : les trois peurs d'achat en une ligne (paiement, date, retour avec qui paie), 14 px au moins, aussi lisible que le prix.
- **Étiquette de lot** : qui elle sert (« Idéal à deux »), jamais un superlatif non prouvé (`offres-lots.md` règle 4).
- **Champ et message d'erreur** (adresse, variante non choisie) : dire quoi corriger, poliment (« Choisis une couleur pour la 2e bouteille »).
- **Page de remerciement** : rassurer, dire ce qui se passe ensuite, une seule offre (`structure-boutique.md` §5).
- **Panier vide** : renvoyer vers le produit vedette en une ligne.
- **Rupture d'une variante** : la vignette reste visible, barrée « épuisé », avec la date de retour seulement si elle est connue ; jamais un faux « plus que 2 ».
- Le microcopy suit le registre de la page et le même mot pour l'objet partout.

## 8. FAQ de vente (un entretien de vente écrit)
- **Mini FAQ de la buybox** (3 ou 4) et **FAQ complète** (6 à 8) : les objections MOT POUR MOT de l'étude (verbatims comptés), pas une version propre de marque ; aucune question n'est en double entre les deux.
- **Réponse en trois temps** : un fait (mesure, date, politique écrite), puis la preuve montrable (photo, vidéo, CGV), puis ce que ça change pour lui, en une ligne (`expert-ecom/references/copy/preuves-et-objections.md`).
- **Aucune question logistique** dans la FAQ de vente (livraison, paiement, suivi) : elles vont dans la FAQ de service, en lien (`structure-boutique.md` §4).
- **Test à voix haute** : une liste de questions confortable à lire à voix haute n'a pas trouvé les vraies objections (ESTIMÉ, annoncé par la formation un praticien).
- Nommer la gêne mieux que le client ne le fait donne de l'autorité (une question qui décrit précisément le moment gênant convainc plus qu'une promesse).
- Aucune question qui fait naître un doute absent de l'étude.

## 9. Ton, langue et mots sensibles
- Le ton reprend celui de la pub et de l'avatar : une pub drôle ne mène pas vers une page qui sonne comme un règlement.
- Les limites et mentions légales restent exactes, en tournure d'usage neutre et plus bas dans la page (« pensée pour les pistes et les soirées », pas « la loi l'interdit » ; `legal-fr.md`). Une limite du produit se dit en mode d'emploi (« fine : se porte sous ta couche chaude ») plutôt qu'en aveu isolé.
- Vérifier les mots qui inquiètent l'acheteur réel (un mot banal pour l'avatar peut faire peur à celui qui paie) et les signaler au propriétaire ; ne jamais remplacer le mot que le client tape par un mot que l'étude contredit.
- Mots creux, mots qui sentent l'IA et mots qui exposent juridiquement (« gratuit », « garanti », « n°1 », « fabriqué en France », « éco ») : liste de `expert-ecom/references/copy/mots-fr.md` (ou, selon la langue du marché, `mots-en-us.md`, `mots-en-gb.md`, `mots-autres-langues.md`).
- **Français obligatoire** pour tout texte de vente en France (loi Toubon, `legal-fr.md`) : un slogan ou un nom de variante en anglais a sa traduction française sur la page ; le nom de marque reste libre (HYPOTHÈSE juridique).

## 10. Fiche express (accordéon près du bouton, 5 à 6 lignes)
Matière et composition lues sur l'étiquette · mesures en cm · entretien et lavage · compatibilité avec l'équipement d'usage · lieu d'expédition · fabricant et responsable UE (nom et coordonnées, GPSR, `legal-fr.md`). Rien qui ne soit lu ou mesuré ; la ligne GPSR vide = page NON PUBLIABLE (grille, blocage 6), jamais retirée pour gagner de la place.

## 11. Mécanisme en 3 lignes (patron)
Patron vu sur des pubs images natives (ESTIMÉ comme règle de page) : « pas X, pas Y (ce que tu as déjà essayé) → la vraie raison → la solution ». Sur la page : une image par étape, une ligne sous chaque image, un nom pour le mécanisme. Le « déjà essayé » vient d'une tentative réelle comptée dans l'étude (n/N), sinon le bloc sort ; s'il ne concerne qu'un usage, le titre du bloc le dit. Le mécanisme doit être vrai, prouvé sur l'échantillon, visible en 3 secondes, et propre au produit ; s'il est vrai chez tout le monde, c'est un argument de catégorie. Non prouvé : `arbitrage-et-preparation.md`, section 5.

## 12. Mise en forme des blocs sous la buybox (lue sur une maquette de formation dessinée pour ordinateur, transposée au téléphone : HYPOTHÈSE à mesurer)
- **Un point d'achat à portée après chaque argument** : sur une page longue, le visiteur décide où il veut ; sur téléphone c'est la barre collante (`premier-ecran.md`, ligne 14) ou un bouton sous les blocs bénéfice, preuve et FAQ, qui reprend le lot choisi (`offres-lots.md` §2, règle 13). Jamais deux boutons de poids égal dans le même écran.
- **Bénéfices secondaires** : un bloc = une image + une ligne ; sur ordinateur, image et texte alternent de côté d'un bloc à l'autre ; sur téléphone, image d'abord puis la ligne. Un bloc peut porter la matière, si elle est lue sur l'étiquette.
- **Comparatif lisible avant d'être lu** : la colonne de la marque se distingue par un fond neutre et une coche à chaque ligne prouvée ; jamais dans la couleur d'action, jamais une coche sur un critère non prouvé, jamais un concurrent nommé hors des règles de `pages-dediees.md` §6.
- **Couleurs** : étoiles et pictos de confiance dans une couleur neutre, la couleur d'action reste au seul bouton (`premier-ecran.md`, ligne 11).
- **Animation d'un bénéfice** : une vidéo courte, muette, en boucle, plutôt qu'un GIF lourd (`applis-vitesse.md` §5) ; elle montre le produit réel.
- **Photos de vrais clients** : dès qu'il y en a, avec leur accord, elles vont en image 2 ou 3 de la galerie et dans la preuve 3 ; l'image 1 reste la scène du hook de la pub (SKILL.md §1). Un gabarit de formation les met en tête de galerie (ESTIMÉ) : à trancher par le test A/B de l'image 1, au volume de `diagnostic.md` §5.
- **Produits recommandés en bas de fiche** : seulement dans une boutique de niche (catalogue), après le bloc final ; boutique à produit vedette : aucun, la page ne propose aucune sortie avant le bouton.
- **Bruit du marché saturé** : « garanti », « vu à la télé », « dernière chance », « temps limité », « nouveau et amélioré » font ressembler à toutes les pages et trompent s'ils ne sont pas vrais ; une preuve montrée à l'image les remplace (liste des mots : `expert-ecom/references/copy/mots-fr.md` (ou, selon la langue du marché, `mots-en-us.md`, `mots-en-gb.md`, `mots-autres-langues.md`)).
- **Ordre de retrait** quand plus de 7 blocs sont prouvés (numéros du SKILL.md §2) : garder ceux qui répondent aux objections les plus comptées (n/N de l'étude) ; à égalité, retirer dans l'ordre 9 (comparatif), 7 (bénéfices secondaires), 6 (mode d'emploi), 2 (presse), 4 (problème), 12 (FAQ complète) ; jamais retirés : 10 (« pas pour toi si »), 11 (garantie), 13 (bloc final) (HYPOTHÈSE de méthode).
- **Les images racontent la page sans le texte** : sur les 17 pages à fort trafic lues le 28/11/2026, celles qui se lisent en défilant alternent usage, gros plan, schéma, photo client et comparatif ; deux images de suite du même type = une de trop.
- Les ordres de blocs vus dans deux formations diffèrent après la buybox ; leur tronc commun (buybox complète, preuve juste dessous, bénéfices, objections, FAQ en bas, bouton repris) est déjà celui du SKILL.md §2 : l'ordre final suit l'objection n°1 de l'étude, jamais celui d'une formation.
