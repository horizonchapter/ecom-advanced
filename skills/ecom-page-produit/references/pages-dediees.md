# Quelle page d'arrivée : fiche, fiche par angle, listicle, advertorial, hybride, collection

À charger pour « landing page ou fiche ? », « fais une page pour cet angle », « listicle », « advertorial », « page article », et avant toute page qui n'est pas la fiche. Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`). Ancien `page-intermediaire.md` fusionné et archivé (`_archives/2026-11/ecom-page-produit-page-intermediaire-1.1.0.md`). Aucune page intermédiaire réelle n'a été mesurée par ce skill : les ordres de blocs sont des HYPOTHÈSES de travail ; les repères de formation sont ESTIMÉ (annoncé par la formation un praticien), jamais des règles.

## 1. La règle de départ
- **Débutant, produit visuel ou d'impulsion compris en 3 s : fiche classique, et rien d'autre.** On ne construit ni listicle, ni article, ni quiz, ni vidéo de vente tant que la fiche n'a pas passé la grille (85 %) et qu'un angle n'a pas vendu. Raison : une page neuve ajoute une variable ; sur un petit budget de pub (150 par exemple) on ne sait plus ce qui a joué.
- **La fiche sert toutes les pubs** : c'est la page qui mérite le soin. Les pages dédiées arrivent quand un angle gagne, pour dépenser plus sur les créas qui tournent déjà.
- **Une page = un avatar = une scène.** Un texte écrit pour deux avatars n'en touche aucun : deux avatars forts = deux pages (ou deux premiers écrans), pas un compromis.

