# Performance Max avec un petit budget : le pas à pas

Version 0.8.0, rédigé le 2026-11-29. À charger dès que « PMax » est dit ET que le budget écrit est petit (quelques centaines d'unités de la devise). Complète `performance-max.md` (seuils de passage, structure, lecture). Ce que Google dit, VÉRIFIÉ le 2026-11-29 sur support.google.com/google-ads/answer/11546049 : aucune règle ne lie la taille du budget au CPA ou au ROAS cible ; regrouper en peu de campagnes ; séparer seulement pour un autre pays, une autre langue ou un autre budget ou ROAS ; un ROAS cible se choisit selon la marge réelle. Tout ce qui suit sur la taille du budget est donc une méthode d'opérateur : HYPOTHÈSE de méthode. Les écrans changent : chemin d'écran ESTIMÉ, lu dans l'interface du jour. Revérifier le 2027-05-29.

## 1. Le calcul qui décide AVANT de créer la campagne (5 minutes)
Entrées (toutes lues dans les fichiers de la boutique, jamais un exemple) : CPA maximal HT de l'offre que l'annonce montre ; conversion attendue du clic ; reste du plafond après les autres canaux ; CPC plafond (`google-ads-petit-compte.md` §3).
1. Clics par jour = budget quotidien / CPC plafond.
2. Conversions par jour = clics par jour x conversion attendue.
3. Conversions sur 14 jours = conversions par jour x 14. **Moins de 10 : PMax non lancée** (HYPOTHÈSE de méthode : en dessous, les 15 conversions sur 30 jours de Google ne sont pas atteintes et l'algorithme n'apprend rien).
4. Durée possible = reste du plafond / budget quotidien. **Moins de 42 jours : PMax non lancée** (six semaines de diffusion avant tout jugement, VÉRIFIÉ, `performance-max.md` §5).
Exemple FICTIF (HYPOTHÈSE) : CPA maximal 25,66, conversion 1,2 %, CPC plafond 0,31, budget de 11 par jour : 35 clics, 0,43 conversion par jour, 6 conversions en 14 jours (moins de 10). Pour 10 conversions en 14 jours il faut environ 18,4 par jour, soit 258 sur 14 jours et 773 sur 42 jours ; avec un plafond de 150, la durée possible à 18,4 par jour est de 8 jours : PMax non lancée. Verdict écrit : « marche de Shopping standard ou fiches gratuites ; PMax quand le plafond couvre 42 jours à 18,4 par jour ».
Si le résultat est « non lancée » : la fiche le dit en une ligne avec les deux nombres, propose la marche inférieure (`google-ads-petit-compte.md` §2) et fixe la date de revue ; elle ne propose pas de « petite PMax pour voir ».

## 2. Si les deux seuils passent : la mise en place (gestes du propriétaire, avec ce qu'il voit)
1. **Prérequis** : Merchant Center relié, flux sans BLOQUANT, mesure contrôlée par commande test, Search marque déjà en place ou décidée (`google-ads-petit-compte.md` §1).
2. **Création** (chemin ESTIMÉ) : Campagnes > Nouvelle campagne > objectif Ventes > type Performance Max > source de flux Merchant Center du pays ; voir : la campagne liste les produits du flux.
3. **Enchère de départ** : maximiser la valeur de conversion SANS ROAS cible ; ajouter le ROAS cible seulement après 15 conversions sur 30 jours (seuil de Google, VÉRIFIÉ 6268637, `performance-max.md` §1), à la valeur du ROAS d'équilibre de l'offre de référence (`mesure-google.md` §4).
4. **Budget** : le budget quotidien du calcul du §1, jamais plus ; date de fin saisie (jour 42) ; aucun changement de plus de 20 % d'un coup pendant l'apprentissage (repère d'opérateur de blogs : un changement important relance l'apprentissage, ESTIMÉ : lu dans des guides tiers le 2026-11-29, non confirmé par Google).
5. **Pays et langue** : un seul (`flux-multi-pays.md`) ; localisation « présence » (personnes dans le pays) plutôt que « intérêt » pour ne pas diffuser hors pays livrés.
6. **Éléments** : une vraie vidéo verticale et une horizontale (ecom-ads), 3 titres, 2 descriptions sans promesse non prouvée, images de l'échantillon réel ; pas de « flux seul » sur un petit compte (`performance-max.md` §3).
7. **Exclusion de marque et URL finale** : liste de marques exclue de la PMax, Search marque à part ; pages qui ne vendent pas (blog, contact, CGV) exclues de l'extension d'URL finale (`performance-max.md` §4).
8. **Contrôle de lancement** : une capture de la campagne (budget, date de fin, pays, enchère), le texte exact des éléments et l'heure.

## 3. Le calendrier de lecture (aucune décision avant le jour 42, sauf alerte)
| Jour | Geste | Ce qu'on lit | Décision permise |
|---|---|---|---|
| 0 | lancement, capture | budget, pays, date de fin | aucune |
| 1 à 3 | ne rien modifier | produits refusés, dépense du jour (jamais plus de 2 fois le budget quotidien) | corriger un refus de flux, jamais l'enchère |
| 7 | rapport des termes de recherche | part des conversions sur requêtes de marque, requêtes absurdes | ajouter un négatif ; couper si requêtes absurdes ou mesure cassée |
| 14 | lecture des conversions | nombre de conversions, coût par conversion | aucune (apprentissage) ; noter l'écart avec le CPA maximal |
| 28 | lecture du ROAS et de la marque | ROAS hors marque, nombre de nouveaux clients | ajouter le ROAS cible si 15 conversions ; sinon rien |
| 42 | jugement | ROAS, MER du mois, nouveaux clients, dépense totale contre plafond | CONTINUER, PIVOTER (flux, titres) ou ARRÊTER, écrit dans le livrable |
Alerte (coupe immédiate, même avant le jour 42) : dépense sur des requêtes sans rapport, valeur de conversion fausse (mesure cassée), produit refusé en cours d'examen, ou suspension : les trois premiers se règlent avant de relancer, le dernier relève de `refus-suspensions.md`.

## 4. Lire sans se mentir (cas qui font croire à tort que ça marche)
- ROAS de 6 lu sur 14 jours avec 3 conversions : 3 conversions ne prouvent rien ; écrire « n = 3, INCONNU ».
- ROAS bon et part de marque de 70 % : la PMax récolte la marque, pas de nouveaux clients ; la lecture honnête sépare marque et hors marque.
- Conversion « ajout au panier » comptée comme vente : la valeur de conversion doit être l'achat avec la valeur payée (`mesure-google.md`).
- ROAS correct mais remboursements du mois suivant : relire le MER à J+45 avec les retours.

## 5. Quand arrêter, quand passer au palier suivant
- ARRÊT : jour 42 atteint avec moins de 15 conversions ou un ROAS d'équilibre jamais approché : la marche inférieure reprend ; la fiche écrit le coût total (dépense, conversions) et pourquoi (flux, prix, page, délai).
- PALIER SUIVANT : au moins 50 achats et 7 jours rentables d'affilée (seuil prudent d'agence, `performance-max.md` §1) : budget relevé de 20 % maximum par semaine ; deuxième pays seulement après (`flux-multi-pays.md` §1).
- Avant tout relèvement : le plafond du propriétaire est relu ; au-delà, « dépasse le plafond, accord du propriétaire requis ».
