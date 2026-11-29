# Trouver un nom de marque

À charger pour « trouve un nom de marque », « ce nom est bon ? », « nom de la boutique », et pour MARQUE.md §2. Rédigé le 2026-11-28. Le nom de marque signe ; le nom du produit reste le mot du client (ecom-etude-cible, section 6).

## 1. Nom de marque contre nom du produit
- Le titre de la fiche, du flux Google et des pubs porte le mot que le client tape (« bougie parfumée », « chaussette de compression », « litière » : le mot du client, pas un mot de la marque ni du fournisseur). Le nom de marque vient après, ou à côté.
- Si le nom de marque décrit le produit, il ne se dépose pas et enferme la gamme ; s'il ne dit rien, la pub doit faire le lien : c'est le prix d'un nom fort.
- Les noms des variantes (têtes, coloris) suivent une convention unique et ne sont jamais des marques d'autrui ni des noms sous licence (personnage, jeu, série). Chacun passe deux contrôles, écrits dans MARQUE.md §2 : marque proche pour des produits similaires (requête identique sur data.inpi.fr et eSearch plus, après accord si le nom est celui du projet ; un nom de lieu public peut se chercher sans accord) ; origine suggérée (un nom de lieu ou de région ne doit pas faire croire que le produit en vient : ni drapeau, ni « fabriqué à », ni appellation protégée).
- **Nom d'un parc national, d'une collectivité, d'une entité publique ou d'une indication géographique** (marque ou variante) : leur titulaire peut former opposition au dépôt d'une marque qui porte atteinte au nom, à l'image ou à la renommée d'une collectivité, ou au nom d'une entité publique en cas de risque de confusion, ou à une indication géographique (art. L.712-4 du CPI, version en vigueur depuis le 15/12/2019 ; VÉRIFIÉ, Légifrance, ouvert le 28/11/2026). Les parcs nationaux ont en plus leurs propres marques collectives (art. L.331-29 du Code de l'environnement : ESTIMÉ, extraits de recherche, texte en vigueur non ouvert ; règles d'usage du nom et de l'emblème d'un parc : INCONNU). Règle : le texte propre au lieu se lit avant usage ; un tel nom n'est jamais la marque ni déposé ; en nom de variante, aucun emblème, logo, drapeau ni « fabriqué à », et la ligne s'écrit dans MARQUE.md §2 avec son étiquette.