## 2. Choisir le type (si X alors Y)
- **Règle mère : le type suit le produit, pas la mode** (17 pages à fort trafic lues le 28/11/2026, `exemples-pages.md`) : compris en 2 s et visuel = fiche ; beaucoup de variantes = collection ; catégorie nouvelle ou santé-bien-être = page éducative ; marché qui compare = listicle ; marque monoproduit installée = accueil. Advertorial : seulement identifié comme publicité, avec un vrai auteur, sans allégation interdite.
- **Regarder d'abord où vont les pubs du concurrent qui dure** (bibliothèque publicitaire de Meta) : fiche, accueil, page par profil ; plusieurs fiches pour le même produit = plusieurs pages en test, la mieux placée est la gagnante du moment (ESTIMÉ, méthode d'une vidéo de veille). On choisit son type de page après ce relevé, jamais en copiant la page.
- **Si 2 ou 3 angles vendent** (ex. un coussin chauffant : « le dos qui tire au bureau » et « le cadeau pour une mamie frileuse ») : une **fiche par angle**, même produit, même prix (OFFRE.md), mais image 1, titre, promesse et carte présélectionnée propres à l'angle ; la pub de l'angle pointe vers sa fiche. Une URL par angle, pas une par produit.
- **Si beaucoup de variantes visuelles** (plus d'une rangée de vignettes à 390 px, environ 8 et plus, HYPOTHÈSE) : tester une **page de collection** des variantes (même fond, même cadrage, note et nombre d'avis réels sur chaque vignette, badges vrais seulement, une tuile éducative possible dans la grille, clic vers la fiche avec la variante choisie) contre la fiche à vignettes ; jamais un menu déroulant. Test A/B seulement au volume de `diagnostic.md` §5.
- **Si le lecteur ignore encore son problème, ou la cause que le produit traite** (niveau de conscience 1 à 2 de l'étude, mécanisme nouveau, produit qui demande une explication) : **page éducative** de la boutique, ou **advertorial** identifié comme publicité, avant la fiche.
- **Si le produit crée sa catégorie** (personne ne sait ce que c'est) : la page dit « ce que c'est » avant « pourquoi c'est bien » : définition en une phrase, mécanisme, mode d'emploi en 3 étapes, usages par contexte ; le prix arrive au moment de l'offre, pas dans le héros.
- **Si 2 profils de l'étude réagissent à des angles différents** (âge, usage) : une page par profil, chacune avec sa pub (vu chez un concurrent qui scale, ESTIMÉ).
- **Si le marché est éduqué et saturé** (stade de sophistication 4 à 5, le client compare) : **listicle** ou **comparatif** contre les solutions déjà essayées.
- **Si l'on doit éduquer ET vendre sans étape de plus** (changement de mécanisme, soin fonctionnel) : **hybride** (article ou liste avec la buybox sur la même page).
- **Si le produit touche à la santé ou à l'apparence** (scepticisme élevé) : page intermédiaire possible, mais chaque allégation prouvée ; sinon on ne la fait pas.
- **L'accueil comme page d'arrivée** : seulement pour une boutique à un produit vedette (`structure-boutique.md` §3) ; sur un catalogue, trop de liens, la pub ne pointe jamais vers l'accueil.
- **Plus tard seulement** (au scaling, avec du volume) : quiz, page vidéo de vente, histoire racontée par une persona. Une histoire de persona n'est jamais présentée comme un vrai client.

## 3. Advertorial : ce qu'il doit avoir fait avant le bouton (règles, pas un gabarit)
Aucun ordre de blocs n'est donné ici : un plan figé recopie une structure de formation et fabrique des pages toutes pareilles. On écrit d'abord la vente en 5 intertitres, puis on vérifie ces contrôles (HYPOTHÈSE de méthode, à valider par un test au volume de `diagnostic.md` §5) :
- **Identifiable comme publicité** dès le haut, lisible (§6). Sans cette mention, la page ne part pas.
- **Le haut parle de la scène de la pub, pas du produit** : si le premier écran nomme le produit avant que le lecteur se soit reconnu, c'est une fiche déguisée, pas un article ; on la refait ou on envoie la pub vers la fiche.
- **Chaque affirmation sur la cause du problème est vraie et vérifiable** ; le client n'est jamais le fautif. Si la cause n'est ni vraie ni nouvelle pour le lecteur, l'advertorial n'a pas de raison d'exister : fiche classique.
- **Le « déjà essayé » vient de l'étude** (n/N) ; une tentative inventée pour la démonstration fait tomber la page.
- **La solution est nommée et prouvée sur l'échantillon** (`peu-de-texte.md` §11) ; non prouvée : on n'écrit pas l'article.
- **Seules les preuves qui existent apparaissent** (démonstration filmée, mesures ; avis seulement réels).
- **L'offre est celle d'OFFRE.md au centime**, le bouton suit les règles du §5 ; une urgence seulement si elle est vraie et datée (calendrier d'OFFRE.md), jamais une fausse rareté (« vérifier s'il en reste ») si le stock n'est pas limité.
- **Pied de page légal complet**, comme toute page de la boutique.
Contrôle final : les intertitres et les images, lus seuls, racontent la vente ; sinon on refait les intertitres avant le texte. Règle de décision : un article n'a pas de sens au lancement pour un produit qui se comprend en 3 s (un porte-clés, une gourde) ; il se justifie pour un produit qui crée sa catégorie ou qu'on achète après avoir cherché à comprendre (soin, complément, appareil), ou quand un angle qui vend demande une explication.

## 4. Listicle et comparatif : règles de décision
- **Si l'on ne peut pas nommer au moins 3 vraies alternatives que l'étude compte** (déjà possédées ou essayées, n/N), pas de listicle : la liste serait inventée.
- **Le titre porte le problème ou le résultat**, pas le nom du produit : sinon c'est une pub qui se cache.
- **Les critères de choix sont écrits avant le classement** et ce sont des critères réels de la catégorie (le n°1 de `types-produits.md` compris) ; s'ils ont été choisis pour que seul notre produit gagne, le lecteur le sent et la page perd sa raison d'être.
- **Chaque autre option reçoit une force et une limite vraies** ; une option sans force réelle sort de la liste. Une marque nommée suit les règles du §6.
- **Notre produit en tête seulement s'il gagne sur le critère n°1 prouvé** ; sinon on le dit et on fait une fiche, pas une liste.
- **La buybox arrive après la preuve**, pas de barre d'achat collante (on n'a pas encore lu le produit) ; la FAQ de vente ferme la page.
- Longueur : une lecture de 7 à 8 minutes au plus (ESTIMÉ, annoncé par la formation un praticien).

## 5. Le bouton et la continuité
- **Page longue qui éduque** : le bouton revient sous chaque bloc qui vient de lever une objection (5 à 8 fois sur les pages lues), avec une ligne de réassurance vraie dessous (délai d'expédition réel, garantie d'OFFRE.md), jamais un compte à rebours ; le prix apparaît au moment de l'offre.
- Le bouton d'une page dédiée va **à la buybox sur la même page ou directement à la fiche avec le lot et la variante présélectionnés** (`mise-en-oeuvre-shopify.md` §4, lien `?variant=`), jamais à l'accueil ni à une autre page intermédiaire.
- Même scène, même ton, même offre, même image de soi que la pub qui envoie le visiteur. Une pub drôle ne mène pas vers un article grave.
- Le prix affiché est celui d'OFFRE.md, au centime ; un écart de prix entre l'article et la fiche = contradiction (grille, critère Cohérence).
- Capture d'e-mail : une fenêtre d'inscription placée sur une listicle capterait beaucoup de visiteurs (ESTIMÉ, chiffre de formation non prouvé) ; jamais à l'arrivée, jamais cochée d'avance ; consentement et texte de la case : ecom-retention (`references/legal-email-sms.md`).

## 6. Légal et interdits (bloquant)
- **Publicité identifiable** : un contenu rédactionnel payé par la marque le dit clairement ; présenter une publicité comme de l'information indépendante est une pratique trompeuse en toutes circonstances (directive 2005/29/CE annexe I point 11 ; L.121-4 du Code de la consommation : VÉRIFIÉ (Légifrance, ouvert par la recherche B le 28/11/2026) pour l'existence du point ; HYPOTHÈSE sur son application exacte à un advertorial de boutique). Mention en tête, lisible, du type « Contenu publié par <marque> ».
- **Jamais** : faux journaliste, faux média, faux logo de presse, faux « témoignage de lectrice », faux commentaires sous l'article, page tenue par une personne inventée, faux blog ou faux artisan, page « docteur » ou « expert » qui n'en est pas un. Liste et raisons : `expert-ecom/references/pratiques-refusees.md`.
- **Comparatif** : sans concurrent nommé (« ce que tu as déjà essayé »), c'est plus sûr ; avec un concurrent identifiable, la comparaison doit être exacte, objective, vérifiable, sur des produits de même usage, sans dénigrement (L.122-1 et suivants du Code de la consommation : ESTIMÉ, récap de formation citant le Code, lu par la recherche C le 28/11/2026, Légifrance non ouvert). La pub qui mène à la page ne nomme jamais une grande marque (risque de refus et de restriction du compte, ESTIMÉ, annoncé par la formation un praticien).
- Tous les interdits du SKILL.md §5 et de `legal-fr.md` valent ici.

