# Trésorerie : le piège n°1 des débutants

À charger pour « j'ai plus de cash pour la pub », « combien de semaines de pub mon compte couvre », « mon argent est bloqué », un plan de pub (couverture de trésorerie seulement : le MONTANT du budget pub se décide dans ecom-ads), une hausse de budget, un blocage de fonds, un compte qui casse. Rédigé le 2026-11-28, complété le 2026-11-28 (recherches H, I, J).

## 1. Le mécanisme du décalage
- La pub est débitée au fil de la dépense ; les ventes arrivent sur le compte plusieurs jours plus tard ; le fournisseur se paie à chaque commande, avant l'encaissement. Une boutique qui vend avance donc toujours de l'argent.
- Versements Shopify : environ 3 jours ouvrés en France pour un compte normal, 5 à 20 jours pour un compte jugé risqué. ESTIMÉ (aide Shopify citée par un récap de formation, lu par la recherche F le 28/11/2026 : source tertiaire, page Shopify à ouvrir). Revérifier le 2027-05-28.
- Réserves : un compte neuf ou un pic de ventes peut voir une partie des encaissements retenue des semaines ou des mois. ESTIMÉ (annoncé par une formation ; durée variable selon le prestataire).
- Facturation mensuelle Meta imposée à une partie des annonceurs depuis le 01/04/2026 ; les petits annonceurs ne seraient pas concernés. ESTIMÉ (Payments Dive, 10/03/2026, cité par un récap : source tertiaire). Une facture à 30 jours n'est pas moins chère : c'est une dette.
- Limite de dépense d'un compte pub neuf : elle monte avec l'historique (ESTIMÉ). Un plan de lancement ne peut pas supposer un gros budget le premier jour.
- Délai réel entre la pub payée et l'argent disponible : environ 7 jours annoncés par un opérateur (ESTIMÉ, annoncé par une formation vidéo, 28/11/2026), donc plus long que le seul versement Shopify. Plus de 7 jours d'écart mesuré = risque à écrire dans le tableau de la semaine (ESTIMÉ, repère de formation).
- Compte de paiement neuf (Shopify Payments, PayPal) de moins de 3 à 6 mois : un pic de ventes déclenche plus souvent une réserve ou un blocage (ESTIMÉ, annoncé par une formation). Un pic sur un compte neuf = alerte, pas fête : montée de budget lente et suivi de colis transmis au prestataire.
- **PayPal activé = numéros de suivi synchronisés** (appli ou réglage qui pousse chaque numéro de Shopify vers PayPal) AVANT la première pub : sans suivi, PayPal multiplie les vérifications, les litiges et les retenues partielles (environ 20 % des fonds pendant plusieurs jours, annoncé par un formateur, ESTIMÉ). Une retenue au moment de la montée de budget coupe la trésorerie juste quand elle sert. Réglage fait par le propriétaire ; une appli payante suit `outils-couts.md`.

