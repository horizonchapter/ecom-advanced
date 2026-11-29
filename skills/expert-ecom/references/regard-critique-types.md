Version 0.6.0, 2026-11-28. À charger pour « pourquoi ça ne convertit pas », « mon produit est-il viable », « ça marchera sur ce type de produit ? », un bilan de test, ou quand une règle du pack risque de ne pas valoir pour le produit du jour. Aucun chiffre ici n'est tiré d'une vente réelle : les seuils sont ESTIMÉ ou HYPOTHÈSE, à recaler sur Shopify.

# Regard d'ancien et variantes par type de produit

## 1. Poser le diagnostic avant de proposer quoi que ce soit
Un ancien ne valide pas ce qui existe : il cherche la première étape où l'argent fuit. Ordre fixe, une cause à la fois, un chiffre qui la prouve.
1. **Demande** : des gens en veulent-ils, dans ce pays, déjà payés par d'autres ? Preuve : pubs actives depuis plus de 90 jours (HYPOTHÈSE), recherches, avis des concurrents. Aucune preuve = on ne répare pas la page, on revoit le produit.
2. **Économie** : CPA maximal HT complet sous le meilleur CPA plausible (`economie-unitaire.md` §4 et §5) = la pub perd même si tout le reste est parfait. Réponse : prix, lot, coût, produit. Jamais une nouvelle vidéo.
3. **Pub vers page** : clics sans ajout au panier = promesse que la page ne reprend pas, ou mauvais public. Lire clic lien, part de sessions, ajout au panier.
4. **Page** : ajouts au panier corrects mais personne ne démarre le paiement = frais, délai ou garantie découverts trop tard. Paiement démarré mais pas fini = confiance, moyens de paiement, total surprise.
5. **Produit** : bonnes ventes, mais retours, litiges, avis à une étoile qui répètent la même chose = défaut du produit ou promesse trop grande. Aucune pub ne le répare.
Règles de lecture : jamais un seul chiffre (un bon CTR avec zéro vente dit « mauvaise promesse », pas « bonne pub ») ; un test change UNE variable ; sous environ 50 clics par variante, aucune conclusion (écart détectable : `economie-unitaire.md` §7).

| Symptôme | Cause la plus probable | Où le lire | Geste |
|---|---|---|---|
| Beaucoup de clics, 0 ajout au panier | promesse de la pub absente de la page, ou public curieux sans besoin | pub et premier écran côte à côte | rendre le mot, la scène et l'offre de la pub identiques sur la page |
| Ajouts au panier, pas de paiement démarré | frais ou délai révélés tard, prix final inconnu | rapport de l'entonnoir Shopify | afficher prix final, livraison datée et retours près du bouton |
| Paiement démarré, pas fini | doute sur la boutique, moyen de paiement absent, option payante imposée | entonnoir, tests de commande | moyens connus, mentions légales visibles, rien de coché |
| Ventes mais le mois perd | CPA réel au-dessus du CPA maximal, remises, retours, TVA de pub | `pnl.py` sur le mois | agir sur prix ou lot avant la pub |
| Pub qui marchait puis s'effondre | usure de la création ou saturation de l'angle | fréquence, coût par résultat dans le temps (`ecom-ads`) | nouvel angle, pas un nouveau montage du même |
| Bons avis à l'achat, retours forts | produit différent de l'image, taille, couleur | motifs de retour | corriger l'image 1 et la fiche avant de relancer la pub |
Les moyennes de marché (CTR, conversion, CPM) servent à repérer l'absurde, pas à juger : une page à 0,5 % de conversion n'est « mauvaise » que si les visiteurs sont qualifiés et que le test dépasse l'écart détectable.

## 2. Contre-exemple : ce qu'un seul produit mal choisi coûte
Le cas réel figé dans l'historique du pack (non publié ici) est un contre-exemple, pas un modèle. Il cumule : demande non prouvée dans le pays visé, CPA maximal sous le meilleur cas plausible, délai plus long que la fête visée, page qui promet avant d'avoir un échantillon. Aucun texte, prix ni calcul n'en est repris pour un autre produit.

