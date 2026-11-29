# Diagnostic Google : symptôme, cause probable, geste

Chargé pour « pourquoi Google ne vend pas », « zéro impression », « ma campagne Shopping dépense sans vendre », et à chaque bilan hebdomadaire d'un compte qui diffuse. Rédigé le 2026-11-28, complété la nuit au tour 3 (contenu copié, valeur après offre post-paiement, avis, MPN). Les causes sont des hypothèses classées (HYPOTHÈSE d'opérateur sauf mention) : on teste la première, puis la suivante. On ne change qu'un maillon à la fois.

## 1. Avant de diagnostiquer
- Mesure contrôlée ce mois-ci (`mesure-google.md` §3) ? Sinon, le diagnostic porte sur la mesure, pas sur la campagne.
- Assez de données ? Sous 100 clics sur un produit, on lit les impressions et le taux de clic, pas la conversion.
- Le problème est-il Google ? Si la page ne convertit pas non plus avec Meta ou l'organique : ecom-page-produit d'abord.

## 2. Si X alors Y
| Symptôme | Cause à tester en premier, puis suivantes | Geste |
|---|---|---|
| Produits approuvés, zéro impression en fiches gratuites | titre fait de noms maison ; type de produit ou catégorie faux ; prix très au-dessus des offres visibles ; saison | porte de l'étape 0 (`google-ads-petit-compte.md` §2) : moins de 100 impressions en 4 semaines = titre réécrit avec les mots comptés de l'étude (`flux-produit.md` §3) ; lire les offres concurrentes sur Google Shopping |
| Zéro impression en Shopping payant | CPC plafond trop bas pour l'enchère ; budget épuisé tôt ; produits exclus du groupe | relever le CPC de 3 produits test sans dépasser le plafond du §3 de `google-ads-petit-compte.md` ; si le plafond ne suffit pas : Shopping payant non rentable, retour à l'étape 0 |
| Impressions, taux de clic sous 0,5 % sur 4 semaines (HYPOTHÈSE de seuil) | image principale illisible en vignette ; prix au-dessus du marché ; 70 premiers caractères flous | image refaite d'abord, puis prix comparés aux 5 premières offres (rapport de compétitivité si GTIN), titre relu seul |
| Clics, aucun ajout au panier | page, prix, délai, confiance ; ou annonce et page qui ne montrent pas la même variante ou le même prix | d'abord le point 11 de la grille (`merchant-center.md` §2 : 3 liens du flux ouverts sur téléphone en navigation privée) ; puis ecom-page-produit (diagnostic) |
| Ajouts, aucun achat | frais ou délai découverts au paiement ; moyen de paiement ; option payante cochée d'avance | même chiffre de livraison partout (`merchant-center.md` §2), commande test, `expert-ecom/references/pratiques-refusees.md` §2 |
| Ventes dans Shopify, zéro conversion dans Google Ads | balise, consentement, association d'événement | `mesure-google.md` §3 |
| Mesure cassée quelques jours (balise retirée par un changement d'appli ou de thème, site en panne) sous enchère automatique | l'algorithme apprend sur des jours à zéro vente | réparer, refaire le contrôle de `mesure-google.md` §3, puis exclusion de données sur la période, posée tout de suite et jamais retirée (VÉRIFIÉ 10370710, `google-ads-petit-compte.md` §8) ; jamais d'exclusion pour une promotion (ajustement de saisonnalité, même §8) |
| Part d'impressions perdue (classement) forte en Shopping | CPC sous l'enchère du marché ; titre, image ou prix faibles | ne pas dépasser le CPC plafond ; flux d'abord (`google-ads-petit-compte.md` §2 bis) |
| « Prix non concordant » sur des produits à lots | la page ouvre le lot présélectionné au lieu de la variante du lien ; prix qui change selon le pays (Markets) | point 11 de la grille, défaut signalé à ecom-page-produit |
| Dépense dès le premier jour au-delà du budget quotidien | comportement normal (jusqu'à 2 fois le budget un jour donné) | test : rien à toucher tant que la dépense cumulée reste sous le budget du test, pause au-dessus ; campagne permanente : rien à toucher si le mois reste sous 30,4 budgets (`google-ads-petit-compte.md` §4) |
| Conversions doublées | deux chemins de balise | n'en garder qu'un |
| ROAS de campagne bon, MER du mois plat, peu de clients neufs | la campagne vit de la marque | exclusion de marque, Search marque à part (`performance-max.md` §4) |
| Dépense sur des requêtes sans rapport | PMax flux seul ou extension d'URL ; négatifs absents | négatifs de départ et règle de tri (`google-ads-petit-compte.md` §5 : plus de 2 fois le CPC plafond sans ajout au panier = exclu en expression exacte), éléments fournis, ou retour au Shopping standard |
| CPC qui monte chaque semaine | concurrence de saison ; enchère automatique sans plafond | plafond de CPC, ou pause jusqu'à la saison suivante si le CPA diffusable est dépassé |
| Plusieurs refus le lendemain d'une solde ou d'un changement de lot | mot de promo dans le titre ou sur l'image ; prix soldé sans dates ; barré sans historique ; barré de lot envoyé par l'appli | `flux-produit.md` §5, puis `refus-suspensions.md` §2 |
| Avertissement ou suspension | identité, politiques, délais, prix | `refus-suspensions.md` §3, aucun nouveau compte |
| « Représentation trompeuse » alors que les points 1 à 11 de la grille sont verts (boutique de dropshipping surtout) | description et photos recopiées du fournisseur ou d'une autre boutique ; page « À propos » vide ou générique ; chiffres de clients ou d'avis incohérents (ESTIMÉ, témoignages) | point 12 de la grille (`merchant-center.md` §2) : phrase cherchée entre guillemets, image principale en recherche inversée, textes réécrits, « À propos » avec l'identité réelle, chiffres sourcés ; puis UNE demande de réexamen |
| Valeur de conversion Google différente du total Shopify sur les commandes avec offre après paiement | l'offre ajoutée après paiement entre ou non dans la valeur envoyée (INCONNU selon l'appli) | commande test avec l'offre acceptée (`mesure-google.md` §4) ; ROAS relu avec le rapport écrit dans le livrable |
| Avis produits refusés ou flux d'avis bloqué | avis non transmis (négatifs retirés), avis repris d'un autre site, avis écrits par la boutique ou générés, avis contre avantage non marqués | `merchant-center.md` §6 (règles 6098512) : flux complet, négatifs compris ; avis douteux retirés à la source, jamais recréés |
| Bon CPA un mois, mauvais le suivant | saison, usure, stock fournisseur, délai allongé | relire saison et délai réel avant de toucher aux enchères |
| Annonces d'un autre site sur le nom de la boutique, clients qui se plaignent d'une commande jamais passée chez nous | site copie | Search marque, captures datées, dossier de signalement par ecom-marque (`google-ads-petit-compte.md` §5) |
| « Offre en double » ou plusieurs fiches pour un même article | copie créée pour tester un titre, ou double synchronisation (deux applis, deux sources) | une seule offre par article et une seule source ; la copie sort du flux (`flux-produit.md` §3) |

## 2 bis. Compte Shopping qui stagne : l'ordre de réparation
Les quatre causes qui tuent un compte Shopping, d'après une agence (ESTIMÉ, méthode lue le 2026-11-28) : titres jamais retouchés, marque et hors marque mélangées, tout le catalogue dans une campagne, budget monté sur un flux cassé. Ordre de réparation, sans sauter d'étape : 1) flux (zéro refus, prix site = flux = paiement, stock synchronisé chaque jour) ; 2) titres (`flux-produit.md` §3) ; 3) découpage (`flux-produit.md` §7) ; 4) budget, en dernier, et seulement dans le plafond.

## 2 ter. Audit hebdomadaire (15 minutes, dès que du payant tourne)
À partir de l'export du flux et du rapport des produits des 30 derniers jours, quatre listes triées par dépense : 1) produits ou variantes qui dépensent sans conversion (candidats à l'exclusion, seuil : plus de 1 CPA diffusable sans ajout au panier, HYPOTHÈSE de méthode) ; 2) les 10 produits qui font la valeur, avec tout avertissement ouvert ; 3) titres qui commencent par la marque ; 4) attributs manquants (GTIN, ou MPN réel avec la marque du fabricant, ou `identifier_exists`, puis marque, couleur, taille, âge, genre) ; un MPN qui ressemble à un SKU de la boutique est vérifié auprès du fournisseur. Une IA peut produire ces listes à partir des deux fichiers ; l'agent relit, le propriétaire décide des exclusions. Le résultat va dans la section 2 ou 6 du livrable, daté.

## 3. Ce qu'on ne fait pas pendant un diagnostic
Changer budget, enchère, titre et image le même jour ; juger une campagne à enchères automatiques avant 6 semaines ; rallonger le budget pour « débloquer l'algorithme » sans conversion mesurée ; acheter une appli ou un CSS pour corriger un problème de page.
