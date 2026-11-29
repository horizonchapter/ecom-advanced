# Coder et compter (§ 1 et § 2 du SKILL.md, en détail)

Version : 0.17.0 (historique : CHANGELOG.md). Charger avant de remplir le tableau `codage`, et pour relire le codage d'un autre agent.
En bref :
1. Un avis par ligne dans `avis-bruts-AAAA-MM-JJ.md`, classes A (comptées), C (à part), V et M (jamais) (§ 0).
2. Négatif, fiable, général et valeur sont quatre champs indépendants (§ 2) ; gros volume : tirage par couches (§ 1 bis).
3. Groupes du BLOQUANT fixés avant le codage (§ 3) ; verdict à trois chiffres calculé par `compter.py` (§ 3 bis).
4. Confiance d'une scène = sites distincts parmi ses avis fiables (§ 4) ; mots comptés avec le script (§ 5).
5. Seuls verbatims, hooks et questions vont entre « » (§ 6) ; règles par section de l'étude (§ 7).

## 0. Fichier d'avis (sorti du § 1 du SKILL.md)
- Nouvelle collecte = nouveau fichier `avis-bruts-AAAA-MM-JJ.md` daté de la collecte ; l'étude cite le nom exact du fichier qu'elle compte. Mise à jour sans collecte : le dernier fichier, sous son nom.
- Ligne : `[A017] source | note/5 | date | fiabilité | texte`, sur UNE ligne. Premier mot de la source = le site (`amazon.fr #3`, `formulaire #1043`) ; note absente : `INCONNUE` ; jamais d'élision « [...] » : couper en deux fragments. Un id ne sert qu'une fois.
- Classes déclarées en tête du fichier. A : avis, questions d'acheteurs, forums, formulaire, sondage, appels, SAV et retours sans nom ni e-mail ; avis probablement arrangé : `douteux (raison)`. C : commentaires sous des pubs ou des posts. V : vendeurs et marques, e-mails de concurrents compris. M : mots du propriétaire. V et M jamais comptés.
- En tête aussi : avis affichés par site (nombre, note moyenne, date, *négatifs tous collectés : oui/non*), base du taux affiché du § 3 bis.
- Colonne « mot pour mot » jamais traduite ; une traduction va à côté, étiquetée.

