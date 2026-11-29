# Exemple FICTIF : offre d'un consommable (soin capillaire en pot, forfaits 1, 2 et 4), 2026-11-28

Cas inventé pour montrer la FORME d'une lecture d'offre et un verdict d'ancien. Aucune valeur n'est un fait : entrée `exemples/paliers-fictif-consommable-2026-11-28.json`, sortie de `python scripts/offre.py exemples/paliers-fictif-consommable-2026-11-28.json --pire-cas-tva`. Jamais un modèle de prix : un autre produit a d'autres coûts.

**Verdict : le forfait de 2 pots est la carte à présélectionner, mais l'offre ne tient en pub froide que de justesse ; elle bascule dès que la TVA du flux est due ou que l'achat monte de 10 %.**
**Raison chiffrée : 2 pots = CM2 22,47 € et CPA maximal HT 18,73 € contre un meilleur CPA plausible de 18,67 € (marge de 0,06 €) ; au pire cas de TVA, CPA maximal 12,40 €, pub froide perdante.**

## Lecture
- 1 pot (29 €) : CPA maximal HT 10,00 €, sous le meilleur cas : froid perdant, il sert de repère de prix et de porte d'entrée, jamais de présélection.
- 2 pots (52 €, présélectionné) : unique palier ordinaire au-dessus du meilleur cas ; passe sous lui si achat et transport montent de 10 %. Verdict sensible à plus ou moins 0,5 point de conversion : l'OFFRE.md écrit les deux verdicts en tête.
- 4 pots (96 €, non ordinaire) : le plus profitable par commande (CM2 47,51 €) mais aucune taille d'achat comptée : jamais présélectionné ; proposé seulement après un premier achat.
- Livraison offerte dès 49 € : le panier qui l'atteint juste est le forfait de 2, bon : le seuil mène au palier présélectionné.

## Ce qu'un ancien ajoute
1. **Le réachat n'est pas compté.** Un soin dure 6 à 8 semaines (HYPOTHÈSE fictive) : la valeur réelle est le deuxième achat. Il se mesure par cohorte après 30 clients (`juge-rpv.md` § 2 bis, CM3), jamais par hypothèse dans la présélection.
2. **Le test se joue sur deux conversions** (2,0 % : froid perdant ; 3,0 % : 2 pots passe) : CPM, CTR et CPC réels après 50 clics, conversion seulement après 10 à 20 achats.
3. **Abonnement** : pas au lancement ; proposé après des réachats réels mesurés, résiliable aussi simplement que souscrit (`apres-paiement.md`).
4. **Décision** : organique d'abord, pub chaude (visiteurs et acheteurs) ensuite ; pub froide seulement si la TVA du flux est tranchée non due. Geste du propriétaire : trancher la TVA (`expert-ecom/references/statut-fiscal-fr.md` § 4).