## 2. Règles de décision
1. **Somme maximale engagée** = pub prévue sur la période + commandes fournisseur payées avant encaissement + provision remboursements. Elle ne dépasse jamais le plafond écrit (DECISIONS.md) ni l'argent réellement disponible.
2. **Avance de pub** : garder en compte 1 à 2 semaines de budget pub d'avance, plus pour monter (ESTIMÉ, repère de formation). Sous 1 semaine d'engagements couverte : on baisse la pub avant le prochain débit.
3. **Cash à sec** (disponible nul ou négatif, ou débit pub refusé) : couper TOUTE la pub le jour même. On garde les e-mails, le SAV et l'organique, qui ne coûtent pas de cash. On ne rallume qu'après encaissement réel.
4. **Fonds bloqués par le prestataire** : aucune nouvelle dépense tant que le blocage dure ; répondre vite et complètement aux demandes du prestataire (Le propriétaire) ; jamais ouvrir un autre compte de paiement ou une autre société pour contourner (`pratiques-refusees.md`).
5. **Réinvestir** : tant qu'aucun produit n'est stable, les profits retournent dans les tests ; se payer ensuite une part fixe (30 à 50 % cités, ESTIMÉ). C'est un choix du propriétaire, pas de l'agent.
6. **Cotisations** : provisionner chaque mois la part URSSAF du CA encaissé ; l'argent des cotisations n'est pas du budget pub.
7. **Payer la pub à crédit** (carte à débit différé, facturation mensuelle) ne fait pas gagner d'argent : on le compte comme déjà dépensé.
8. **Chaque palier de budget creuse le cash avant de le remplir** : avant de monter, avoir en compte au moins 7 jours du nouveau budget pub plus 7 jours d'achats fournisseur (ESTIMÉ, repère de formation ; compatible avec la règle 2, qui reste le minimum).
9. **Repères de trésorerie des formations** : 2 000 € pour un lancement Meta « sérieux », 5 000 € ailleurs, 15 000 € comme seuil pour viser les grands marchés ; une même source juge à la fois « 500 € = erreur n°1 » et demande 500 € pour 7 jours de lancement (ESTIMÉ, annoncés, contradictoires). Conflit tranché le 28/11/2026 : ces montants sont PRÉSENTÉS à côté du plafond écrit du propriétaire, jamais imposés ni utilisés pour pousser une dépense ; le plafond de DECISIONS.md fait foi (règle commune 5). Ce qu'ils disent de vrai : sous ces montants, un test apprend des accroches et des clics, il ne valide pas un produit (SKILL §1, règle 8). Même règle pour le budget de test d'un formateur (50 € par jour pendant 4 jours, soit 200 €, préféré à 100 € par jour, vidéo de décembre 2025, ESTIMÉ ; `economie-unitaire.md` §9) : chiffré à côté du plafond, jamais imposé.
10. **Perte d'un test ≠ dépense** : la trésorerie perd pub TTC - CM2 encaissé des ventes du test ; c'est ce montant qui sort de la réserve, pas la dépense brute (`economie-unitaire.md` §9).

## 3. Ce que la base écrit dans le P&L
- Disponible, bloqué chez le prestataire, engagements des 14 prochains jours (pub + fournisseur), couverture en semaines.
- `scripts/pnl.py` (bloc `tresorerie`) calcule la couverture, pub comptée TVA comprise (`tva_pub_pct`), et sort l'alerte « CASH À SEC » ou « moins d'une semaine ».
- La part URSSAF du mois (taux x CA net) et la prochaine échéance (`statut-fiscal-fr.md` §8) sont sorties du disponible avant de calculer la couverture.

## 4. Cas limites
- Pic de ventes en décembre : plus de commandes = plus d'avance fournisseur et plus de risque de réserve ; le cash baisse quand les ventes montent.
- Remboursements groupés après un retard de livraison : ils sortent tous en même temps ; provisionner avant d'annoncer une date de Noël.
- Chargeback : le montant est retiré tout de suite, avec des frais, même si le litige est gagné plus tard.
- Réclamation PayPal : le vendeur a 10 jours pour répondre, sinon elle se clôt en faveur de l'acheteur avec remboursement complet (ESTIMÉ, aide PayPal France en résultats de recherche, 28/11/2026). Un litige ignoré est du cash perdu : réponse préparée par ecom-retention, envoyée par le propriétaire.

## 5. Plan de crise (quand quelque chose casse)
Quatre temps, toujours dans cet ordre (idée reprise d'une formation, ESTIMÉ, reformulée) :
1. **Arrêter la perte** le jour même : couper la pub concernée (toute la pub si le cash est en cause), suspendre la vente si le produit ou le délai est en cause.
2. **Trouver la cause** par les chiffres et les messages reçus (refus de pub, e-mail du prestataire, tickets SAV, avis), écrite en une phrase.
3. **Corriger la cause** (page, promesse, délai affiché, fournisseur, réponse complète au prestataire).
4. **Relancer seulement après** la correction et la réponse officielle, à budget réduit.
Cas typiques et où regarder : compte pub ou Business Manager bloqué (ecom-ads, recours officiel) ; paiement bloqué ou fonds retenus (§2 règle 4) ; agent ou fournisseur défaillant, délais qui explosent (e-mail proactif aux clients, délai affiché corrigé, ecom-retention) ; remboursements au-dessus de 8 % ou note sous 3,5 (`pnl-tableau-de-bord.md` §3) ; cash à sec (§2 règle 3) ; concurrent qui copie la boutique (ecom-marque).
Sorties refusées dans tous les cas : nouveau compte, nouveau Business Manager, page de secours, nouvelle société ou nouveau prestataire pour contourner (`pratiques-refusees.md` §4).
