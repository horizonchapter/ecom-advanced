Version 0.6.0, 2026-11-28. À charger dès que la marque se vend, ou se vendra, hors du pays où le dépôt est pensé : `verification-depot.md` (INPI, EUIPO) et `marque-us.md` existent, ce fichier les complète par les autres régions et par la langue, le ton, la loi d'étiquetage et le statut du titulaire. Marché, langue, devise, statut, fournisseur : lus dans le projet, jamais « France » par défaut ; rien d'écrit : poser la question ou présenter les options (§1). Atlas général : `expert-ecom/references/marches-monde.md` (autre agent ; absent : le dire). Étiquettes : VÉRIFIÉ seulement pour une page ouverte ce jour ; les montants et délais d'offices ci-dessous sont ESTIMÉ (connaissance d'opérateur, à rouvrir sur le site de l'office avant tout dépôt). L'agent ne dépose rien, ne paie rien : il prépare la liste et le dossier, le propriétaire fait le geste.

# La marque selon le marché

## 1. Question d'entrée
« Dans quels pays la marque vend-elle, et lesquels viendront dans deux ans ? » : une marque déposée seulement dans un pays n'existe pas ailleurs ; le premier déposant l'emporte dans la plupart des systèmes (« premier déposé » : Chine, UE, Royaume-Uni...) alors qu'aux États-Unis c'est l'usage qui fonde le droit, avec le dépôt qui le prouve. Options à présenter : un pays maintenant (coût minimal) ; le pays de vente + l'UE ou les États-Unis quand 3 mois de ventes existent ; un dépôt international par le système de Madrid (OMPI) à partir d'un premier dépôt national, pour désigner plusieurs pays (taxe de base + taxe par pays désigné : ESTIMÉ). Priorité : où se fait la vente et où se trouve le fournisseur (§5).

## 2. Où et comment déposer (régions, ESTIMÉ, montants lus dans des résultats de recherche du 2026-11-28, pages des offices non rouvertes ; chaque ligne à rouvrir sur le site de l'office avant le geste, revérifier le 2027-05-28)
| Région | Office | Principe | Ordre de grandeur d'un dépôt (ESTIMÉ) | Particularités |
|---|---|---|---|---|
| France | INPI | premier déposé ; classes de Nice | 190 € pour une classe, en ligne | opposition par un tiers ; voir `verification-depot.md` (opposition 400 € + 150 €, 2 mois : déjà lu) |
| Union européenne | EUIPO | marque de l'UE valable dans tous les États membres, une opposition dans un seul pays peut la bloquer | 850 € pour une classe, +50 € la 2e, +150 € les suivantes | opposition de 3 mois après publication (voir `verification-depot.md` §4) |
| Royaume-Uni | UKIPO | marque britannique séparée depuis le Brexit | environ 170 £ pour une classe | la marque de l'UE ne couvre pas le Royaume-Uni |
| États-Unis | USPTO | droit d'usage, dépôt en usage réel ou en intention d'usage ; examinateur qui refuse pour risque de confusion | environ 350 $ par classe | un déposant résidant hors des États-Unis doit être représenté par un avocat américain (règle USPTO depuis 2019 : ESTIMÉ) ; détails `marque-us.md` |
| Canada | CIPO | depuis 2019, usage non exigé avant le dépôt | environ 450 CAD pour une classe | français et anglais pour la description |
| Australie | IP Australia | premier déposé | environ 250 à 400 AUD par classe | |
| Nouvelle-Zélande | IPONZ | idem | environ 150 à 250 NZD par classe | |
| Suisse | IGE | premier déposé | environ 550 CHF jusqu'à trois classes | hors UE : un dépôt UE ne couvre pas |
| Golfe | offices nationaux (Émirats, Arabie saoudite...) | dépôts séparés par pays ; langue arabe pour la version locale | INCONNU | arabe (translittération) à vérifier avec un conseil local |
| Amérique latine | offices nationaux (Brésil INPI, Mexique IMPI) | premier déposé, délais longs | INCONNU | portugais ou espagnol local |
| Chine (fournisseur) | CNIPA | premier déposé ; des tiers déposent les marques occidentales avant leurs propriétaires | INCONNU | si le fournisseur est en Chine, un dépôt chinois bloque le piratage de marque : à décider avec le propriétaire |
Classes de Nice utiles en boutique : 3 cosmétiques, 5 compléments et produits d'hygiène, 9 appareils électroniques, 12 véhicules et pièces, 14 bijoux, 18 maroquinerie et articles pour animaux, 20 mobilier, 21 ustensiles de cuisine, 24 textiles maison, 25 vêtements, 28 jouets et articles de sport, 35 vente au détail en ligne (classe qui couvre le service de boutique). Une marque de boutique multiproduit : classe 35 + les classes des produits dominants ; un dépôt en une classe ne protège pas les autres.

