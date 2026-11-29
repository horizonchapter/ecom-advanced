# Saisonnalité : courbe, fenêtres, date limite, plan hors saison

À charger pour un produit saisonnier, une date de lancement, « je fais quoi en été ». Rédigé le 2026-11-28. Le calendrier des fêtes et des occasions de pub est dans ecom-ads ; la date limite de commande d'une fête se calcule avec `expert-ecom/references/pnl-tableau-de-bord.md` §5 (script `pnl.py`, bloc `date_limite`).

## 1. Classer le produit (Google Trends, pays visé, 5 ans)
1. Lire la courbe des 2 ou 3 mots du client sur 5 ans.
2. Repérer le mois le plus haut (pic) et le plus bas (creux) de chaque année.
3. Classer (HYPOTHÈSE de seuils, à recalibrer) :
   - **toute l'année** : le creux reste au-dessus de la moitié du pic ;
   - **saison longue** : 4 mois ou plus au-dessus de la moitié du pic, ou deux pics dans l'année ;
   - **saison courte** : moins de 4 mois au-dessus de la moitié du pic.
4. Tendance : comparer les pics d'une année sur l'autre (monte, stable, baisse). Un pic qui baisse 3 ans de suite = mode qui passe.
Trends donne un indice relatif, pas des volumes : il classe, il ne chiffre pas une demande.

Même période, années passées (`veille-produit.md` §2 bis) : la courbe Trends dit QUAND, les dates de début et de fin des pubs de l'an passé disent QUI a payé à ce moment ; la bibliothèque Meta ne garde une pub UE qu'un an après sa dernière diffusion (DSA art. 39, VÉRIFIÉ le 28/11/2026).

