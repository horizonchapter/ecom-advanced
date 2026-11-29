# Peurs, objections et mise en confiance d'un acheteur français

Version : 0.17.0 (historique : CHANGELOG.md). Hors de France, ce fichier ne vaut pas : produire d'abord `objections-confiance-<pays>.md` (`demarrage.md` § 7). Charger pour écrire les sections 4 (peurs) et 5 (objections et mise en confiance) de l'étude, ou dès qu'un chiffre de confiance est cité.
En bref :
1. Une objection n'entre qu'avec son n/N tiré des avis ; les formulations ci-dessous sont des HYPOTHÈSES à remplacer par les mots du client.
2. Clé unique de la section 5 : la famille (1 à 7) de `expert-ecom/references/copy/preuves-et-objections.md` § 2.
3. Les 12 familles de peur sont des sous-libellés facultatifs qui disent quoi chercher.
4. Chaque chiffre de confiance français porte sa source et sa date ; il ne vaut jamais hors de France.
5. Une preuve proposée est vraie, montrable et cohérente avec les autres chiffres de la page (clients, avis, note).
Règle : dans l'étude, une objection n'entre qu'avec son n/N tiré des avis. La taxonomie ci-dessous sert à savoir QUOI chercher et COMMENT répondre ; les formulations « ce qu'il se demande » sont des HYPOTHÈSES, à remplacer par les mots réels du client.
Clé unique de la section 5 : la famille parmi les 7 de `expert-ecom/references/copy/preuves-et-objections.md` § 2 (ça marche pour moi, crédible, moment, prix, vendeur, les autres, et si ça rate) ; c'est sur elle que se classent, se comptent et se recomptent les objections. La réponse en trois temps et la place de chaque réponse sont dans ce même fichier (§ 3 et § 4). Les 12 familles de peur ci-dessous sont des sous-libellés facultatifs (colonne *détail*) qui disent quoi chercher pour une boutique inconnue en France ; la correspondance fixe la famille, si bien que deux agents rangent la même objection au même endroit. Les 11 catégories du codage (SKILL.md § 2) disent la nature d'une idée ; une ligne PEUR, OBJECTION PRODUIT ou OBJECTION ACHAT reçoit ensuite sa famille.

## Ce que disent les données (avec leur pays et leur limite)
| Fait | Pays | Source et statut |
|---|---|---|
| Manquements sur 141 des 251 sites de dropshipping contrôlés en 2023 (délais non tenus, produits jamais livrés, faux avis dits vérifiés) ; 116 sur 215 en 2022 | France | DGCCRF ; page economie.gouv.fr refusée (403), chiffres lus sur l'extrait de recherche du 28/11/2026 : ESTIMÉ tant que la page n'est pas ouverte |
| La DGCCRF et l'INC conseillent de chercher « nom du site + avis » ou « + arnaque » et de vérifier l'adresse | France | même statut. Conséquence : l'acheteur cherche activement les signes du dropshipping |
| 83 % renonceraient à un achat s'ils ne se sentent pas en sécurité pour la carte ; 44 % sans facilité de paiement ; 72 % cherchent des codes promo ; 51 % utilisent l'IA pour éviter arnaques et faux avis | France | OpinionWay pour Sofinco, 1 006 personnes, 6-7/05/2026, article CB News du 08/07/2026 : VÉRIFIÉ sur l'article |
| Carte bancaire 92 % ; 4,6 moyens de paiement en moyenne ; 51 % paient en 3 ou 4 fois ; 76 % achètent sur smartphone (95 % des 18-24 ans) | France | FEVAD / Toluna Harris Interactive, échantillon non indiqué : VÉRIFIÉ (source secondaire : Siècle Digital, 04/02/2026, article ouvert le 28/11/2026) |
| Abandon au paiement (hors simples curieux) : frais en plus 40 %, livraison lente 20 %, méfiance pour la carte 19 %, compte obligatoire 18 %, paiement long 17 %, retours 13 % | États-Unis | Baymard, page lue le 28/11/2026 : VÉRIFIÉ. Jamais présenté comme un chiffre français |
| 5 avis = probabilité d'achat +270 % contre 0 avis ; achat maximal entre 4,2 et 4,5 étoiles, baisse vers 5,0 | États-Unis | Spiegel Research Center (Northwestern), vers 2017 : ESTIMÉ (extrait de recherche du 28/11/2026, page non ouverte) |
| Taille ou coupe = 1re raison de retour en habillement (53 %) | États-Unis | Coresight 2023 : ESTIMÉ (extrait de recherche du 28/11/2026, page non ouverte) |
| Freins à l'achat en ligne propres à la France (confiance, délai, retour) | France | INCONNU : aucun chiffre FEVAD trouvé le 28/11/2026. Ne rien citer avant de l'avoir trouvé |