## 2. Ce qu'un nom doit cocher (filtre)
1. 4 à 8 lettres, 1 à 3 syllabes (HYPOTHÈSE de praticien, aucune étude sur des boutiques).
2. À l'oreille, une seule façon de l'écrire : qui l'entend dans une vidéo le tape sans erreur.
3. Se dit sans hésiter en français comme en anglais ; aucun accent, « ç », chiffre, tiret, lettre doublée trompeuse.
4. Aucun sens gênant (vulgaire, négatif, ridicule) en français, anglais, espagnol, allemand, et dans la langue de chaque marché visé.
5. Pas descriptif du produit ni de sa qualité.
6. Ne ferme pas la porte à un deuxième produit voisin : il couvre la niche écrite (DECISIONS.md, fiche produit) et survit au 2e et au 3e produit qu'on y vendrait, un mot du sport plutôt qu'un sport précis, un mot de la route plutôt que « moto » (avis d'opérateur, ESTIMÉ, recherche K). Une ville ajoutée au nom, habitude des marques de mode, seulement si la marque y a une vraie attache : sinon c'est une origine suggérée, refusée (§1).
7. Aucune ressemblance de son, de sens ou d'image avec une marque connue de la même catégorie, ni avec le titre ou l'accroche d'un concurrent de l'étude (section 11).
8. Libre en marque, domaine et réseaux (`verification-depot.md`).
Les critères 1 à 3 se contrôlent par `python scripts/controle_marque.py --nom <nom1> <nom2>` ; 4 à 8 à la main.
**Décision** : critères 1 à 3, un raté = réserve, deux = écarté. Critères 4 (sens gênant), 5 (descriptif), 7 (ressemblance) et 8 (pris) : un seul raté suffit à écarter. Critère 6 (porte fermée) : réserve, sauf si le propriétaire a écrit qu'il n'y aura qu'un produit.
**Oreille française** : le script ne voit pas comment un Français écrit ce qu'il entend. Une terminaison anglaise (« oo », « ee », « y » final) s'écrit souvent « ou », « i » ou « é » : lister les graphies probables dans MARQUE.md §2 et faire du test des 5 personnes (§5) le contrôle prioritaire ; acheter ou rediriger la graphie la plus probable en domaine est une dépense à proposer, pas un réflexe.
Pourquoi la prononciation compte : en bourse, des titres au nom simple à dire ont mieux démarré que les autres, puis l'écart a disparu (ESTIMÉ, Alter et Oppenheimer, Princeton, 2006, en extrait) ; c'est un indice sur la facilité de lecture, pas une preuve pour une boutique.

## 3. Force d'un nom devant l'office
Repère : l'échelle de distinctivité de l'office américain (ESTIMÉ, page USPTO « strong trademarks » lue en extrait le 28/11/2026), qui vaut aussi comme repère en France, où l'INPI refuse un signe sans caractère distinctif ou qui décrit une caractéristique du produit (art. L.711-2 du Code de la propriété intellectuelle, ESTIMÉ, publications INPI en extrait).
- **Générique** (le nom de la catégorie) : jamais déposable. Refusé.
- **Descriptif** (dit ce que fait le produit) : faible, presque impossible à défendre. Refusé.
- **Évocateur** (fait penser à l'univers sans nommer le produit) : déposable, aide la pub. Le meilleur compromis au lancement.
- **Arbitraire** (vrai mot sans lien avec le produit) : fort, demande plus de pub pour créer le lien.
- **Inventé** (mot qui n'existe pas) : le plus fort, domaines et pseudos souvent libres ; à charger de sens par le contenu.

## 4. Méthode (environ 2 heures)
- Si l'étude de cible existe, partir de ses mots (sections 2 et 6) et du ton visé (`ton-de-marque.md`) ; sinon, le dire en tête et ne garder aucun nom avant l'étude.
- Si un mot décrit la catégorie, il est banni des candidats : on part de l'usage, du geste, de l'émotion, d'un son.
- Si la liste fait moins de 40 candidats, elle est trop courte pour qu'il en reste 3 après vérification : on continue. Procédés utiles : coller deux racines, couper un mot, changer une lettre, emprunter un mot étranger court.
- Si un générateur sert (connecteur Shopify `generate-business-names`, modèle de langue), il donne des pistes, jamais le choix ; il envoie le brief dehors : accord du propriétaire d'abord si le brief contient le nom du projet.
- Si un candidat rate un critère éliminatoire du §2, il tombe tout de suite, avec sa raison en une ligne. On vise 5 à 8 survivants, puis 3 à 5 vérifiés (`verification-depot.md`), puis le test du §5.
- Sortie dans MARQUE.md §2 : le retenu, 2 réserves vérifiées, la raison de chaque chute.

## 5. Test des 5 personnes (le fait le propriétaire ; l'agent ne contacte personne)
- Dire le nom à voix haute, sans l'écrire, à 5 personnes du public visé ; elles l'écrivent. Garder si au moins 4 sur 5 l'écrivent juste (seuil HYPOTHÈSE de praticien).
- Leur montrer le wordmark à côté de celui du concurrent n°1 de l'étude : il ne doit pas paraître moins sérieux. Noter les mots qu'elles associent au nom ; un mot gênant cité 2 fois = nom en réserve.
- Résultat écrit dans MARQUE.md §2 avec la date ; sans test, le nom est « retenu sous réserve ».

## 6. Pièges
- Tomber amoureux avant de vérifier, puis renommer après les premières ventes : avis, abonnés, pixel et domaine repartent de zéro.
- Croire qu'une lettre changée suffit : face à une marque connue pour des produits voisins, c'est la confusion probable qui compte, pas l'identité exacte.
- Nom anglais en France : permis ; un slogan ou une promesse en langue étrangère a sa traduction française (loi n° 94-665, art. 2, `expert-ecom/references/copy/mots-fr.md` §5).
- Nom à la mode ou tiré d'une licence : il vieillit et appartient à un autre.
- Changer le nom de la boutique dans Shopify ne change ni le domaine, ni les pseudos, ni le descripteur : tout se reprend à la main (pack, `pack-lancement.md`).

## 7. Cas fictif (pour l'exemple, aucun nom vérifié)
Boutique fictive : gourde pliable pour coureurs de trail, France. Brief : coureurs du dimanche qui détestent la gourde qui ballotte ; ton direct, tutoiement. Mots-sources : souffle, crête, léger, pli, gorgée. 48 candidats. Filtre éclair : « Plixo » (5 lettres, 2 syllabes, une orthographe) passe ; « Crête-Up » sort du script en RÉSERVE (accent et tiret), puis tombe à la main (se dit mal en anglais : deux critères ratés) ; « TrailBottle » sort en RÉSERVE (11 lettres), puis tombe à la main (descriptif) ; « Gorj » passe le script mais tombe à la main (à l'oreille, on écrit « gorge » : deux orthographes pour un son). Le script ne voit que les critères 1 à 3 : un OK du script n'est jamais un nom validé. Les 3 restants partent en vérification, puis au test des 5 personnes ; le retenu et 2 réserves vont dans MARQUE.md §2.