## 2. Les fenêtres selon le type de saison (valable pour tout produit)
| Type | Fenêtres typiques | Date limite de commande | Piège propre au type |
|---|---|---|---|
| Hiver, sport de neige | pic en décembre, creux en juin : ESTIMÉ (outils tiers résumant Google Trends, extrait du 28/11/2026) ; vacances d'hiver par zone | début de la fenêtre moins pire délai | contrôle direct Google Trends, France, 3 mots du client |
| Cadeau de fête (Noël, Saint-Valentin, fête des mères et des pères, Halloween) | 2 à 4 semaines avant la date | date de la fête moins pire délai mesuré, traitement et marge | l'acheteur de cadeau achète tard : le délai affiché fait la vente ; offres : `ecom-offre/references/calendrier-offres.md` |
| Rentrée, été, piscine, jardin | pic 4 à 8 semaines avant l'usage | idem | une saison qui démarre tard décale tout |
| Toute l'année avec pics (beauté, animaux, maison) | deux pics, creux au-dessus de la moitié du pic | pas de date dure, mais un pic de rachat | la saison sert à placer les offres, pas à refuser |
| Consommable qu'on rachète | cycle d'usage (30, 60, 90 jours) | stock : cycle moins délai | le vrai calendrier est celui du réachat (`recurrence-mrr.md`) |
- Cadeau de fin d'année : date limite = 24/12 moins le pire délai mesuré, le traitement et une marge, calculée pour CHAQUE produit avec `expert-ecom/references/pnl-tableau-de-bord.md` §5 ; une date déjà passée se dit en tête.
- Départs en vacances par zone (hiver 2027) : zone C du 06/02 au 22/02, zone A du 13/02 au 01/03, zone B du 20/02 au 08/03/2027. ESTIMÉ (sites de calendrier, dont vacances-scolaires.com, ouverts ou lus en extrait le 28/11/2026 ; education.gouv.fr et onisep.fr refusent la lecture automatique ; franceinfo donne une zone A du 07/02 au 23/02 : sources qui se contredisent, donc ESTIMÉ tant que data.education.gouv.fr n'est pas ouvert). Avant une date limite qui engage de l'argent : ouvrir le calendrier officiel, geste du propriétaire si la page refuse l'agent. Une ligne par zone dans `pnl.py` (bloc `date_limite`).
- Contrôle pour tout produit saisonnier (30 min, gratuit, geste de l'agent) : bibliothèque Meta, pays visé, 3 mots du client, pubs diffusées pendant la saison passée (visibles jusqu'à un an après leur dernière diffusion) : annonceurs, mois de début, mois de fin ; puis Trends 5 ans. Résultat dans la fiche : la fenêtre choisie est-elle celle où les concurrents de l'an passé dépensaient ?
- Le 4e trimestre est le plus gros en volume mais la pub y coûte plus cher ; le 1er trimestre est moins cher, surtout sensible pour les gros annonceurs. ESTIMÉ (annoncé par des formations). Un guide d'agence (2024, données surtout américaines) fait chauffer l'audience de septembre au 20 novembre, quand les CPM sont encore bas, et déconseille de tester une nouveauté pendant la semaine du Black Friday (ESTIMÉ, annoncé) : un produit neuf lancé fin novembre paie les CPM les plus hauts de l'année (HYPOTHÈSE cohérente).
- Hémisphère sud : un produit d'hiver peut tourner en Australie pendant l'été européen (ESTIMÉ, avis d'auteur, vidéo de juin 2025) ; autre marché, autre porte 1, hors cap tant que la boutique 1 ne tourne pas seule.

## 3. Date de lancement utile (à rebours)
Date de mise en ligne au plus tard = début de la fenêtre - pire délai de livraison - délai d'échantillon (commande + réception + 5 jours de contrôle) - délai de mise en ligne (page, publication-sure (skill optionnel, si installé : https://github.com/horizonchapter/publication-sure), commande test). Si cette date est passée : la fenêtre est perdue pour la pub payée ; on le dit en tête, on garde l'organique et on prépare la fenêtre suivante. Aucun plan payé « spécial fête » à moins de 7 jours de la date limite (`expert-ecom/SKILL.md` §6).

## 4. Plan hors saison (obligatoire pour une saison courte)
Une des trois voies, écrite dans la fiche avec sa date de décision :
1. **Gamme qui tient l'année** : les mêmes clients, une autre occasion (ex. un accessoire de ski : randonnée l'été ; un gadget de fête : mariages, enterrements de vie, anniversaires), à vérifier par une porte 1 propre à cet usage.
2. **Saison de test assumée** : la saison sert à apprendre (accroches, page, SAV) ; la niche suivante se prépare pendant le creux (veille, portes 1 à 3), sans ouvrir de chantier avant que le propriétaire le décide (un seul projet).
3. **Réachat de saison** : nouvelles références pour les mêmes clients à la saison suivante (`recurrence-mrr.md`), avec la liste e-mail gardée (ecom-retention).
Idée notée, hors cap tant que la boutique 1 ne tourne pas seule : un produit d'hiver qui marche en France peut se vendre dans l'hémisphère sud pendant l'été européen (ESTIMÉ, avis d'auteur, vidéo de juin 2025) ; c'est un nouveau marché, avec sa propre porte 1, jamais une voie hors saison par défaut.
Le plan s'écrit en entier même si le propriétaire n'a pas encore choisi : « aucun plan n'est écrit » ne remplit pas la fiche. Contenu : la voie proposée et pourquoi en une ligne ; 3 à 5 gestes datés (ex. date de décision CONTINUER ou STOP avant la dernière date limite de la saison, bilan du test à la fin de la saison avec `expert-ecom/references/erreurs-debutant.md`, veille de 30 min par semaine pendant le creux sur les portes 1 à 3, liste e-mail gardée pour la saison suivante) ; coût en euros et en heures ; la voie de secours ; la ligne « décision du propriétaire, à écrire dans DECISIONS.md avant le lancement du test ».
Sans plan écrit, ou tant que le propriétaire ne l'a pas retenu, le red flag de saison (« vend quelques mois par an et rien n'est prévu pour les autres ») reste actif (`grille-produit.md` §3).

## 5. Erreurs fréquentes
- Lancer un produit d'hiver en décembre et conclure « ça ne marche pas » en février.
- Acheter du stock à la fin d'une saison courte : il dort 9 mois.
- Lire Trends sur un seul mot, ou dans le mauvais pays.
- Oublier que le délai Chine mange la fin de la fenêtre : une fenêtre de 4 semaines avec 2 semaines de livraison n'en laisse que 2 de vente.