## Taxonomie : 12 familles de peur
Correspondance avec les 7 familles communes : Taille, Usage réel → ça marche pour moi ; Conformité à la photo → crédible ; Regret d'impulsion → et si ça rate ; Prix, Frais cachés → prix ; Arnaque, Paiement, Délai → vendeur ; Avis, Peur sociale → les autres ; Retour → et si ça rate. La famille « moment » (« plus tard ») n'a pas de ligne ici : elle se lève par une date vraie (section 13), jamais par une fausse urgence.
| Famille | Ce qu'il se demande (HYPOTHÈSE de formulation) | Réponse qui rassure | Preuve à montrer | Piège |
|---|---|---|---|---|
| Arnaque, site sérieux | « C'est du dropshipping ? Je vais le recevoir ? » | Une vraie entreprise joignable | Mentions légales complètes (nom, adresse, SIRET), CGV, contact qui répond | Badges « 100 % sécurisé » inventés ; adresse cachée |
| Paiement | « Ma carte est en sécurité ? » | Prestataire connu, sans compte obligatoire | Logos des moyens réellement actifs près du bouton | Logos de moyens non activés |
| Délai | « Ça arrive avant le départ, avant Noël ? » | Fourchette de dates calculée (« reçu entre le X et le Y »), pire cas compris, et date limite de commande pour l'occasion, sous le bouton ; jamais « N à M jours ouvrables » sans date (règle d'`ecom-page-produit/references/confiance-et-paiement.md`) | Délai constaté, suivi de colis | Délai court affiché et non tenu : 1er manquement relevé par la DGCCRF |
| Frais cachés | « Combien au total ? » | Total visible avant le panier | Ligne livraison sur la fiche | Frais qui apparaissent au dernier écran |
| Retour | « Et si ça ne va pas ? Qui paie ? » | Politique simple près du prix | Délai, conditions, qui paie ; rétractation 14 jours (Code de la consommation, L221-18) | Garantie qui contredit les CGV ; les 14 jours légaux présentés comme un cadeau |
| Taille | « Ça va m'aller ? » | Mesure en cm, pour qui, comment ça se porte | Mesure de l'échantillon, photo portée | « Taille unique » sans chiffre |
| Conformité à la photo | « C'est pareil en vrai ? » | Photos de l'échantillon réel sans retouche | Photos et vidéos maison, gros plans | Photos fournisseur retouchées |
| Prix | « Pourquoi plus cher qu'ailleurs ? » | La différence concrète | Comparatif contre SES solutions, pas contre des marques nommées | Faux prix barré ; dénigrement |
| Avis | « Il y a des avis ? Ils sont vrais ? » | Aucun avis tant qu'il n'y en a pas ; ensuite tous, y compris moyens | Avis d'acheteurs vérifiés, répartition complète | Étoiles sans commandes ; avis triés |
| Usage réel | « C'est chaud ? Ça gratte ? » | La vérité, limite comprise | Test de l'échantillon | Promettre une performance non prouvée |
| Regret d'impulsion | « Je vais le porter une fois ? » | Usage répété réel | Plusieurs scènes vraies | Inventer des usages |
| Peur sociale | « Je vais avoir l'air ridicule ? » | Le ridicule est partagé, voulu | Groupe qui rit ensemble | Une personne seule moquée ; image qui fait peur |

