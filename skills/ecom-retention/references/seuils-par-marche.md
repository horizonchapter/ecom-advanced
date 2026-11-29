Version 0.7.0, 2026-11-29. Tableau unique « quel chiffre, quel seuil, quel marché, que faire » pour la mesure du lundi (geste 8 du SKILL). Les seuils d'un tiers (Google, Visa, Mastercard) sont repris de `delivrabilite.md` et `sav-retours-litiges.md` §5 (lus le 28/11/2026) ; les seuils maison sont des HYPOTHÈSES d'opérateur, chacun avec son remplaçant (`mesure-suivi.md` §5). Aucun seuil ne se juge sous son plancher de volume (`mesure-suivi.md` §2) : « VOLUME INSUFFISANT ».

## 1. Courrier électronique (valable pour toute liste, quel que soit le pays du client)
| Mesure | Vert | Alerte | Arrêt | Étiquette | Que faire |
|---|---|---|---|---|---|
| Plaintes (spam), Gmail Postmaster | sous 0,1 % | 0,1 à 0,3 % | 0,3 % et plus | VÉRIFIÉ (aide Google 81126, 28/11/2026) | alerte : réduire les envois aux non-cliqueurs, revoir la collecte ; arrêt : stopper les campagnes, garder les transactionnels |
| Désinscriptions par envoi | sous 0,3 % | 0,3 à 0,5 % | au-dessus de 0,5 % deux envois de suite | ESTIMÉ (repère d'opérateurs) | revoir fréquence et segment |
| Rebonds durs | sous 2 % (HYPOTHÈSE) | 10 par 1 000 envois | 20 par 1 000 | HYPOTHÈSE | nettoyer la liste, vérifier la collecte |
| Paiement abandonné : 0 commande | | après 100 destinataires | | HYPOTHÈSE | panne probable : lien, déclencheur, spam (`mesure-suivi.md` §1) |
Ces seuils valent pour tous les marchés ; les fournisseurs de messagerie les appliquent sur la réception, pas sur le pays de la boutique.

## 2. Litiges de carte (le réseau suit le prestataire de paiement, pas la boutique)
| Mesure | Seuil | Zone | Étiquette | Que faire |
|---|---|---|---|---|
| Visa, marchand « excessif » (ratio fraudes + contestations / transactions) | 1,5 % et au moins 1 500 événements dans le mois, depuis le 01/04/2026 | Europe : VÉRIFIÉ (fiche Visa 2025, note de bas de page, 28/11/2026) ; États-Unis, Canada, Asie-Pacifique : ESTIMÉ (extraits de recherche du 29/11/2026 citant la même fiche, page non ouverte) ; autres zones : INCONNU | | une boutique neuve n'atteint pas 1 500 : c'est le prestataire qui sévit avant ; suivre nos seuils ci-dessous |
| Mastercard, marchand ECM / HECM | 100 à 299 contestations ET 1,5 à 2,99 % ; 300 et plus ET 3 % | selon `sav-retours-litiges.md` §5 | VÉRIFIÉ (help.shopify.com, 28/11/2026) | idem |
| Nos seuils (au-dessus de 3 contestations ET 100 transactions) | alerte 0,5 % ; pub froide gelée à 1 % | tous marchés | HYPOTHÈSE prudente | revue du délai, du suivi, du descripteur (`ecom-marque/references/pack-lancement.md` §2), du SAV |
| Délai pour contester | jusqu'à 120 jours après l'achat environ | tous (varie selon le motif) | ESTIMÉ | produit saisonnier : juger sur la cohorte |
| Frais par contestation | 15 € (Shopify Payments, UE) ; autre devise et autre prestataire : lire sa page | | VÉRIFIÉ pour le cas cité | l'ajouter au coût du litige |

## 3. SAV et retours (se mesurent à partir de 30 commandes livrées dans le mois)
| Mesure | Vert | Alerte | Que faire | Étiquette |
|---|---|---|---|---|
| Messages SAV / commandes | sous 5 % | 10 % et plus | cause : délai, page, produit ; `ecom-offre` et `ecom-page-produit` | ESTIMÉ (annoncé par un guide) |
| Réponse au premier message | sous 24 h ouvrées | au-delà de 48 h | 48 h sans réponse : le client écrit à sa banque (HYPOTHÈSE) | HYPOTHÈSE |
| Retours / commandes livrées | sous la provision du P&L | au-dessus | cause cherchée : promesse de la pub, taille, qualité, délai | `expert-ecom` pour la provision |
| « Où est mon colis » / commandes | sous 10 % (HYPOTHÈSE) | au-dessus | pire délai mesuré, suivi, e-mail A2 | HYPOTHÈSE |
Niches à retours naturellement hauts (mode et chaussures, cosmétique à teinte, produits à tailles) : lire `niches.md` ; ne jamais comparer une mode à un consommable.

## 4. Repères de revenu (jamais des cibles ; seulement pour repérer une panne)
Voir le tableau de `mesure-suivi.md` §1 : ils sont annoncés par des outils américains (Klaviyo) ou des études tous pays (Baymard) ; hors États-Unis, aucun repère par pays n'est VÉRIFIÉ au 29/11/2026 (INCONNU). Règle : la boutique se compare à elle-même mois après mois, après 30 jours d'ouverture. Un chiffre extérieur cité dit sa source, sa date, son pays (règle commune 6).

## 5. Seuils qui changent selon le marché (à lire dans le fichier du marché avant de juger)
| Question | Où lire |
|---|---|
| Délai de réponse légal au client et de remboursement | `marches.md` §9 (UE : 14 jours après la rétractation ; États-Unis : politique écrite et litiges par carte ; Australie : garanties non excluables) |
| Délai maximal de désabonnement | `marches.md` §2 |
| Heures d'envoi autorisées pour un SMS | `marches.md` §4 et `sms.md` §1 |
| Éligibilité à l'alerte de pré-contestation | `sav-retours-litiges.md` §5 (INCONNU au 28/11/2026) |
| Les 120 jours et la réserve sur les versements | `sav-retours-litiges.md` §4 et §5 |

## 6. Fiche de lundi (à coller en section 7 du RETENTION)
| Date | Envois | Plaintes | Désins. | Rebonds durs | Commandes e-mail (attribuées, fenêtre : N j) | Contestations (mois / cohorte) | Messages SAV / commandes | Décision |
Une ligne par semaine, une couleur par case (vert, alerte, arrêt, volume insuffisant), la décision écrite avec sa raison. Chaque fois qu'un seuil est HYPOTHÈSE, la ligne le dit ; à la première revue, le remplaçant du `mesure-suivi.md` §5 prend sa place.
