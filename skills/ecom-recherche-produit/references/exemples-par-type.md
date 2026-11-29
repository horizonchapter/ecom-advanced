# Exemples par type de produit, diagnostic et apports de la recherche K

À charger : noter un produit d'un type qu'on connaît mal, ou diagnostiquer un produit qui ne convertit pas. Version 0.2.0, rédigé le 2026-11-28. Un exemple montre un GENRE, jamais un modèle à copier (anti-copie : règles reformulées, aucun texte ni image recopiés). Les pages citées sont des captures de 2024-2025 lues le 28/11/2026 : leur état actuel est INCONNU, l'efficacité de chaque bloc est ESTIMÉ (aucune conversion fournie par la source). Le produit à visage imprimé d'une boutique d'exemple n'est PAS un exemple : c'est un contre-exemple (§3).

## 1. Huit types, ce qu'on y regarde d'abord
| Type | Exemple réel lu (capture 2024-2025) | Ce qui y marche (observé) | Porte qui casse le plus souvent | Variante de règle |
|---|---|---|---|---|
| Beauté et soin | Blissy (taie en soie), Luminance (poudre de maquillage), Zephta (soin capillaire) | une raison par bénéfice, preuve par photo client, geste simple en une minute | 3 (tout le monde promet la même chose) puis légal (allégation, cosmétique : personne responsable UE, CPNP) | red flag allégation éliminatoire ; réachat compté seulement avec un cycle d'usage écrit |
| Maison | The Pillow Home (oreiller) | schéma de position, entretien (housse lavable), garantie en grand | 4 (échantillon : qualité mesurable) et délai (volumineux, port) | colis lourd : coût rendu au pire cas avant tout |
| Animaux | aucune page lue ; niche citée par un opérateur comme bonne entrée (ESTIMÉ, avis d'auteur) | achat par amour, consommables | légal : un complément ou un aliment pour animaux est réglementé en UE (ESTIMÉ, source secondaire) | traiter comme un consommable ; une santé animale non prouvée = red flag |
| Mode et accessoires utiles | Everstride (chaussettes de compression), Armadilo (sabots), Saguaro (chaussures barefoot), Viasox | utilité visible en 3 secondes, guide des tailles près du sélecteur, photos portées sur plusieurs personnes | taille et retours : le retour mange la marge | un produit de mode n'est retenu que s'il a une utilité démontrable en 3 secondes ; REP textile |
| Gadget tech, objet nouveau | PlantWave (objet nouveau) | « qu'est-ce que c'est » d'abord, puis usages, prix après la démonstration | 3 (copie en 6 semaines) et 4 (batterie, norme CE, électrique : filière REP) | norme et garantie avant la pub ; durée de vie du produit = SAV |
| Produit cher (plus de 100 €) | aucun lu en entier : règle d'opérateur seulement (ESTIMÉ) | la confiance avant le prix : garantie, preuve, livraison datée | 2 (le CPA plausible monte avec le prix, la tranche compte) et 3 | test par paliers, jamais un budget de produit à 30 € ; paiement fractionné à chiffrer ; colis de plus de 150 € : régime douanier |
| Consommable qu'on rachète | ARMRA et Happy Mammoth (compléments, abonnement par défaut avec remise d'entrée), Waterdrop (goûts) | forfaits 1, 2 et 4 avec celui du milieu en avant, abonnement | 1 (marché déjà tenu par des géants) et légal (allégations santé) | le réachat se compte avec un cycle d'usage ; abonnement résiliable aussi simplement que souscrit |
| Cadeau saisonnier | Pammys (claquettes, accueil monoproduit) : saison ; autres : aucune lue | panier d'impulsion, lot « un pour chacun » | saison et délai : une date limite passée tue la porte | `saisonnalite.md` : date limite calculée, plan hors saison obligatoire |

Pour chaque ligne, les chiffres de conversion sont INCONNU : ces pages ne les donnent pas. Une page copiée sans produit comparable ne convertit pas pour autant.