## 3. Variantes par type de produit : ce qui change, ce qui ne change pas
Ne change jamais : économie avant création, vrai avant beau, pratiques refusées, preuve avant promesse. Change : le poids de chaque risque. Photos, ordre des blocs et boutiques à étudier par type : `ecom-page-produit/references/types-produits.md`.

| Type | Ce qui rend l'économie viable | Ce qui tue la conversion | Spécifique légal | Preuve attendue | Test d'ancien |
|---|---|---|---|---|---|
| Beauté et soin | rachat : la valeur d'un client se calcule sur plusieurs commandes (HYPOTHÈSE à mesurer) ; marge brute large | allégation de résultat, peau sensible non rassurée, lot de quantité qui n'a pas de sens | cosmétique dans l'UE : personne responsable, rapport de sécurité, notification (`legal-vente-fr.md`) ; allégations encadrées | texture et résultat réels, mêmes conditions de photo, liste d'ingrédients lisible | le produit est-il notifiable avant la première vente ? |
| Maison | marge souvent plus basse (x3 à x4 annoncé, ESTIMÉ, guide cité dans la recherche C §8.4) ; panier par lots assortis | couleur ou taille réelles mal rendues, délai long pour un objet volumineux | produit en contact avec l'alimentaire ou les enfants : normes (`legal-vente-fr.md` §3) | pièce réelle, objet de taille connue à côté | le coût de renvoi d'un objet volumineux est-il compté ? |
| Animaux | achat récurrent possible pour le consommable ; émotion forte | promesse de santé animale, taille ou âge mal indiqués | allégations de santé animale, aliments : règles propres (à ouvrir avant) | l'animal qui utilise le produit, composition lisible | qui est le client : le propriétaire ou l'animal « qui aime » ? la preuve doit parler au propriétaire |
| Mode et accessoires portés | volume de variantes, marque qui s'installe | taille (retours massifs, ESTIMÉ), matière non décrite | textile : composition, REP, étiquetage (`legal-vente-fr.md`) | porté sur plusieurs morphologies, guide de tailles en cm | taux de retour par taille avant d'ajouter une couleur |
| Gadget tech | prix d'impulsion accessible, démonstration qui vend seule | « ça marche vraiment ? » sans vidéo, casse au transport, garantie impossible à tenir | produit électrique : sécurité et marquage CE, batterie | démonstration filmée du mécanisme, mesures | la démonstration tient-elle sans montage ? |
| Produit cher (plus de 100 €) | marge en euros qui absorbe un CPA élevé : le CPA maximal est plus large, le CPA plausible aussi | un seul visiteur sur la fiche rarement convaincu, besoin de se renseigner et de revenir | garantie légale à écrire en clair, retours coûteux à gérer, paiement en plusieurs fois (`legal-fr.md` d'ecom-page-produit) | avis longs, comparatif honnête, garantie et SAV visibles, personne à qui parler | un visiteur revient-il ? e-mail et reciblage comptent plus qu'une première pub parfaite |
| Consommable qu'on rachète | le rachat paie la pub du premier achat (délai de retour sur investissement à calculer) | mauvais prix du lot (un pot dure longtemps), pas de relance | abonnement : information et résiliation simple (`legal-vente-fr.md`) | délai d'usage réel, résultat dans le temps | quelle part rachète, et à quel intervalle ? tant que non mesuré, on ne planifie pas dessus |
| Cadeau saisonnier | fenêtre courte, pic de demande | délai plus long que la date limite, retours après la fête, stock invendable | délai annoncé tenable, aucune fausse urgence | date limite calculée sur le pire délai, carte cadeau si la date est dépassée | la date limite de commande est-elle atteignable avant même d'ouvrir ? (`pnl-tableau-de-bord.md` §5) |
| Bijoux | marge brute large, cadeau, rachat saisonnier | matière floue (plaqué, argent sans titre), photo qui ne montre pas la taille réelle, réaction cutanée | nickel, plomb, poinçon, pays (`reglementation-par-type.md` §11) | photo portée avec échelle, matière et titre écrits, garantie de la finition | « la photo et la matière sont-elles honnêtes ? » |
| Santé, bien-être (hors produit médical) | rachat, marge large | promesse thérapeutique, absence de preuve, plateformes de pub restrictives | allégations, compléments, dispositifs médicaux : refusé sans avis d'expert | étude ou avis d'expert cités, jamais de promesse de guérison | « puis-je tout prouver par écrit ? » |
| Cuisine | utile au quotidien, démonstration filmée facile | contact alimentaire non documenté, taille ou capacité mal indiquée | contact alimentaire, électrique | démonstration filmée, capacité en unités locales | « est-ce sûr pour l'aliment et la tension locale ? » |
| Bébé et enfant | émotion forte, achat répété à chaque âge | sécurité non prouvée, âge mal indiqué | jouets, puériculture, essais par pays | rapport d'essais du modèle, âge précis | « le dossier de sécurité est-il complet ? » |
| Sport et plein air | passion, lots d'accessoires, saison | norme absente pour un équipement de protection, taille, retour volumineux | EPI, normes, saisons inversées | utilisation filmée, norme citée | « la saison du pays est-elle bonne ? » |
| Auto et moto | achat de passion ou de nécessité, panier élevé | compatibilité modèle par modèle, retour coûteux | homologation par pays | tableau de compatibilité, référence OEM | « le client sait-il que ça va sur son véhicule ? » |
| Jardin | saison, volume | colis lourd et volumineux, saison manquée, vivant ou périssable refusé | produits chimiques refusés, électrique | photo en situation, dimensions réelles | « le port mange-t-il la marge ? » |
| Maison et déco (grands objets) | panier élevé, émotion | couleur et dimension réelles, délai de fabrication long | contact enfant, électrique | photo en intérieur, dimensions côté client | « le client peut-il se projeter ? » |
| Tech et accessoires de marque tierce | prix d'impulsion, compatibilité | contrefaçon, compatibilité floue, garantie | marquage, marque d'autrui refusée | liste de compatibilité, démonstration | « le produit est-il vraiment le mien à vendre ? » |
| Produit digital en appoint | marge très haute, livraison immédiate | rétractation avec accord exprès, TVA du pays du client, remboursements | services numériques et TVA | extrait et accès immédiats | « la TVA du pays du client est-elle traitée ? » |
| Abonnement (consommable) | revenu récurrent, valeur client | résiliation difficile, rappel absent, taux de désabonnement | règles d'abonnement par pays (`marches-monde.md` §13) | parcours de résiliation visible, rappel avant renouvellement | « le client peut-il partir en deux clics ? » |

**Produit à régime propre** (cosmétique, électrique et lampe, accessoire d'animal porté, bougie, jouet, bijou, contact alimentaire) : avant toute variante de ce §3, classer le produit dans le tableau de `reglementation-par-type.md` §1 ; un document manquant ferme la page et la pub, quel que soit le diagnostic. Paramètres du projet (plafond, marché, fournisseur, statut) : `parametres-projet.md`, jamais ceux d'un autre projet.

## 4. Règles du pack qui ne valent pas pour tout produit
- **Lots** : valent pour ce qui se partage, s'offre, se consomme ou se porte en groupe ; pas pour l'objet durable (un gros pot, un meuble) : monoproduit plus complément (`ecom-offre`).
- **Présélection du lot à plus forte marge** : valable si la marge par commande est le critère ; pour un produit d'impulsion peu connu, tester aussi le lot le plus vendu (variante).
- **Preuve filmée** : obligatoire pour une promesse d'usage (gadget, sport, soin) ; pour un cadeau de pur effet visuel, la photo réelle suffit si rien n'est promis.
- **Délai de livraison** : décisif pour le cadeau saisonnier, secondaire pour un consommable de routine.
- **Avis** : une boutique neuve sans avis n'invente rien ; le produit cher en a besoin avant le trafic payé.
- **Abonnement** : seulement après la mesure du rachat, jamais au lancement.
- **Test de 150 €** : un test de demande à petit budget juge une accroche, jamais un produit cher dont le cycle d'achat est long.

## 5. Les cinq erreurs d'un diagnostic paresseux
1. Réparer la page alors que l'économie est perdante.
2. Lire un ROAS de plateforme sans le MER du mois.
3. Changer trois choses d'un coup puis conclure.
4. Citer une moyenne de marché comme verdict d'une page.
5. Valider « parce que ça ressemble à un concurrent » : ce que le concurrent vend peut aussi ne pas se vendre (jamais d'imitation sans preuve que sa page est active depuis longtemps).
