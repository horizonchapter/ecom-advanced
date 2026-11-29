# Peurs, objections et mise en confiance d'un acheteur allemand ou autrichien

Version 0.21.0, rédigé le 2026-11-29 (gabarit : `sources-avis-par-pays.md` § 5). Allemagne, Autriche, allemand. Charger pour les sections 4 et 5 d'une étude en allemand, à la place d'`objections-confiance-fr.md`. Revérifier le 2027-05-29.
En bref :
1. Une étude pour l'Allemagne et l'Autriche tant que les avis viennent des mêmes sources (amazon.de surtout) ; l'Autriche s'écrit en une ligne HYPOTHÈSE en section 0. Deux études dès que prix, sources ou objections divergent.
2. Peurs propres : boutique sans mentions légales complètes, paiement d'avance, retours payants, ton trop familier, livraison lente.
3. Mots composés : `compter.py --sous-chaine` (*Plastik* compte « Plastikgeruch »).

## 1. Faits de confiance (avec pays, source et étiquette)
| Fait | Source et statut | Ce que ça change dans l'étude |
|---|---|---|
| PayPal 28,5 % et achat sur facture 25,8 % du CA en ligne allemand 2024 | étude EHI via mobiflip.de, lue le 28/11/2026 : VÉRIFIÉ (source secondaire) | « Vorkasse » (paiement d'avance) seul = objection vendeur ; facture ou PayPal = réponse. Coût du paiement à saisir dans `porte2.py` (`mix_paiement`) |
| Mentions légales complètes (Impressum) attendues sur chaque page ; avertissements payants entre concurrents (Abmahnung) | savoir d'opérateur, `expert-ecom/references/marches-monde.md` § 8.2 : ESTIMÉ | une boutique sans Impressum est lue comme une arnaque avant tout argument produit |
| Labels de boutique lus : Trusted Shops, eKomi ; tests Stiftung Warentest pour les catégories testées | nom de départ d'opérateur (`sources-avis-par-pays.md` § 1) : ESTIMÉ | jamais un label affiché sans contrat réel (pratique refusée) ; un test Stiftung Warentest d'un concurrent fixe la barre de qualité |
| Retours gratuits attendus, livraison en 1 à 3 jours pour un stock local | savoir d'opérateur : ESTIMÉ | délai depuis l'Asie dit avant le paiement ; « Rücksendung kostenlos » ou coût du retour écrit |
| Autriche : même langue, même place de marché dominante, TVA 20 %, frais de pays Meta 5 % | `marches-monde.md` § 8 : ESTIMÉ et VÉRIFIÉ (source secondaire) | mêmes objections présumées ; prix TTC autrichien différent (20 % contre 19 %) |

## 2. Peurs propres au pays (en plus des 7 familles)
| Peur (HYPOTHÈSE de formulation) | Famille | Réponse qui rassure | Preuve à montrer | Piège |
|---|---|---|---|---|
| « Kein Impressum, wer steckt dahinter? » | vendeur | Impressum complet : nom, adresse, registre, numéro de TVA, contact | lien dans le pied de page | adresse ou registre inventés |
| « Nur Vorkasse? Nein danke. » | vendeur | PayPal, facture (Klarna, Rechnung) | logos au checkout | logo d'un moyen non activé |
| « Rücksendung auf eigene Kosten nach China? » | et si ça rate | adresse de retour dans l'UE ou coût écrit avant achat | politique de retour (Widerrufsbelehrung) | rétractation limitée sous 14 jours |
| « Riecht nach Plastik / billig verarbeitet » | crédible | matière et test filmés, mesure de l'échantillon | vidéo, photo du produit reçu | promesse de qualité non mesurée |
| « Lieferzeit 2 Wochen? » | vendeur | délai mesuré, date estimée | suivi DHL ou équivalent | délai affiché plus court que mesuré |

## 3. Ordre d'attaque (HYPOTHÈSE d'opérateur, à valider par les avis)
1. Identité légale visible (Impressum). 2. Moyens de paiement sans avance. 3. Retours et rétractation clairs. 4. Délai honnête. 5. Preuve produit sobre et chiffrée.

## 4. Ton et langue
Vouvoiement (Sie) par défaut en vente ; phrases précises, chiffres, matières et dimensions ; l'exagération et les points d'exclamation passent mal (HYPOTHÈSE d'opérateur). Autriche : vocabulaire parfois différent (Jänner, Paradeiser) ; le dire si les avis autrichiens le montrent.

## 5. Reste INCONNU
Part de PayPal en Autriche ; poids réel de Trusted Shops dans la décision ; taux de retour par catégorie ; effet du bouton de rétractation obligatoire depuis le 19/06/2026 sur la confiance.