## Mettre en confiance : l'ordre d'attaque de l'expert
1. D'abord les peurs qui bloquent tout (arnaque, défaut BLOQUANT comme la taille, délai), ensuite le désir. Une seule peur bloquante sans réponse annule toute attraction.
2. L'objection n°1 se traite à côté du bouton, pas dans la FAQ (fiche Sohuma lue à 390 px le 28/11/2026 : aide taille et échange juste avant le bouton, VÉRIFIÉ).
3. La cohérence est la première preuve : un seul nombre d'avis, une seule durée de retour, un seul seuil de livraison, une langue, une devise au format français. Des chiffres qui se contredisent sur une page font plus de dégâts que leur absence (4 boutiques sur 16 étudiées le 27-28/11/2026, VÉRIFIÉ).
4. Une note honnête de 4,2 avec ses avis à 1 étoile visibles convainc mieux qu'un 4,9 (Loop 4,2 sur 14 219 avis, lu le 28/11/2026 ; cohérent avec Spiegel, États-Unis).
5. Boutique neuve : pas d'étoiles, et le dire (règle d'honnêteté, ferme). Que l'absence d'avis assumée devienne une preuve de sérieux reste une HYPOTHÈSE : un seul exemple (Blockhead affiche qu'il n'a pas de faux avis, analyse du 27/11/2026, VÉRIFIÉ pour la phrase), aucune mesure de conversion.
6. Une garantie de longue durée, écrite en une ligne chiffrée, fait plus qu'un paragraphe de réassurance (efficacité ESTIMÉ, annoncée par une formation ; règles de la garantie en France : `copy/preuves-et-objections.md` § 5) ; une garantie qui ressemble à la marque marche (Snov : rembourse si les potes n'ont pas ri, lu le 28/11/2026).
7. La FAQ traite les objections de la cible ; la logistique va en page d'aide (règle d'opérateur reprise d'une formation), sauf délai et retour, qui restent écrits court sous le bouton pour un site inconnu en France (HYPOTHÈSE, ecom-page-produit tranche).
8. Une urgence n'est permise que vraie : une date, la même partout, et ce qui change après (Snov, 28/11/2026). Minuterie qui repart, « plus que X pièces », « X personnes regardent » : refusées (`expert-ecom/references/pratiques-refusees.md` § 2).
9. Objection qui a failli arrêter un acheteur (3e question du formulaire, `collecte.md` § 2) : elle passe devant une objection plus fréquente mais déjà levée par la page, si son n/N est comparable ; c'est celle qui coûte des ventes aujourd'hui.
10. Un verbatim tiré d'un avis ou d'un commentaire qui n'est pas celui d'un client de la boutique (avis Amazon, AliExpress ou Trustpilot d'un concurrent, commentaire sous sa pub) sert le vocabulaire et l'angle seulement : jamais affiché entre guillemets, jamais attribué, jamais présenté comme un avis ou un témoignage (L.121-4 point 28, VÉRIFIÉ Légifrance le 28/11/2026 selon `expert-ecom/references/regles-datees.md`). Une réponse anonyme au formulaire non plus : un témoignage affiché exige un avis publié par ce client.

## Ce que l'étude rend pour chaque objection
`objection | famille (1 à 7, clé de classement) | détail (facultatif, parmi les 12) | n/N (dont fiables) | verbatim [id] | réponse à écrire | preuve à montrer | où (sous le bouton, FAQ, page d'aide, pub) | statut de la preuve (existe, à produire)`

## Ce que l'étude rend pour le prix (section 15)
`concurrent | prix à l'unité | lots | prix par personne ou par unité | port | délai | retour | note | date et source du relevé` puis les verbatims PRIX en n/N, puis pour chaque écart : plus cher ou moins cher, et la raison concrète à dire sur la page (taille mesurée, service en français, délai...). Règle : jamais un angle ni un hook mené par le prix quand on est plus cher que le concurrent comparable (exemple de forme : un lot qui revient plus cher par personne que celui d'un concurrent comparable ; un hook « prix par tête » enverrait l'organisateur chez lui). Les prix se lisent dans le relevé daté de la section 15, jamais dans cet exemple.

Sources (URL, date, statut) : `SOURCES.md` à la racine du skill.
