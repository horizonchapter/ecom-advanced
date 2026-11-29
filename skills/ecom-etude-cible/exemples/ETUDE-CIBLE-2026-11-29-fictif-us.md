# Étude de cible EXPRESS : organiseur de coffre pliable pour SUV, États-Unis (CAS FICTIF, avis en anglais)

Modèle de FORME d'une étude EXPRESS sur un marché anglophone : produit, avis, comptes et hooks sont inventés. Contrôles, tous deux à 0, lancés depuis le dossier du skill : `python scripts/verifier_verbatims.py exemples/ETUDE-CIBLE-2026-11-29-fictif-us.md exemples/avis-bruts-2026-11-29-fictif-us.md` puis `python scripts/compter.py` avec les deux mêmes fichiers. Les verbatims restent en anglais (jamais traduits) ; le texte de l'étude est dans la langue de l'agent. Sections 1, 2, 4, 8 à 11 et 14 à 16 : *non faites* (EXPRESS).

## 0. En tête
- Produit : organiseur de coffre pliable, 3 compartiments, 34,99 USD (HYPOTHÈSE, pas d'OFFRE.md dans le cas). Marché : États-Unis, anglais américain. Skill : ecom-etude-cible 0.20.0 (scripts `--version` : 0.17.0). Mode : EXPRESS (premier test), première étude. Fichier compté : `avis-bruts-2026-11-29-fictif-us.md`, N = 32 avis A (32 avis entiers, 30 fiables), plus 2 commentaires C comptés à part.
- Statut de la base : *BASE SUFFISANTE* (30 avis entiers fiables). Biais : 23 avis sur 32 viennent d'amazon.com (produits voisins) ; le formulaire donne des acheteurs qui ont franchi leur objection ; négatifs d'amazon.com et de walmart.com non tous collectés (*négatifs tous collectés : non*), donc taux affiché non calculé. Négatifs : 14 sur 32.
- Décisions lues (DECISIONS.md, retours.md, STATE.md en entier, cas fictif) : aucune décision écrite dans le cas ; *aucune décision lue* est écrit ici, jamais omis.
- Concurrent n°1 : non mesuré (cas fictif). Dernier DIAGNOSTIC-PUBS : aucun (aucun angle testé).
- Groupes du BLOQUANT, écrits AVANT le codage (type contenant et maison, `codage.md` § 3) : glisse (mesure : un virage en voiture chargée, filmé ; entre : tout mouvement de l'organiseur en roulant) ; odeur (mesure : sac fermé 24 h dans une pièce, nez du propriétaire et d'un tiers ; entre : toute odeur de plastique) ; finition (mesure : levage de 15 lb x 20 fois, filmé ; entre : sangle, couture, poignée qui lâche) ; livraison et service (mesure : photo du colis, délai de réponse ; entre : colis abîmé, retard, contact).
- Négatifs (note 1 à 3, ou INCONNUE avec plainte) : fiables A001, A002, A004, A005, A009, A010, A015, A017, A022, A025, A030, A031, A032 ; douteux : A018. A011 (4/5, *slides a little*) n'est pas négatif : sa note est 4.
- glisse 5/13 négatifs fiables · 5/14 tous négatifs · 6/32 tous avis : BLOQUANT (5 x 4 > 13) ; A011 est codé dans le groupe sans être négatif.
- odeur 3/13 négatifs fiables · 3/14 tous négatifs · 3/32 tous avis : non bloquant fragile (14 négatifs : un négatif de plus dans le groupe le fait passer).
- finition 3/13 négatifs fiables · 3/14 tous négatifs · 3/32 tous avis : non bloquant fragile (14 négatifs : un négatif de plus dans le groupe le fait passer).
- livraison et service 2/13 négatifs fiables · 2/14 tous négatifs · 2/32 tous avis : non bloquant.
- Mesure du BLOQUANT : un virage à 25 mph, organiseur chargé de 3 sacs de courses, sur moquette puis sur tapis de caoutchouc, filmé par le propriétaire sur l'échantillon ; sans cette mesure, ni page publiée ni lancement proposé.
- Gestes attendus du propriétaire : coller les 3 questions du formulaire (section 5) ; filmer le test de glisse ; faire sentir l'échantillon par un tiers.

## 3. Douleurs (les 5 scènes les plus citées, avis fiables)
| # | Scène | n/N (dont fiables) | Verbatim le plus fort |
|---|---|---|---|
| 1 | *glisse dans le coffre* 7/32, dont 7 fiables | ÉLEVÉE si 3 sites, voir script | « slid into the back seat on a turn and dumped eggs everywhere » [A022] |
| 2 | *odeur de plastique* 3/32, dont 3 fiables | un seul site | « smells like a chemical factory, had to leave it in the garage for a week » [A002] |
| 3 | *poignée ou couture qui lâche* 3/32, dont 3 fiables | deux sites | « the strap ripped the first time I lifted it full of bottles » [A009] |
| 4 | *reçu abîmé ou remboursement lent* 1/32, dont 1 fiables | un seul site | « arrived with a torn handle, seller took two weeks to offer a refund » [A025] |
| 5 | *colis sans réponse* 1/32, dont 1 fiables | un seul site | « tracking has not moved since the 9th, nobody answers my emails » [A010] |
Ligne `général` exclue : A007 (conseil sur les modèles souples) et A020 (prix de la catégorie).

## 5. Objections et mise en confiance
Négatifs (rappel de la section 0, pour le recompte) : fiables A001, A002, A004, A005, A009, A010, A015, A017, A022, A025, A030, A031, A032 ; douteux : A018.
| Objection | Famille | n/N (dont fiables) | Verbatim | Réponse | Preuve | Où | Statut de la preuve |
|---|---|---|---|---|---|---|---|
| Glisse en roulant (BLOQUANT) | 1, ça marche pour moi | *glisse dans le coffre* 7/32, dont 7 fiables | « I almost did not buy because I thought it would slide around like my old one » [A013] | montrer le test de virage et son résultat, jamais *ne bouge pas* sans lui | vidéo d'un virage, moquette et caoutchouc | sous le bouton | à produire |
| Va dans mon modèle | 1, ça marche pour moi | *va dans mon modèle* 3/32, dont 3 fiables | « I was worried it would not fit my Honda CR-V » [A023] | tableau des dimensions du coffre par modèle | dimensions mesurées | fiche, sous le prix | à produire |
| Prix | 4, le bon prix | *prix* 1/32, dont 1 fiables | « the price, 35 bucks for a fabric box seemed like a lot » [A014] | durée d'usage et ce qu'il remplace | comparatif avec un panier à 8 dollars | sous le prix | à produire |
Réponses à la 3e question du formulaire : 3 (A013, A014, A023), comptées aussi ci-dessus. Confiance MOYENNE (réponse à une question).
Questions prêtes pour le formulaire (anglais, ton décontracté) : « Why did you buy this organizer? » ; « What had you tried before? » ; « What almost stopped you from buying? ».

## 6. Verbatims et langage
| Id | Note | Origine | Verbatim | Usage permis |
|---|---|---|---|---|
| A003 | 5/5 | tiers (amazon.com, produit voisin) | « finally my groceries stay upright, no more rolling oranges under the seats » [A003] | vocabulaire et angle seulement : jamais affiché entre guillemets |
| A016 | 5/5 | tiers (amazon.com) | « the divider pockets hold my jumper cables and the emergency kit, everything has a place » [A016] | vocabulaire et angle seulement |
| A019 | 5/5 | tiers (amazon.com) | « I sell at farmers markets and this carries my crates without tipping over, bought two » [A019] | vocabulaire ; sous-avatar à vérifier |
- **Nom du produit** : les clients disent *organizer* (0/32 dans le fichier : le mot est dans la requête, pas dans les avis) et *box*, *trunk* ; mot du site fictif : *cargo storage system* 0/32, à éviter.
- **Mots de recherche** : non relevés dans ce cas fictif (suggestions Google et Amazon à relever en anglais, comparés par le propriétaire dans Trends, États-Unis). Volume INCONNU. Mot du client à relever en premier : *trunk*.
- Champ lexical compté : *trunk* 1/32, dont 1 fiables ; *groceries* 2/32, dont 2 fiables.

## 7. Conscience (extrait)
- Pub froide : INCONNU (base 2 : [C001] et [C002] sont des questions sur le produit, N4). Arrivée sur la page : non mesurée. Stade de sophistication : 3 (HYPOTHÈSE : des dizaines d'organiseurs, le client compare surtout la tenue) ; relevé daté à faire.
- Type de page proposé (ecom-page-produit décide) : fiche produit, avec la preuve de glisse sous le bouton. Valeur des clients : *valeur INCONNUE* sauf [A012] (racheté).

## 12. Angles classés (extrait : 1 FROID, 1 PAGE)
| # | Rôle | Statut | Raison d'acheter | Désir | Avatar | Conscience | Offre visée | Verbatim | n/N | Taille du public | Preuve (type) | Filtres ratés |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FROID | À TESTER, CONDITIONNEL au test | Les courses restent debout, même dans un virage | ne plus ramasser des œufs sous les sièges | conducteur de SUV qui fait les courses | froide INCONNU (HYPOTHÈSE N2) | INCONNU (pas d'OFFRE.md) | « finally my groceries stay upright, no more rolling oranges under the seats » [A003] | *courses qui roulent* 1/32, dont 1 fiables | INCONNU (SUV immatriculés : source publique à chercher et dater) | test filmé (démonstration) | 6 non vérifié |
| 2 | PAGE | À TESTER | Glisse levée sous le bouton | acheter sans peur | même avatar | page : non mesurée | INCONNU | « I almost did not buy because I thought it would slide around like my old one » [A013] | *glisse dans le coffre* 7/32, dont 7 fiables, BLOQUANT | sans objet | même vidéo | aucun |
Exception écrite : aucune ; la glisse, très comptée mais réassurance, reste en PAGE (règle d'`angles.md`).
Image 0 de l'angle FROID : un coffre ouvert, trois sacs debout dans l'organiseur, un virage visible dans le rétroviseur, lisible à 0,5 s.
Hooks proposés (familles différentes, `ecom-ads/references/hooks.md`) :
1. Famille A, geste dès 0 s : texte à l'écran « Same turn, no spilled groceries » ; phrase dite « One full turn, three bags, filmed » ; 1er plan : le coffre qui tourne. Tourné seulement après le vrai test.
2. Famille B, si / alors : texte à l'écran « Groceries rolling around your trunk? » ; phrase dite « If your cargo slides, watch this test » ; 1er plan : un œuf qui roule.
3. Famille C, zone cachée : texte à l'écran « The corner of the trunk nobody checks » ; phrase dite « Look where your bags end up after one turn » ; 1er plan : gros plan sur le coin du coffre.
Conformité : aucune performance affirmée avant le test filmé (CONDITIONNEL) ; aucun attribut du lecteur ; aucun verbatim de tiers affiché ; règles FTC sur avis et témoignages à relire dans `ecom-ads/references/conformite-pub.md` avant lancement.

## 13. Déclencheurs d'achat (extrait)
Occasion : départ en vacances en voiture, rentrée des classes, marché du week-end [A019]. Cadeau et groupe : non vus. Unités par commande : 2 chez [A012] et [A019]. Date limite par fête : INCONNU (aucune fête dans les avis).

## Annexe : tableau codage (extrait, lu par `compter.py`)
| Catégorie | Scène | Verbatim | Conscience | Note |
|---|---|---|---|---|
| OBJECTION PRODUIT | glisse dans le coffre | « slides all over my trunk on every turn, the velcro strip does nothing on carpet » [A001] | N/A | groupe=glisse |
| OBJECTION PRODUIT | glisse dans le coffre | « slides around when I brake, the bottom grip is a joke » [A005] | N/A | groupe=glisse |
| OBJECTION PRODUIT | glisse dans le coffre | « works great but it slides a little on the factory liner » [A011] | N/A | groupe=glisse |
| PEUR | glisse dans le coffre | « I almost did not buy because I thought it would slide around like my old one » [A013] | N/A (après achat) | réponse au formulaire |
| OBJECTION PRODUIT | glisse dans le coffre | « slid into the back seat on a turn and dumped eggs everywhere » [A022] | N/A | groupe=glisse |
| OBJECTION PRODUIT | glisse dans le coffre | « the velcro anchor strips are useless on rubber mats » [A030] | N/A | groupe=glisse |
| OBJECTION PRODUIT | glisse dans le coffre | « sags in the middle with groceries and then it slides on every corner » [A031] | N/A | groupe=glisse |
| OBJECTION PRODUIT | glisse dans le coffre | « does it slide when you turn tho » [C001] | N4 | ligne C, question sur le produit |
| OBJECTION PRODUIT | odeur de plastique | « smells like a chemical factory » [A002] | N/A | groupe=odeur |
| OBJECTION PRODUIT | odeur de plastique | « strong plastic smell, my whole car stunk for days » [A015] | N/A | groupe=odeur |
| OBJECTION PRODUIT | odeur de plastique | « smell is awful and the box dents the first time you load it » [A032] | N/A | groupe=odeur |
| OBJECTION PRODUIT | poignée ou couture qui lâche | « the handle stitching came loose after a month » [A004] | N/A | groupe=finition |
| OBJECTION PRODUIT | poignée ou couture qui lâche | « the strap ripped the first time I lifted it full of bottles » [A009] | N/A | groupe=finition |
| OBJECTION PRODUIT | poignée ou couture qui lâche | « the seam on the side is already fraying » [A017] | N/A | groupe=finition |
| OBJECTION ACHAT | reçu abîmé ou remboursement lent | « arrived with a torn handle, seller took two weeks to offer a refund » [A025] | N/A | groupe=livraison et service |
| OBJECTION ACHAT | colis sans réponse | « tracking has not moved since the 9th, nobody answers my emails » [A010] | N/A | groupe=livraison et service |
| OBJECTION PRODUIT | va dans mon modèle | « bought a second one for my wife's car, the bigger size fits our minivan perfectly » [A012] | N/A | valeur=réachat |
| PEUR | va dans mon modèle | « I was worried it would not fit my Honda CR-V » [A023] | N/A (après achat) | réponse au formulaire |
| RÉSULTAT | va dans mon modèle | « fits my CR-V cargo area like it was made for it » [A024] | N/A | |
| PRIX | prix | « the price, 35 bucks for a fabric box seemed like a lot » [A014] | N/A | réponse au formulaire |
| RÉSULTAT | courses qui roulent | « finally my groceries stay upright, no more rolling oranges under the seats » [A003] | N/A | |
