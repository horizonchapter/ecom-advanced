# Gabarits de sortie remplis (formes courtes, produits inventés)

Version 0.20.0 (2026-11-29). Chaque gabarit est montré REMPLI avec un exemple court ; les produits sont inventés (un exemple montre une forme, jamais un modèle de contenu). Exemples longs : `exemples/ETUDE-CIBLE-2026-11-28-fictif.md` (France) et `exemples/ETUDE-CIBLE-2026-11-29-fictif-us.md` (États-Unis, anglais, EXPRESS), tous deux contrôlés à 0 par les scripts.

## 1. Ligne du fichier d'avis
`[A017] source | note/5 | date | fiabilité | texte copié tel quel`
Exemples : `[A004] amazon.com #4 | 3/5 | 2026-10-09 | fiable | holds a lot but the handle stitching came loose after a month` ; `[A013] formulaire #212 | INCONNUE | 2026-11-02 | fiable | I almost did not buy because...` ; `[C001] TikTok pub concurrente id 0007, 52 j'aime | INCONNUE | 2026-11-24 | fiable | does it slide when you turn tho`.

## 2. Ligne du tableau codage
`| catégorie | scène | « verbatim exact » [id] | conscience | note |`
Exemple : `| OBJECTION PRODUIT | odeur de plastique | « strong plastic smell, my whole car stunk for days » [A015] | N/A | groupe=odeur |`
Notes possibles : `plainte`, `général`, `groupe=<nom>`, `valeur=réachat|lot|unité`, `réponse au formulaire`. Une idée = une ligne ; un avis à deux idées = deux lignes.

## 3. Groupes du BLOQUANT (en tête, avant le codage)
`<groupe> (mesure : <test filmé ou relevé> ; entre : <règle d'entrée>)`
Exemple : `finition (mesure : levage de 15 lb x 20 fois, filmé ; entre : sangle, couture, poignée qui lâche)`. Puis, après le codage et recopiés du script : `finition 3/13 négatifs fiables · 3/14 tous négatifs · 3/32 tous avis : non bloquant fragile`.

## 4. Ligne d'objection (section 5)
`| objection | famille 1-7 | *scène* n/N, dont k fiables | « verbatim » [id] | réponse | preuve | où | statut de la preuve |`
Exemple : `| Prix | 4, le bon prix | *prix* 1/32, dont 1 fiables | « 35 bucks for a fabric box seemed like a lot » [A014] | durée d'usage | comparatif | sous le prix | à produire |`

## 5. Ligne d'angle (section 12)
Colonnes : rôle, statut, raison d'acheter, désir, avatar, conscience, offre visée, verbatim, n/N, taille du public, preuve, filtres ratés. Statut FONDÉ seulement avec 5 avis fiables ; sinon À TESTER. Exemple court : `FROID | À TESTER | Courses debout dans un virage | ne plus ramasser les œufs | conducteur de SUV | froide INCONNU | INCONNU | « finally my groceries stay upright » [A003] | 1/32 | INCONNU | test filmé | 6 non vérifié`.

## 6. Rendu de 30 minutes (étude express, une page)
```
Étude express, <produit>, <marché>, <date>, ecom-etude-cible 0.20.0
Base : <BASE SUFFISANTE | BASE FAIBLE> (<n> avis entiers fiables, <m> négatifs) ; biais : <sites qui dominent>
Verdict : <une phrase : on creuse / on ne creuse pas / à mesurer d'abord>
3 scènes les plus comptées : 1) <scène> n/N 2) <scène> n/N 3) <scène> n/N
BLOQUANT : <groupe, trois chiffres, verdict du script> ou « aucun mesurable (moins de 10 négatifs) »
Peur à lever avant achat : <verbatim + id>
À produire : <preuve, test filmé, question du formulaire>
Manque : <3 choses> ; gestes du propriétaire : <liste>
```
Exemple rempli (trois lignes) : `Verdict : à mesurer d'abord, la glisse passe le seuil. 3 scènes : glisse 7/32, odeur 3/32, couture 3/32. BLOQUANT : glisse 5/13 · 5/14 · 6/32, BLOQUANT.`

## 7. Formulaire après achat (3 questions, à adapter à la langue du marché)
« Pourquoi as-tu acheté ? » / « Qu'avais-tu essayé avant ? » / « Qu'est-ce qui a failli t'empêcher d'acheter ? ». En anglais : « Why did you buy this? » / « What had you tried before? » / « What almost stopped you from buying? ». Livré prêt, rien installé ; le propriétaire le met en place.
