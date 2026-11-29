# Offre par type de produit : structure de paliers, preuves et ce qui casse

À charger pour construire ou diagnostiquer l'offre d'un type de produit qu'on connaît mal. Version 0.5.1, rédigé le 2026-11-28. Chaque ligne est une structure OBSERVÉE sur des pages réelles (captures 2024-2025 lues par la recherche K le 28/11/2026, ESTIMÉ : aucune conversion fournie) ou une règle d'opérateur ; un exemple montre un genre, jamais un modèle à copier. Prix, remises et durées sont toujours recalculés par `scripts/offre.py` pour le produit concerné.

## 1. Huit types
| Type | Structure d'offre observée | Ce qui y marche | Ce qui casse le plus souvent |
|---|---|---|---|
| Beauté et soin | listicle puis forfait ; Blissy (taie en soie), Luminance (poudre) | une raison par bénéfice, garantie en grand | barré jamais pratiqué, promesse minceur ou santé chiffrée (à REFUSER) |
| Maison | fiche avec lots x1, x2 présélectionné, x3 ; The Pillow Home (oreiller) | lot qui baisse le prix par unité, garantie, entretien | port d'un colis lourd non compté dans le seuil de livraison |
| Animaux | achat par amour, consommables ; aucune page lue | lot de recharges, taille suivante | santé animale non prouvée, réglementation UE |
| Mode et accessoires utiles | Everstride (chaussettes), Armadilo (sabots) : lot avec taille et couleur choisies par unité | mix and match : chaque unité du lot a sa variante | rupture d'une variante dans un lot (`garantie-livraison.md` § 2 bis), retours de taille |
| Gadget tech | PlantWave : « qu'est-ce que c'est » puis prix | un seul prix clair, garantie | copie en 6 semaines, SAV de durée de vie |
| Produit cher (plus de 100 €) | règle d'opérateur (ESTIMÉ) | paiement fractionné, garantie longue, livraison datée | prix d'entrée trop haut pour un trafic froid ; palier de 1 seul |
| Consommable qu'on rachète | ARMRA et Happy Mammoth : abonnement par défaut avec remise d'entrée, forfaits 1, 2 et 4 avec celui du milieu en avant | forfait du milieu, abonnement résiliable | abonnement imposé ou difficile à résilier ; remise d'entrée qui mange le CM2 (cas joué : `exemples/OFFRE-fictif-consommable-2026-11-28.md`) |
| Cadeau saisonnier | impulsion, lot « un pour chacun » | date limite affichée, emballage cadeau | date limite passée, fausse urgence |
Contre-exemple : une offre de cadeau drôle à panier bas, sans réachat, qui perd en pub froide à tous les paliers : un cas réel non publié ici.

**Formes par type, compléments** : client qui n'en possède jamais deux (harnais, lampe, appareil) : palier « composition » produit + complément (`achat_supplementaire` de `offre.py`) ou offre après paiement, jamais un lot de 2 forcé ; consommable : durée d'un contenant mesurée avant le prix, lot dimensionné en mois d'usage et jamais au-delà de la durée après ouverture ; produit de plus de 100 € : paiement en plusieurs fois et garantie lisibles avant toute remise, la remise abîme la valeur perçue (HYPOTHÈSE d'opérateur) ; cadeau saisonnier : date limite calculée et emballage cadeau en bonus plutôt qu'en remise. Régime du type : `expert-ecom/references/reglementation-par-type.md`.

## 2. Apports de la recherche K (ESTIMÉ, annoncés par des auteurs de formation)
1. **Ordre et présélection des lots** : trois formes vues, x1 x2 x3 croissants, ordre inversé (le plus gros d'abord), saut x1 x2 x4 dit « pack famille ». Notre règle reste la marge en euros par commande ; l'ordre inversé se teste comme VARIANTE (juge : profit par visiteur, `juge-rpv.md`).
2. **Mix and match** : un produit à taille ou couleur laisse choisir une variante par unité du lot.
3. **Upsell après paiement : deux recettes** : (a) même produit à forte remise quand l'avatar est mal connu ou que le produit se rachète ; (b) produit complémentaire qui résout un défaut du premier, plus fort mais exige de bien connaître le client. Un produit qui crée un problème appelle le produit suivant (exemple d'auteur : un gant d'application pour un autobronzant qui laisse des traces). Le prix affiché part du vrai prix pratiqué (L.112-1-1, VÉRIFIÉ : Légifrance, version du 01/06/2022, lue le 28/11/2026).
4. **Barre de progression du panier** : livraison offerte, puis cadeau, puis remise, dans cet ordre ; cadeau de la même catégorie douanière.
5. **Abonnement par défaut** des compléments observés : seulement après des réachats réels, résiliable simplement ; texte exact de la loi sur la résiliation : à relire avant usage (HYPOTHÈSE).
Refus : compteur de stock, « offre valable jusqu'à minuit » permanent, prix barré à environ le double sans historique, chiffre de clients à côté de 80 avis : `expert-ecom/references/pratiques-refusees.md`.