## 3. Nom : ce que la langue et le marché changent
- Double test de langue (cas limite des marchés de langues différentes, Royaume-Uni et Allemagne par exemple) : le nom se lit (1) dans la langue de CHAQUE marché visé, (2) dans la langue du fournisseur ou de l'usine qui l'imprime (faute de saisie, sens local) ; `scripts/controle_marque.py --nom` signale les pièges connus de `references/pieges-sens.csv` (EN, DE, FR, ES, IT), jamais une preuve d'absence : un natif relit. Exemple fictif : « Ordnix » sonne rangé en anglais, mais « nix » veut dire « rien » en allemand familier.
- Nom vérifié dans chaque langue du marché : sens, sonorité et connotation en allemand, espagnol, portugais, italien, néerlandais, polonais, arabe (translittération), anglais américain et britannique ; un nom inoffensif en français peut signifier autre chose ailleurs (INCONNU : le skill ne connaît pas toutes les langues, il liste les langues à faire relire par un natif).
- Nom prononçable dans toutes les langues du marché (voyelles simples, pas d'accent ni de lettre propre à une langue) : règle de `nom-de-marque.md` §2, renforcée dès qu'on vise l'international.
- Domaine : extension du marché (.com pour les États-Unis et le Canada, .co.uk, .de, .fr, .es, .it, .nl, .com.au, .ch) ; acheter l'extension d'un marché avant d'y vendre ; prix et disponibilité à lire chez le registrar (jamais acheté par l'agent).
- Noms de comptes sociaux : même identifiant partout ; vérifier la disponibilité par plateforme.
- Nom de société : en France (INPI et greffe), aux États-Unis (registre de l'État ; un nom de commerce se déclare séparément), au Royaume-Uni (Companies House) : un nom de société disponible ne vaut pas marque disponible.

## 4. Ton, couleurs et images selon le marché (`ton-de-marque.md` et `logo-couleurs.md` font la règle générale)
| Marché | Ton de marque | Couleurs et images |
|---|---|---|
| États-Unis | enthousiaste, direct, bénéfice et preuve en avant ; l'humour passe, l'ironie est risquée | les contrastes forts ; diversité des visages |
| Royaume-Uni | pince-sans-rire, sobre, modeste ; l'emphase américaine paraît fausse | |
| Allemagne, Autriche, Suisse alémanique | précis, factuel, qualité et certifications ; vouvoiement | sobriété, couleurs peu criardes |
| France | élégant, un peu littéraire, clarté (voir `ton-de-marque.md`) | |
| Espagne, Italie | chaleureux, expressif, esthétique et convivialité | |
| Pays-Bas, Belgique | direct, simple, sans fioriture | |
| Pays nordiques | minimaliste, durable, honnête ; aucune allégation écologique sans preuve (greenwashing surveillé) | palettes calmes, nature |
| Pologne et Europe centrale | direct, pratique, rapport qualité-prix, confiance (avis, retours simples) ; polonais natif, jamais un anglais seul (ESTIMÉ, savoir d'opérateur) | photos concrètes du produit en usage ; prix en PLN ou devise locale |
| Australie, Nouvelle-Zélande | décontracté, familier | extérieur, lumière |
| Golfe | respect des normes culturelles, famille, générosité, bilingue arabe et anglais (écriture de droite à gauche : le logo doit avoir une version arabe ou rester lisible en miroir de mise en page) | éviter les images jugées indécentes ; vert apprécié ; périodes religieuses sensibles |
| Brésil, Amérique latine | chaleureux, proche, expressif ; langue locale | couleurs vives |
Couleurs : un symbole peut changer de sens selon la culture (blanc et deuil dans plusieurs pays d'Asie, vert dans les pays musulmans, rouge en Chine) : vérifier si on vise ces marchés (HYPOTHÈSE d'opérateur, à faire valider par un natif).

## 5. Étiquetage, nom du fabricant et allégations par zone (ce que la marque porte sur le produit)
| Zone | Ce qu'on doit y lire | Remarque |
|---|---|---|
| UE | nom et adresse du fabricant ou de l'importateur, et de la personne responsable dans l'UE (règlement général sur la sécurité des produits, depuis le 13 décembre 2024 : ESTIMÉ), numéro de lot, langue du pays sur la notice ; composition textile, marquage CE ; mention « fabriqué en... » facultative sauf pour les produits qui l'imposent | une marque blanche vendue sous un nom propre rend la boutique « fabricant » aux yeux de la loi sauf mandat écrit du fabricant (`types-de-produit.md`) |
| Royaume-Uni | personne responsable au Royaume-Uni ; UKCA ou CE selon la famille | marché séparé de l'UE |
| États-Unis | pays d'origine sur le produit ; « Made in USA » : critère FTC strict (« all or virtually all ») ; allégations de santé ou de bio réglementées (FDA, USDA, FTC) ; garantie écrite = Magnuson-Moss ; étiquette de cosmétique en anglais avec liste d'ingrédients | une revendication fausse de « Made in USA » ou de « bio » est un risque d'action de la FTC |
| Canada | étiquette bilingue (anglais et français) pour les produits préemballés | |
| Australie, Nouvelle-Zélande | pays d'origine : règles de l'« Australian Made » (ESTIMÉ) | |
| Golfe | étiquette en arabe pour certaines catégories, certificats de conformité (SASO, ESMA...) | INCONNU pour le détail |
| Amérique latine | étiquette en langue locale, certificats d'importation | INCONNU |
Revendications de marque (« premium », « écologique », « naturel », « sans... », « cliniquement prouvé ») : preuve en dossier avant l'usage, valable dans chaque pays où la phrase est vue (une promesse permise dans un pays peut être interdite dans un autre).

## 6. Statut du titulaire de la marque
Le titulaire du dépôt est la personne ou la société qui contrôle la marque : un dépôt au nom d'un particulier est possible mais bloque un transfert à une société future ; un dépôt au nom d'une société future (LLC, Ltd, SASU...) demande que la société existe d'abord (décision du propriétaire, argent et formalités : jamais exécuté par l'agent). Statut à écrire dans MARQUE.md §10 : micro-entreprise ou société en France ; société à l'étranger (LLC américaine, Ltd britannique : coûts et avantages dans ecom-offre `marches.md` §7). Un changement de titulaire ou de statut après dépôt : cession enregistrée à l'office (coût et délai INCONNUS ici). L'agent écrit la comparaison, jamais la décision.

## 7. Plateformes et protection de la marque
Programmes de protection de marque des plateformes (Amazon, Meta, TikTok, Shopify : ESTIMÉ) exigent une marque enregistrée ou en cours ; en leur absence, la boutique n'a pas de moyen simple de faire retirer une copie. Un faux site qui reprend la marque : procédure de retrait auprès de l'hébergeur et du registrar (UDRP pour un domaine : 1 500 $ pour une personne, déjà lu dans `verification-depot.md` §6). Surveillance des dépôts proches : opposition dans le délai de chaque office.

## 8. Règles datées et INCONNU
Montants des offices, exigences d'avocat américain, classes : ESTIMÉ, lus le 2026-11-28, à revérifier le 2027-03-01 sur chaque office avant dépôt ; règle générale sur la sécurité des produits UE : ESTIMÉ. INCONNU : coûts des offices du Golfe et d'Amérique latine, délais d'examen par pays, risques de translittération en arabe, règle chinoise actuelle de dépôt de bonne foi. Un dépôt à l'étranger : l'agent écrit la fiche (classes, pays, coûts connus, conseil à demander) et le propriétaire décide ; décision-business avant toute dépense.
