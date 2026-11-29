Version 0.5.0, 2026-11-28. À charger quand une règle Google (Shopping, PMax, Merchant Center) risque de ne pas valoir pour le produit du jour, et pour « pourquoi mon Google ne convertit pas ». Boutiques citées : GENRE à étudier, jamais copier ; « lue » = page ouverte par les recherches C et K le 2026-11-28, « non ouverte » = HYPOTHÈSE de connaissance à ouvrir avant usage. Diagnostic commun de tout le pack : `expert-ecom/references/regard-critique-types.md`.

# Google selon le type de produit

## 1. Ce qui ne change jamais, ce qui change
Ne change jamais : flux honnête (GTIN réel ou absence déclarée), titre = mot du client, mesure contrôlée avant le premier euro, marche par marche. Change : la demande déjà présente dans la recherche, le CPC tenable, le risque de refus et le rôle du réachat.

| Type | Demande dans la recherche | Risque Merchant Center | Ce qui rend le payant tenable | Test d'ancien |
|---|---|---|---|---|
| Beauté et soin | forte, requête par problème ou ingrédient ; marques connues en tête | cosmétique : personne responsable UE, notification ; allégations de résultat ou de santé = refus (ESTIMÉ) | rachat et routine en lot ; CPA maximal calculé sur plusieurs commandes seulement une fois le rachat mesuré | le produit est-il notifiable AVANT la liaison ? |
| Maison | requêtes par objet, matière, dimension ; concurrence de grandes enseignes | couleur et dimensions fausses = retours ; objet volumineux : délai et frais de retour | panier élevé ou lots assortis ; marge souvent plus basse (ESTIMÉ, K C §8.4) | le CPC plafond tient-il avec les frais de renvoi comptés ? |
| Animaux | requêtes par animal, taille, âge | allégations de santé animale ; aliments à règles propres (à ouvrir) | consommable : le rachat paie le premier clic | la fiche dit-elle la taille ou l'âge de l'animal dans les 70 premiers caractères ? |
| Mode et accessoires | requêtes par type et couleur ; marques fortes en tête | attributs vêtement obligatoires (âge, genre, couleur, taille), composition textile | volume de variantes, retours par taille sous contrôle | taux de retour par taille avant d'ajouter une couleur |
| Gadget tech | requêtes par fonction (« chargeur sans fil pliable ») ; ou aucune requête : produit de nouveauté | électrique : marquage CE, batterie ; garantie à tenir | vidéo en fiche ; un produit sans requête ne se vend pas par Shopping : il se vend par la pub qui crée la demande | existe-t-il une requête, oui ou non ? (planificateur de mots-clés, compte vide) |
| Produit cher (plus de 100 €) | recherche comparative, longues sessions, retour du visiteur | prix cohérent partout, retours et garantie lisibles, délai honnête | CPA maximal plus large en euros ; reciblage et e-mail comptent ; avis longs | un visiteur revient-il avant d'acheter ? la mesure suit-elle les 7 à 30 jours ? |
| Consommable qu'on rachète | requêtes par usage et par marque ; comparatif de prix | abonnement : information et résiliation | le rachat paie le CPA du premier achat (à mesurer, jamais supposé) | quelle part rachète à 90 jours ? |
| Cadeau saisonnier | pic de recherche court (fêtes) ; données du flux 3 à 5 jours ouvrés avant | `sale_price_effective_date`, délai plus long que la date limite | fenêtre étroite : budget et date limite calculés avant d'ouvrir | la date limite de commande est-elle tenable avec le pire délai ? |

**Produit à régime propre** (régime et documents : `expert-ecom/references/reglementation-par-type.md`). Ce que ça change dans Google : lampe ou source lumineuse, classe énergétique et étiquette sur la fiche, et attributs de classe énergétique du flux s'ils existent pour la catégorie (ESTIMÉ, aide Merchant Center à lire avant le flux) ; cosmétique, aucune allégation de soin ni de résultat chiffré dans le titre ou la description ; accessoire d'animal porté, taille en cm et animal visé dans les 70 premiers caractères ; électrique, « garantie légale de 2 ans » écrite comme un droit, jamais comme un avantage ; objet d'ambiance cher, photo du produit allumé en image principale seulement si elle reste fidèle (une image qui embellit le produit trompe).

Boutiques à étudier pour la fiche et le titre (genre) : beauté, Typology, Horace (non ouvertes) ; maison, Bonsoirs (lue) ; animaux, Sundays for Dogs (lue, récap), Japhy (non ouverte) ; mode, Everstride (K), Sézane (non ouverte) ; gadget, Ekster (lue) ; consommable, Waterdrop (K) ; cadeau, Cabaïa (lue). Lire la fiche ET la page d'un concurrent actif depuis longtemps avant d'imiter un titre (jamais le recopier).

## 2. Regard d'ancien : pourquoi Google ne convertit pas
Dans cet ordre :
1. **Pas de demande** : aucune requête pour ce produit. Shopping vend ce que les gens cherchent déjà ; un produit de nouveauté sans requête ne se rattrape pas par un meilleur titre.
2. **Économie** : CPC plafond sous la moitié du repère du marché (règle du skill) ou CPA maximal sous le meilleur CPA plausible : on ne paie pas.
3. **Flux** : produit refusé ou en attente, prix ou délai différents de la page, catégorie fausse, titre sans mot du client : aucune impression.
4. **Page** : clics sans ajout au panier = la fiche ne dit pas ce que le titre promet ; délai de 5 à 15 jours face à des voisins livrés en 2 à 3 jours (qualité du magasin, VÉRIFIÉ aide 14261098).
5. **Mesure** : conversion mal comptée ou valeur gonflée : on pilote à l'aveugle.
Une campagne qui ne convertit pas avec 1 vrai : on l'arrête et on le dit, on n'ajoute pas de budget.

## 3. Contre-exemple daté : une boutique réelle qui n'a pas converti (détail dans `exemples/`), jamais un modèle
Ce qui ne marche pas : produit de nouveauté dont la requête était à prouver ; panier trop bas pour payer un clic Shopping ; livraison lente face aux voisins ; boutique non ouverte avec des écarts BLOQUANT ; catégorie à deux choix possibles (vêtement de sport ou déguisement). Le bon verdict du livrable (« pas de Shopping payant ») est celui d'un contrôle honnête, pas la preuve que le produit se vendra.