## 1. Unités
- Un avis = le texte entier d'un auteur. Un fragment = un morceau d'avis ; N compte alors des fragments et l'écrit en tête. L'avis d'origine se note dans la source ; inconnu : le dire en tête.
- Une source = un site. Plusieurs messages du même site = une seule source pour la confiance.
- Les seuils (30 avis, 5 avis pour un avatar ou un angle FONDÉ) ne se franchissent qu'en avis entiers fiables. En fragments, tout reste HYPOTHÈSE.
- **Statut de la base** (en tête de l'étude ; un statut, pas une étiquette de fait) : *BASE SUFFISANTE* = 30 avis entiers fiables ou plus ; sinon *BASE FAIBLE*, et chaque compte de l'étude est HYPOTHÈSE. Même définition partout (SKILL.md § 1, Sortie, grille ligne 3).
- **Seuils du skill** : règles de décision choisies par le pack, pas des faits. Ils s'écrivent *seuil du skill, non validé sur ventes*, jamais VÉRIFIÉ ni ESTIMÉ, même quand un repère d'opérateur les a inspirés. Le 25 % vient de un arbitrage de méthode. Liste complète :
  - base et avatars : 30 avis entiers fiables ; 100 visés en COMPLET ; un tiers de négatifs ; 5 avis fiables pour un avatar ou un angle FONDÉ ;
  - BLOQUANT : 25 % (un quart) ; 10 négatifs ; 30 négatifs (fin de la sensibilité) ; 5 % (minoritaire) ;
  - âge et durée : 18 mois (avis ancien) ; 14 jours (relevé réutilisable, n°1 périmé) ; 7 jours (écart entre deux relevés) ; 5 jours (pub trop récente pour compter) ; 60 jours (refaire l'étude) ;
  - volumes : 300 avis, 150 négatifs par site, 5 avis par couche (gros volume, § 1 bis) ; 3 commentaires (objection qui revient sous nos pubs) ; 10 réponses au formulaire ; 30 commentaires lus pour la conscience ;
  - temps : 3 h (EXPRESS), 5 h (arrêt), 1 à 2 jours (COMPLET).

## 1 bis. Gros volume (site à plus de 300 avis affichés)
Cas courant chez un leader. Coder 1 000 avis à la main n'apporte rien de plus qu'un tirage bien fait ; un tirage mal fait fausse tout.
- **Négatifs (notes 1 à 3)** : tous collectés jusqu'à 150 par site ; ils portent le BLOQUANT. Au-delà, tirage par couches comme ci-dessous.
- **Couches** : note (1, 2, 3, 4, 5) x période (trimestre de l'avis) x site. Dans chaque couche, prendre les avis dans l'ordre chronologique, un sur k (k = affichés de la couche / visés), jamais les « plus utiles » (extrêmes).
- **Taille visée** : 100 avis A en COMPLET, dont un tiers de négatifs au moins ; au moins 5 avis par couche non vide, ou toute la couche si elle en a moins.
- **En tête du fichier d'avis** : un tableau `site | note | période | affichés | collectés | k`. Sans ce tableau, l'étude n'est pas un tirage : elle s'écrit *échantillon non tiré (choix de l'agent)* et ne donne aucun taux sur les avis affichés.
- **Ce que `compter.py` sait** : rien des poids. Il recompte le fichier tel qu'il est (n/N non pondérés) et calcule le verdict sur N, ce qui reste prudent (les négatifs y sont surreprésentés).
- **Taux sur les avis affichés** (à la main, à côté de la ligne du groupe) : ê = somme, couche par couche, de (plaintes du groupe dans la couche x affichés / collectés), écrit `· ê ≈ <x>/T avis affichés (pondéré, ESTIMÉ, calcul)`. Il informe ; il ne change jamais le verdict du script.
- **Comptes des scènes** (désir, douleurs, avatars) : n/N du fichier, avec la mention *échantillon par couches, négatifs surreprésentés* en tête ; une scène surtout tenue par des négatifs ne se dit jamais « majoritaire chez les acheteurs ».

## 2. Négatif, fiable, général, valeur
Ces quatre champs sont indépendants : *fiable* dit si l'auteur est crédible, *général* dit de quoi il parle, *négatif* dit s'il se plaint, *valeur* dit ce qu'il rapporte.
- **Libellé-mot et langues à mots composés** : `*mot* n/N` compte les avis dont le texte contient le mot entier (pluriel s/x compris). En allemand, néerlandais et langues nordiques le client écrit des composés (« Plastikgeruch », « Hartplastik ») : lancer `compter.py --sous-chaine`, qui compte le mot partout dans le texte, et l'écrire en section 0. Un mot trop court (« Box ») en sous-chaîne attrape trop : prendre une scène du codage à la place.
- **Négatif** : note de 1 à 3. Note INCONNUE : négatif seulement si le texte décrit un défaut, une déception, un retour ou une plainte ; la ligne du codage porte alors `plainte`. Phrase mixte (bien mais défaut) = négatif seulement quand la note est INCONNUE ; avec une note connue de 4 ou 5, la note décide : l'avis n'est pas négatif, mais la plainte reste codée dans son groupe (`groupe=`) et compte dans « tous avis ». Conseil, question, effet voulu = pas négatif.
- **Fiabilité** : `fiable`, ou `douteux` suivi de la raison (doublon, avis offert, traduction automatique, pas d'achat vérifié, texte générique, plusieurs avis du même jour, avis affiché par la marque sur son site). Un douteux est gardé et compté à part.
- **Ancienneté** : avis d'avant un changement CONNU de fournisseur, de version ou de taille du produit : `douteux (ancienne version)` (sorti du ratio des fiables, gardé dans tous les négatifs). Avis de plus de 18 mois (seuil du skill, non validé sur ventes) sans changement connu : `fiable ; ancien (plus de 18 mois)` ; il compte normalement. Un groupe du BLOQUANT dont plus de la moitié des plaintes sont anciennes l'écrit à côté de ses ratios (*plaintes surtout anciennes : défaut peut-être corrigé, mesure sur l'échantillon d'abord*). Date de l'avis inconnue : rien à marquer, le dire en tête.
- **Général** : message de forum, conseil ou question sur la catégorie en général (« les gourdes fuient dans le sac »), pas sur un produit acheté. Le codage porte `général` dans la note. Règle de décision :
  - jamais `plainte`, jamais dans un `groupe=` du BLOQUANT, jamais dans le classement des douleurs du produit ;
  - il compte en PEUR (à l'usage), CROYANCE, DÉJÀ ESSAYÉ, VOCABULAIRE ou DÉCLENCHEUR, et peut fonder une objection à prévenir sur la page ;
  - un conseil pour éviter un problème prouve une peur de la catégorie, pas un défaut du marché : il s'écrit ainsi dans l'étude.
- Test rapide avant chaque ligne : « cet auteur a-t-il eu CE produit (ou le même article) entre les mains ? » Non : `général`.
- **Valeur du client** (note `valeur=`, sur une ligne au moins de l'avis) : `valeur=réachat` (il dit avoir racheté, ou la commande Shopify le montre), `valeur=lot` (il a pris un lot de 2 ou plus, ou en parle), `valeur=unité` (une seule unité, souvent en promotion). Sources : texte de l'avis, export des commandes sans nom, réponse au formulaire. Inconnue : rien. Une boutique qui scale vit des clients qui reviennent et qui prennent le lot : leur voix pèse plus.
  - Sous-compte écrit à côté d'un compte : `*scène* n/N, dont k fiables, dont r à forte valeur` (r = avis `réachat` ou `lot`), recompté par `compter.py` ; toujours écrit juste après `dont k fiables`, sinon le script ne le lit pas. Obligatoire pour le désir principal (section 1) et pour la scène qui fonde chaque avatar (section 2) dès qu'une valeur est connue ; sinon *valeur INCONNUE*, écrit une fois en section 7 ou 2.
  - Règle de décision : à compte égal (écart de 2 avis fiables au plus), l'avatar ou le désir au plus fort r mène. Un r ne rend jamais FONDÉ une scène sous 5 avis fiables.
  - Avis de tiers (concurrents, places de marché) : valeur presque toujours inconnue ; seul un « j'en ai racheté » écrit compte.

## 3. Groupes du BLOQUANT (écrits en section 0 AVANT le codage)
Un groupe = des plaintes que règle la même mesure ou la même preuve. La liste se fixe avant de coder, chacun avec sa mesure et sa règle d'entrée en une ligne ; c'est elle que le relecteur contrôle.
- Une plainte va dans le groupe dont la mesure la réglerait. Couture qui serre le nez = ajustement (une dimension la règle) ; couture qui craque = finition (un test de résistance la règle) ; « pas de relief, image plate » = conformité visuelle (photo du produit reçu).
- Deux mesures pour une plainte : deux lignes de codage, une par groupe (`compter.py` ne lit que le premier `groupe=` d'une note).
- Un groupe nouveau découvert pendant le codage : ajouté à la liste avec la mention *ajouté pendant le codage* et sa raison, avant tout calcul de ratio.
- Interdit : fusionner ou séparer des groupes après avoir vu les ratios pour passer ou rater le seuil. Un regroupement fait après coup s'écrit avec les deux calculs, avant et après.

Liste de départ par type de produit (à adapter, jamais à remplir de force) :
| Type de produit | Groupes de départ et leur mesure |
|---|---|
| Porté sur le corps (vêtement, chaussette, bonnet, bijou, accessoire) | ajustement (mètre ruban, dimensions mini et maxi) ; conformité visuelle (photo du produit reçu sans retouche face aux visuels) ; matière et confort (épaisseur mesurée, toucher, odeur, gratte) ; finition (couture, impression après lavage : test de lavage) ; performance annoncée (chaleur, étanchéité : test filmé) |
| Objet qui fonctionne (gadget, petit appareil) | ne marche pas ou panne (test sur plusieurs cycles) ; autonomie ; prise en main et notice ; bruit ; conformité et sécurité (marquage, GPSR : `expert-ecom/references/legal-vente-fr.md`) |
| Contenant, maison, déco | fuite ou étanchéité (test filmé) ; dimensions réelles contre photo (mesure) ; matière et odeur ; solidité ; nettoyage |
| Tous les produits, en plus | livraison et délai (date de commande et de réception) ; SAV et retour (délai de réponse réel) ; prix et valeur perçue (relevé des prix du marché) |
Soin, cosmétique, bien-être : pas de groupe « effet » mesuré par l'agent ; une plainte de réaction ou de tolérance remonte en tête comme signal de viabilité (conformité), jamais comme un angle.

## 3 bis. Verdict d'un groupe (calculé par `compter.py`, recopié tel quel)
Trois chiffres par groupe, sur une ligne : `<groupe> a/b négatifs fiables · c/d tous négatifs · e/N tous avis`. a et c = plaintes du groupe parmi les négatifs ; e = avis A codés dans le groupe, négatifs ou non ; N = tous les avis A du fichier. Le troisième chiffre dit combien d'acheteurs se plaignent, les deux premiers seulement de quoi se plaignent les mécontents.
1. **Seuil** (seuil du skill, arbitrage RC3 point 5) : au-dessus si a x 4 > b ou c x 4 > d.
2. **Moins de 10 négatifs** : aucun verdict, ni BLOQUANT ni « aucun BLOQUANT ». Un groupe au-dessus du seuil s'écrit *BLOQUANT non mesurable (n négatifs), à vérifier en priorité* ; il se traite comme un BLOQUANT (mesure sur l'échantillon due avant tout lancement) et la collecte de négatifs entre dans les manques de fin. Les autres groupes : *non mesurable*.
3. **Sensibilité, de 10 à 29 négatifs** (méthode fixe) : groupe au-dessus du seuil, retirer 1 plainte du groupe et ajouter 1 négatif hors groupe, sur les deux ratios ; s'il repasse sous le seuil : *BLOQUANT fragile*, qui reste BLOQUANT. Groupe sous le seuil : ajouter 1 négatif dans le groupe ; s'il passe au-dessus : *non bloquant fragile*, à surveiller au prochain lot d'avis. Dès 30 négatifs, pas de sensibilité.
4. **Taux absolu** (seuil plancher, seuil du skill) : BLOQUANT avec e x 20 <= N (5 % des avis ou moins) : *BLOQUANT minoritaire*. Il reste BLOQUANT (même mesure, même levée), mais il se traite comme une objection PAGE au bouton : jamais un signal de viabilité, jamais l'angle d'une pub froide. Quand l'en-tête du fichier d'avis donne le nombre d'avis affichés de chaque site (relevé daté) et que TOUS les négatifs de ces sites ont été collectés, la ligne ajoute `· e/T avis affichés` (ESTIMÉ, calcul) et le test du 5 % se fait sur T ; sinon sur N (le fichier, qui surreprésente les négatifs, donne un taux plus haut : prudent). Exemple de lecture : 4 plaintes de taille sur 12 négatifs d'un produit noté 4,8 sur 300 avis affichés = *BLOQUANT fragile, minoritaire* (4/300).
5. Chaque qualificatif rendu par le script (*non mesurable*, *fragile*, *minoritaire*) est écrit dans l'étude, sinon `compter.py` sort en code 1. Ils se cumulent (*BLOQUANT fragile, minoritaire*).

## 4. Confiance d'une scène (sortie de `compter.py`)
Sites distincts parmi les avis FIABLES de la scène : ÉLEVÉE = 3 ou plus ; MOYENNE = 2, ou un seul site qui est le formulaire ou le sondage (réponse à une question) ; FAIBLE = 1 ; AUCUNE = 0 (scène tenue seulement par des douteux ou des lignes C).
- AUCUNE : la scène peut nourrir une proposition À TESTER, jamais mener un avatar, un angle FROID classé devant un autre, ni un titre de page.
- Un thème peut regrouper des scènes si c'est écrit, avec les comptes de chaque scène à côté.

## 5. Compter un mot (champ lexical, nom du produit, mots de recherche)
- `*mot* n/N, dont k fiables` : `compter.py` compte les avis dont le texte contient le mot entier, pluriel en s ou x compris. Le mot s'écrit comme dans les avis (avec ses accents) ; la forme tapée sans accent se note à côté, en italique, sans compte.
- Langue : dans une étude de la France, un mot trouvé seulement dans des avis en anglais n'est pas un mot du client français. Écrire après le compte `, dont j en français` (compté à la main, le script ne le lit pas) ; un mot à j = 0 ne mène ni le titre ni un hook.
- Synonyme : un mot de suggestion (*humour*) n'est jamais rattaché au compte d'un autre mot (*délire*). Ce sont deux lignes, l'une avec son compte, l'autre à 0/N.
- Compte ancien d'une autre étude ou d'un autre fichier, sans ligne source : jamais écrit `*libellé* n/N` (le script le lirait) ; il s'écrit `13 sur 28 (ancien, non recomptable)`, une fois, en section 0.

## 6. Citations et sortie de `verifier_verbatims.py`
- Entre « » : seulement les verbatims (avec id), les hooks et les questions proposés. Tout le reste (mot isolé, suggestion de recherche, phrase de décision, ancien compte, consigne) va en *italique*.
- Le script liste à part les phrases sans id de moins de 3 mots : chacune est un oubli d'italique, à corriger avant de rendre. Les phrases plus longues et les questions restent à vérifier à la main : chacune doit être un hook ou une question de la section 5 ou 12.
- Erreur vue : citer entre « » la consigne du propriétaire ou un mot comme *pourquoi* ; la liste du script grossit et le relecteur cesse de la lire.

## 7. Règles de comptage par section (sorties du SKILL.md)
- Un commentaire très aimé compte une fois ; ses réactions vont dans la source.
- Un avatar repose sur 5 avis fiables au moins qui portent son trait ; en fragments, aucun seuil n'est franchi (HYPOTHÈSE). Âge, prénom, revenu absents des avis : N/A ou HYPOTHÈSE fondée. Utilisateur mineur : l'acheteur adulte mène.
- Biais écrits en tête : extrêmes surreprésentés, SAV et retours = problèmes, commentaires = non-acheteurs, formulaire et appels = objection franchie ; sources qui dominent.
- Ligne douteuse citée : « (douteux) » après le verbatim ; ligne V ou M : « (vendeur) » ou « (propriétaire) », jamais présentée comme un client.
- Section 3 : aucune douleur d'avant l'achat dans les avis : écrire *0/N douleur d'avant l'achat*, puis le tableau titré *frictions d'usage*.
- Section 4 : chaque case des 4 forces liste ses thèmes avec leur `n/N`, sans les additionner ; puis peurs avant l'achat et à l'usage.
- Section 5 : clé = la famille (1 à 7, `expert-ecom/references/copy/preuves-et-objections.md` § 2) ; objections produit puis achat, les bloquantes d'abord ; réponses à la 3e question, au sondage et aux appels comptées à part ; boutique sans vente : questions prêtes. Liste des ids négatifs (fiables, douteux) recopiée de la section 0.
- Section 6 : chaque verbatim porte son **origine** (nos clients / tiers). Nom du produit : le mot du client pour le produit et la catégorie, face au titre du site (8 mots au plus) ; écart en tête.