## 6 bis. Contrôle d'une page dédiée avant mise en ligne (en plus de la grille et du §6)
- Le type de page correspond au produit (§2) et à la pub qui y mène : même angle, même scène.
- Chaque note, nombre d'avis ou de clients vient d'une source qu'on peut montrer, et ces chiffres sont cohérents entre eux.
- Logos de presse, « vu dans », « recommandé par » : preuve archivée (lien vers l'article, accord écrit du professionnel), sinon retirés.
- Aucun auteur, médecin, journaliste ou média inventé ; un advertorial porte la mention publicité visible en haut.
- Avant/après : photos réelles, même lumière, même angle, sans retouche, avec la durée et le nombre de personnes.
- Comparatif : produit de même usage, critère vérifiable, sans dénigrement.
- FAQ de 6 à 15 questions tirées des vraies objections (avis, SAV, commentaires) ; délais réels, origine du colis jamais cachée.
- Téléphone : la buybox suit la première image ; les images racontent la page en défilant (usage, gros plan, schéma, photo client, comparatif).

## 7. Mesurer
- Taux de clic vers la buybox ou la fiche, puis conversion de ceux qui ont cliqué, comparés à la pub qui mène directement à la fiche ; juge final : profit par visiteur du tunnel entier (`ecom-offre/references/juge-rpv.md`).
- Un advertorial se juge sur le temps et le tunnel complet, pas sur son retour direct des premiers jours (ESTIMÉ, annoncé par la formation un praticien).
- Sous le volume de `diagnostic.md` §5, la comparaison est « indicative » ; on corrige par la grille et le test des visiteurs.

## 8. Erreurs de débutant
1. Lancer listicle, quiz ou vidéo de vente avant une fiche solide.
2. Bouton d'une page dédiée qui renvoie à l'accueil.
3. Article présenté comme indépendant, ou histoire de persona présentée comme un vrai client.
4. Une page par produit au lieu d'une page par angle gagnant.
5. Prix ou offre différents entre l'article et la fiche.
