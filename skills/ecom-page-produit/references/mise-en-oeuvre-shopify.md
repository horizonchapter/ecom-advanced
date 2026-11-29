# Mise en œuvre dans Shopify : natif, code ou appli

Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`), à partir de la relecture de l'agent boutique-shopify. Étiquettes (échelle commune des 3 skills) : « VÉRIFIÉ (code Dawn, 28/11/2026) » = lu par lui dans le code de Dawn sur GitHub (section du produit ; adresse dans `SOURCES.md`) ; « HYPOTHÈSE (source secondaire) » = vu par lui en résultats de recherche, page non ouverte, à vérifier dans l'éditeur ; HYPOTHÈSE = à vérifier dans l'éditeur. L'intégrateur n'a rien revérifié lui-même : revérifier avant de citer.

## 1. Règles de base
- Travailler dans une COPIE du thème (Thèmes > Dupliquer), jamais sur le thème en ligne. Mesures, captures et note se prennent sur l'aperçu de cette copie. Une maquette HTML sert au texte seulement.
- Thème gratuit officiel choisi pour ce qu'il a en natif (le thème en place est lu dans le STATE de la boutique). Un thème n'entre que depuis sa source officielle (Theme Store ou site de l'auteur), jamais une copie, même nettoyée ; toute règle de thème plus stricte écrite par le propriétaire (`<dossier de la boutique>/DECISIONS.md`, rang 2 : scan, contrôleurs) s'applique en plus ; un thème payant = achat du propriétaire. Les recettes de ce fichier sont écrites sur la base de Dawn : chacune se revérifie dans l'éditeur du thème réellement utilisé avant d'être citée. Noter dans le dossier de la boutique chaque fichier de code modifié, pour le reporter après une mise à jour du thème.
- Chaque appli est justifiée par le bloc qu'elle remplace ; vitesse mesurée avant et après (Lighthouse mobile sur l'aperçu) ; intégration désactivée si inutile ; à la désinstallation, vérifier qu'il ne reste ni extrait de code ni script. Jamais d'appli de faux compteurs, de fausses notifications d'achat ni de roue qui recouvre la fiche.

## 2. Chaque bloc du skill, et comment le faire
| Bloc | Comment | Coût |
|---|---|---|
| Barre d'annonce | Section native | Gratuit |
| Sélecteur de quantité | Bloc à retirer | Gratuit |
| 3 pictogrammes de réassurance | Bloc icône avec texte natif (`icon-with-text` dans Dawn, VÉRIFIÉ (code Dawn, 28/11/2026)) | Gratuit |
| Mini FAQ, fiche express | Bloc `collapsible_tab` natif | Gratuit |
| Barre d'achat collante | Réglage du bloc d'infos produit dans Horizon (HYPOTHÈSE, source secondaire) ; absente du code de Dawn (VÉRIFIÉ (code Dawn, 28/11/2026)) : code à ajouter | Gratuit ou code |
| Prix dans le bouton | Code, avec mise à jour en JS au changement de variante | Code |
| Cartes de lots | Aucun natif ; prix de chaque carte calculé, jamais écrit en texte libre (§4) | Code ou appli |
| Pastilles à image pour les variantes | Réglage de style d'option du thème (HYPOTHÈSE, à vérifier dans l'éditeur) | Gratuit |
| Comparatif | Image, ou section codée (l'éditeur de texte n'a pas de tableau) | Gratuit ou code |
| Palier de livraison, vente additionnelle dans le tiroir | Code ou appli | Poids à mesurer |
| Avis | Appli : « achat vérifié », date, répartition, publication sans tri (décret 2017-1436). l'appli d'avis maison de Shopify est retirée depuis le 06/05/2024 (VÉRIFIÉ (source secondaire), `applis-vitesse.md` §2) | Souvent payant : geste du propriétaire |
| Suivre ma commande | Page d'état de commande, ou appli | Gratuit ou appli |
| Logos de paiement | Réglage natif du thème qui lit les moyens activés (`shop.enabled_payment_types`, utilisé dans le pied de page de Dawn : HYPOTHÈSE à revérifier) ; jamais une image de logos collée. Sinon : demander au propriétaire la liste des moyens actifs | Gratuit |
| Date de livraison | Petit script dans le navigateur (pas en Liquid, qu'un cache figerait : HYPOTHÈSE technique forte), calcul interne depuis le délai du fournisseur converti en jours calendaires (jours fériés français et du pays d'expédition, fermetures du fournisseur, pire cas : `structure-boutique.md` §4 bis), affichage en dates seulement, fourchette « entre le X et le Y » ; aucune unité de jours montrée au client ; même calcul dans la barre d'annonce, la ligne sous le bouton et le panier (pas de frise sur la fiche, `peu-de-texte.md` §3) | Code léger |
| Paiement express | Boutons de paiement dynamiques du bloc boutons d'achat : seul réglage natif marche ou arrêt. Les réduire en CSS sous le bouton principal (le visiteur qui paie d'un geste doit voir que c'est possible) ; les retirer de la fiche seulement si une mesure montre qu'ils font sauter le choix du lot ou de la variante (l'express reste dans le tiroir et au paiement) ; vérifier sur la capture que le bouton principal reste le seul bouton plein | Gratuit |

## 3. Catalogue : à décider avant la page
Recommandation ESTIMÉE pour une boutique d'un seul produit à variantes visuelles : 1 produit avec N variantes (option affichée en pastilles à image) plutôt que N produits séparés. Gains : les avis se cumulent sur une page, le choix se fait par vignette, les lots se font en natif, un seul titre et une seule adresse pour le référencement ; les variantes restent visibles en collection. Garder N produits seulement si chaque variante a sa propre pub et sa propre page d'arrivée.

## 4. Lots en natif et gratuits (recette, à tester sur l'aperçu)
- Variantes = articles. Remises automatiques à montant fixe, non cumulables : « quantité minimale 2 : remise = 2 x prix unitaire − prix du lot de 2 » ; « quantité minimale 4 : remise = 4 x prix unitaire − prix du lot de 4 ». Shopify appliquerait la meilleure des deux (HYPOTHÈSE, source secondaire, à vérifier dans l'admin). Écrire honnêtement le cas de 3 articles (seule la remise de 2 s'applique).
- Les cartes ajoutent N lignes au panier, une par variante choisie, par l'API panier (`/cart/add.js`, plusieurs articles d'un coup) : chaque ligne garde son SKU fournisseur, l'exécution se fait un pour un.
- À éviter : une variante « lot de 2 » ou « lot de 4 », qui casse le choix par article et le lien avec l'article du fournisseur.
- **Prix affiché sur une carte = prix calculé, jamais tapé.** Le total de la carte se calcule depuis le prix de la variante et la vraie remise (Liquid qui lit `variant.price` et le montant de la remise, ou script qui lit le panier `/cart.js` après l'ajout et affiche le total réel). Un prix écrit en réglage texte du thème se désaligne au premier changement de prix, de remise automatique ou d'OFFRE.md : la carte annonce un montant, le panier en facture un autre, ce qui donne une contestation et une pratique trompeuse sur le prix. Piège réel : prix des lots en réglage texte (parce que Shopify refuse un réglage nombre à 2 décimales) pendant que le panier calcule son propre total : deux sources pour un prix (cas daté d'une boutique d'exemple). Tant que le calcul n'est pas codé : contrôle obligatoire « total du panier = total de la carte » pour chaque lot, sur téléphone, à chaque changement de prix, de remise ou d'OFFRE.md, écrit avec la date dans le dossier de la boutique (grille, « Rien de cassé »). Contournement du réglage nombre : prix en centimes entiers (3999) divisé à l'affichage (HYPOTHÈSE technique à tester).
- Appli de lots seulement si la recette native ne suffit pas. L'appli officielle Shopify Bundles ne gérerait ni le mélange au choix ni le prix par paliers (source tierce, HYPOTHÈSE).
- Lien de pub qui présélectionne un lot ou une variante : paramètre d'adresse (`?variant=`) pour la variante (HYPOTHÈSE pour le lot : code à prévoir).

## 5. Pièges du thème par défaut, à vérifier avant toute capture (liste des réglages à cocher : `structure-boutique.md` §2, étape 1)
1. Le bloc prix de Dawn affiche la traduction `products.product.shipping_policy_html` (« Frais d'expédition calculés lors du paiement ») dès que la politique d'expédition est remplie (VÉRIFIÉ (code Dawn, 28/11/2026)) : elle contredit « livraison offerte ». La réécrire dans Thèmes > Modifier le contenu par défaut. Même vérification dans Horizon, y compris la mention des taxes sous le prix (« Taxes incluses » est faux en franchise de TVA : « TVA non applicable, art. 293 B du CGI » ; HYPOTHÈSE sur le texte exact d'Horizon, à lire dans l'éditeur).
2. Boutons de paiement dynamiques (section 2).
3. Format de devise `{{amount_with_comma_separator}} €` (Paramètres > Général).
4. Paiement et e-mails de notification en français (Paramètres > Langues, Notifications).
5. Bandeau cookies natif (Confidentialité client) avec « Refuser » aussi visible qu'« Accepter ».
6. Ratio des médias de la galerie forcé en carré (bandes vides autour d'une image verticale, vu au test du 24/11/2026).
7. Copyright et « Optimisé par Shopify » relus.
8. Pages de politique générées depuis les modèles génériques (Paramètres > Politiques) : elles gardent souvent une autre durée de retour ; à aligner.

## 6. Nom du produit et adresse
Titre, adresse de la page (`/products/<mot-du-client>-...`), titre et description pour Google, texte alternatif : tous avec le mot que le client emploie (l'étude le dit). Changer l'adresse avec la case « créer une redirection » cochée.

## 7. Tests A/B dans Shopify
- Rollouts (admin : Marchés > Rollouts) : planifie des changements du thème principal, du paiement et des pages de compte, des remises ou des catalogues ; le type « Experiment » compare une version traitée à un témoin sur du vrai trafic avant de lancer (VÉRIFIÉ, help.shopify.com « Rollouts », page non datée, lue le 28/11/2026 ; revérifier le 2027-05-28). **Forfaits : Rollouts dès Basic, mais le type Experiment (le seul vrai A/B) seulement à partir du forfait Grow** (VÉRIFIÉ, help.shopify.com « Requirements and considerations for rollouts in Markets », page non datée, lue le 28/11/2026 ; revérifier le 2027-05-28). Grow coûte 105 €/mois, 79 €/mois en annuel, contre 36 € ou 27 € pour Basic (VÉRIFIÉ, shopify.com/fr/tarifs, lu le 28/11/2026). Conséquence pour une boutique sur Basic : **aucun A/B natif** ; passer à Grow pour tester = dépense du propriétaire (interdit de l'agent), proposée seulement au-dessus du volume minimal de `diagnostic.md` §5, jamais pour un premier lancement. Limites lues sur la même page : pas de thème « vintage », pas de changement de modèle Liquid dans un rollout, boutique en ligne seulement (pas de vitrine headless) ; une modification de catalogue change aussi les prix vus au paiement et dans les flux produits (Google) : vérifier avec ecom-google avant. Limites annoncées par des tiers (pas de test de prix, réglages de thème ou extensions d'applis) : HYPOTHÈSE, contredites en partie par la liste officielle des types de changements (thème, paiement et comptes, remises, catalogues).
- Volume minimal et méthode : `diagnostic.md` §5.
- Sinon (forfait Basic, ou test que Rollouts ne couvre pas) : un modèle de fiche alternatif servi par `?view=b`, et deux pubs identiques qui envoient chacune vers une version, lancées le même jour (sinon ce n'est pas un test : `diagnostic.md` §5). Une formation déconseille les applis de test bon marché pour leur découpage du trafic peu fiable (ESTIMÉ, avis d'auteur).
- Sous le volume minimal (`diagnostic.md` §5) : semaine A puis semaine B, écrit comme indication, jamais comme décision.

## 8. Ressources gratuites ou à très bas coût (une ligne chacune ; « achat = propriétaire »)
| Usage | Ressource | Limite, prix |
|---|---|---|
| Où le pouce s'arrête | Outil gratuit de cartes de clic et d'enregistrements de session (ex. Microsoft Clarity) | Gratuit selon l'éditeur (HYPOTHÈSE, relire à la date) ; consentement cookies obligatoire (publication-sure (skill optionnel, si installé : https://github.com/horizonchapter/publication-sure)) ; compte créé par le propriétaire |
| Entonnoir | Rapports d'analyse de Shopify (sessions, ajout au panier, paiement commencé, conversion) | Inclus ; noms des rapports à vérifier dans le compte |
| Vitesse labo | Lighthouse dans le navigateur, PageSpeed Insights | Gratuit ; une boutique sous mot de passe peut bloquer PageSpeed (HYPOTHÈSE) : Lighthouse sur l'aperçu |
| Vitesse terrain | Rapport de performance web de Shopify | Inclus, seulement avec du trafic |
| Pixel et événements | Outil de test des événements de la plateforme de pub (voir ecom-ads) | Gratuit |
| Paniers abandonnés | Relances : ecom-retention (`ecom-retention/references/execution-shopify.md`) | Inclus ou selon l'outil choisi par ecom-retention |
| Avis vérifiés | Appli d'avis (section 2) | Souvent payant |
| Moyens de paiement actifs | Admin Shopify > Paiements | Lu par le propriétaire |