**Types à régime propre** : cosmétique (personne responsable, INCI, allégations sur l'apparence), électrique et lampe (déclaration UE de conformité du modèle, DEEE, étiquette énergie), accessoire d'animal porté (charge de rupture, tailles en cm), bougie (fiche de données de sécurité, étiquette CLP) : red flags du `grille-produit.md` §3 et documents de `expert-ecom/references/reglementation-par-type.md` §1, demandés au geste 7 avant l'échantillon payé. Fournisseur UE (laboratoire, atelier) : clé `"origine": "UE"` de `porte2.py`.

## 2. Pratiques vues sur ces pages à REFUSER (pas des modèles)
Faux médecin signé sur deux advertorials de marques différentes, faux média, fausse urgence permanente, compteurs de clients sans source, allégations de santé ou de minceur chiffrées : liste unique `expert-ecom/references/pratiques-refusees.md`. 7 pages sur 17 en contiennent au moins une (VÉRIFIÉ sur les captures, K du 28/11/2026). Un annonceur qui scale avec ces pratiques n'est pas une preuve de demande saine : sa pub peut disparaître avec son compte.

## 3. Diagnostic : pourquoi ce produit ne convertit pas (ordre des suspects)
Un ancien ne valide pas ce qui existe. Il parcourt dans cet ordre, s'arrête au premier suspect prouvé, et l'écrit :
1. **Valeur perçue** : le même objet à 50 % du prix ou moins sur une place de marché (porte 3). Preuve : Lens et prix rendu daté.
2. **Panier trop bas** : CM2 en euros par commande qui ne paie pas un CPA plausible de la tranche de prix (porte 2). Preuve : sortie de `scripts/porte2.py`.
3. **Cadeau sans réachat** : acheteur unique, aucun lot, aucune suite (`recurrence-mrr.md`).
4. **Saison finie** : fenêtre passée ou date limite dépassée (`saisonnalite.md`).
5. **Promesse non prouvée en 3 secondes** : le bénéfice ne se voit pas sans lire.
6. **Délai et avis** : colis lents ou produit non conforme, donc avis qui piquent et compte publicitaire bridé (règle 5 du SKILL).
7. **Marché déjà tenu** : trop d'annonceurs, un leader géant, aucun mécanisme.
Contre-exemple joué : un cas réel non publié ici : suspects 1, 2, 3 et 4 réunis (panier bas, cadeau sans réachat, saison courte, note 11/32). Le lire pour voir comment un verdict honnête se rédige, pas pour copier le produit.

## 4. Apports de la recherche K (vidéos YouTube du guide, 5 sur 5 lues, juin à décembre 2025)
Tout est ESTIMÉ (avis d'auteurs de formation) sauf mention. Un repère situe, il ne décide jamais.
1. **Trois critères de niche** : demande permanente, large audience, beaucoup de produits gagnants déjà prouvés dans la niche (garde-fou contre le changement de niche après 2 ou 3 échecs).
2. **Sept niches citées** : auto-moto-vélo, sport, animaux, maison (la plus vaste), beauté-cosmétique, santé (déconseillée aux débutants : comptes bloqués), mode avec utilité.
3. **Un produit, plusieurs niches** : le même objet se vend en santé, beauté ou mode selon l'angle ; le tableur de veille a une colonne « angle » distincte de « niche ».
4. **Filtres de recherche de boutiques qui montent** (outil payant : accord du propriétaire requis, interdit de l'agent) : 40 000 à 300 000 visites par mois, au moins +200 % sur un mois, 30 pubs actives ou plus, 150 produits ou moins. La méthode se garde, l'outil n'est pas un prérequis.
5. **CA d'un concurrent** : trafic affiché fois 3, puis environ 1 € par visiteur (0,70 à 2 € selon les boutiques) : ordre de grandeur, jamais une preuve, hors calcul.
6. **Lire les essais ratés** : la date d'ajout des produits et les fiches multiples pour le même produit montrent depuis quand il se bat et quelle offre gagne ; noter aussi les anciennes offres.
7. **Annonceur qui ne coupe rien** : déjà règle 13 du SKILL ; **format** : plus de 95 % de vidéo chez le concurrent = tester en vidéo ; **page d'arrivée** : regarder vers où vont ses pubs.
8. **Hors UE** : les données de portée manquent dans la bibliothèque Meta ; pour la France la bibliothèque publique suffit.
9. **Hémisphères** : un produit d'hiver tourne en Australie l'été européen : noté, hors cap (`saisonnalite.md`).
