# PNL-2027-01 (PRÉVISIONNEL, exemple FICTIF) : boutique « Lueur », lampe de chevet, janvier avec 200 € de pub

Modèle de FORME du mode business d'expert-ecom (ordre des blocs, colonnes, étiquettes, questions, décision). Boutique, fichiers et chiffres de boutique inventés ; seules les règles (cotisations, droits, frais de paiement) sont réelles et datées. Aucun chiffre de ce fichier ne se reprend dans un vrai P&L : tout se recalcule depuis les fichiers du jour. Calculs : `python scripts/pnl.py exemples/entree-pnl-fictif-lampe-2027-01.json --commandes=N --pub-cpa-max --pire-cas-tva`, N = 7, 11 puis 40 ; lecture HT du plafond : même entrée avec `pub` à 200, N = 9.

- **Étape** : 10 Pilotage (prévisionnel) ; skill : expert-ecom.
- **Lu ce jour** : STATE.md, DECISIONS.md (15/11/2026), OFFRE.md (12/11/2026), MON-ENTREPRISE.md, rapport des ventes d'octobre et novembre (tous fictifs).
- **Manque** : rien.
- **Bloque l'ouverture** : rien (boutique ouverte le 06/10/2026).
- **Prêt, à poser** : rien.
- **À trancher** : TVA du flux d'import (SIE), plafond HT ou TTC (propriétaire), qui paie les droits (fournisseur).

**Verdict : avec 200 € TTC de pub, janvier vend environ 7 lampes au cas central et perd environ 27 € (FRAGILE) ; les 40 voulues supposent un CPA de 4 €, IRRÉALISTE.**

## 1. Entrées (fichier `entree-pnl-fictif-lampe-2027-01.json`)
| Poste | Par commande | Étiquette et source |
|---|---|---|
| Prix de vente | 59,90 € | VÉRIFIÉ (DECISIONS fictif du 15/11/2026, qui remplace 54,90 € du 02/11/2026 : le dernier daté fait foi) |
| Remise, port facturé | 0 € | VÉRIFIÉ (OFFRE fictif §6 et §7) |
| Achat, TVA incluse | 9,00 € | VÉRIFIÉ (devis fictif du 05/11/2026, TVA lue sur 14 factures) |
| Transport | 4,50 € | VÉRIFIÉ (moyenne de 14 envois réels fictifs) |
| Droit 3 € + frais 2 € | 5,00 € | montant VÉRIFIÉ (douane.gouv.fr, 28/11/2026) ; payé par le vendeur = HYPOTHÈSE pire cas |
| Frais de paiement | 1,15 € | VÉRIFIÉ (1,5 % + 0,25 €, cartes EEE, Shopify Payments Basic, shopify.com/fr/pricing, 28/11/2026 ; part PayPal 0 % lue sur le rapport des paiements fictif, sinon pondération de `economie-unitaire.md` §1 point 7) |
| Provision retours et litiges | 3,00 € | HYPOTHÈSE 5 % (14 commandes : trop peu pour un taux réel) |
| Cotisations | 12,3 % du CA net | VÉRIFIÉ pour 2026 ; à revérifier le 01/01/2027 avant usage en janvier |
| Pub | 166,67 € HT, 200 € TTC | HYPOTHÈSE : plafond « 200 € » lu comme sortie de caisse (voir §3) |
| Shopify Basic | 36 € | ESTIMÉ (facture fictive d'octobre, TTC) |
| CPA plausible HT | 14,88 / 22,14 / 52,08 € | ESTIMÉ : chiffres réels fictifs de 6 semaines (1 100 sessions payées, CPM 8,50 €, CTR 1,6 %, conversion 2,4 %), qui remplacent les plages de départ |

## 2. Scénario central : 7 lampes (166,67 € HT / CPA central de 22,14 €)
| Ligne | Plan | Au CPA maximal | Pire cas TVA 20 % sur la vente |
|---|---|---|---|
| CA encaissé | 419,30 € | 419,30 € | 419,30 € |
| TVA du flux d'import | à trancher (SIE), non chiffrée | à trancher (SIE) | 69,88 € |
| Coûts variables | 158,55 € | 158,55 € | 158,55 € |
| Cotisations | 51,57 € | 51,57 € | 42,98 € |
| Marge avant marketing (CM2) | 209,18 € | 209,18 € | 147,89 € |
| Pub TVA comprise | 200,00 € | 209,18 € | 200,00 € |
| Frais fixes | 36,00 € | 36,00 € | 36,00 € |
| **Bénéfice net réel** | **- 26,83 €** | **- 36,00 €** | **- 88,12 €** |
| MER prévu / MER d'équilibre | 2,10 / 2,00 | 2,00 / 2,00 | 2,10 / 2,84 |
Verdict du script : FRAGILE et PERD au cas central (4 entrées en HYPOTHÈSE, 3 cases à trancher). CPA maximal 24,90 € HT, à peine au-dessus du central (22,14 €) : la pub ne paie pas l'abonnement à ce volume. Pas de colonne ACRE : non demandée.

## 3. Les autres lignes
| Scénario | Commandes | CPA HT supposé | Bénéfice net (plan) | Pire cas TVA | Verdict du script |
|---|---|---|---|---|---|
| Meilleur cas plausible | 11 | 15,15 € | + 92,70 € | - 3,61 € | FRAGILE |
| Plafond lu en HT (240 € TTC sortis) | 9 | 22,22 € | - 7,06 € | - 85,86 € | FRAGILE, dépasse le plafond si TTC |
| Souhait du propriétaire | 40 | 4,17 € | + 959,29 € | + 609,07 € | IRRÉALISTE |
Les 40 lampes ne sont pas un objectif : elles supposent un CPA 3,6 fois sous le meilleur cas plausible.
Sensibilités (calcul du même script) : fournisseur qui absorbe les 5 € par colis = + 35 € au cas central (bénéfice d'environ + 8 €) ; 20 % de cartes hors EEE ou Amex (2,7 % + 0,25 €) = environ - 1 € sur le mois, négligeable.

## 4. Dates qui comptent
- Saint-Valentin : date limite de commande au **29/01/2027** (13/02 moins 11 jours ouvrés : 1 de traitement, 8 de transport MESURÉ sur 14 envois, 2 de marge). La page affiche cette date, jamais plus tard.
- Cotisations et seuils de 2027 : relus le 01/01/2027 (`references/regles-datees.md`) avant de figer ce P&L.

## 5. À trancher (questions prêtes, le propriétaire les envoie)
1. Propriétaire : « Le plafond de 200 € de pub par mois, c'est ce qui sort du compte (TVA comprise) ou le montant affiché par Meta (hors TVA) ? »
2. SIE : relance de la question du 10/11/2026 sur la TVA du flux d'import (`references/statut-fiscal-fr.md` §4).
3. Fournisseur : « Le droit de 3 € et les frais de 2 € par colis sont-ils inclus dans votre prix ? »

## 6. Une décision pour janvier
Garder 200 € TTC, tout sur le créa qui a le meilleur CPA des 6 semaines, et ne pas monter le budget tant que le CPA réel HT reste au-dessus de 21,10 € (seuil où le mois couvre pub et abonnement : 166,67 / 21,10 x 29,88 € = 236 €). Ce qui change la décision : la réponse du fournisseur sur les 5 € (le central passe positif) ou la réponse du SIE (le pire cas TVA rend tout le mois négatif).
