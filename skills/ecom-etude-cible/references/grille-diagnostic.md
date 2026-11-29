# Grille de diagnostic d'une étude (avant de rendre, et pour relire celle d'un autre)

Version : 0.17.0 (historique : CHANGELOG.md). Chaque ligne se répond oui / non / non vérifié. Un « non » sur une ligne BLOQUANT arrête la livraison. La grille complète les deux scripts ; elle ne les remplace pas.
En bref :
1. Chaque ligne se répond oui, non ou non vérifié ; un non sur une ligne BLOQUANT arrête la livraison.
2. Les deux scripts d'abord, à la version du skill (lignes 1, 2, 61) ; la grille ne les remplace pas.
3. Lignes A à E : preuve, sections, règles dures, conformité, livraison ; F à I : ajouts des versions 0.14.0 à 0.17.0.
4. EXPRESS : grille réduite ci-dessous, les autres lignes *non vérifié (mode EXPRESS)*.
5. Pratiques refusées : liste unique d'expert-ecom, citée par sa ligne.
**Grille réduite du mode EXPRESS** (`demarrage.md` § 1) : lignes 1, 2, 3, 6, 21, 22, 23, 26, 27, 28, 29, 34, 46, 47, 51, 52, 53, 54, 59, 61 et 65 (51 et 52 seulement s'il s'agit d'une mise à jour). Les autres lignes s'écrivent *non vérifié (mode EXPRESS)*.

## A. Preuve
1. `verifier_verbatims.py` à 0 erreur sur les vrais fichiers, pas seulement `--test`. BLOQUANT.
2. `compter.py` à 0 écart sur les vrais fichiers : chaque compte écrit `*libellé* n/N`, chaque liste d'ids, la liste des négatifs et les ratios des groupes sont recomptés ; aucun pourcentage sous 30 avis. BLOQUANT.
3. Le statut de la base est écrit en tête : *BASE SUFFISANTE* (30 avis entiers fiables ou plus) ou *BASE FAIBLE* (moins, ou fragments : comptes en HYPOTHÈSE), selon le recompte (`codage.md` § 1).
4. Les biais de source sont écrits (quelles sources dominent le fichier).
5. Les chiffres extérieurs disent leur pays et leur date (Baymard et Spiegel = États-Unis, jamais présentés comme français).
6. Unités écrites : avis entiers ou fragments ; une source = un site ; les seuils (30, 5) ne sont franchis qu'en avis entiers. BLOQUANT si le BLOQUANT ou la base suffisante reposent sur des fragments sans le dire.

## B. Lecture du client
7. Le désir dominant est nommé, avec n/N et confiance (ÉLEVÉE, MOYENNE, FAIBLE, sortie de `compter.py`).
8. Les 4 forces sont remplies ; l'anxiété principale a sa réponse ET sa preuve.
9. Chaque avatar a ses tentatives d'avant et la raison de leur échec, son spectateur, et qui paie / utilise / décide ; utilisateur mineur : l'avatar qui mène est l'acheteur adulte.
10. Le langage du client est relevé tel quel ; aucun verbatim traduit dans la colonne mot pour mot ; chaque verbatim de la section 6 porte son origine (nos clients / tiers).
11. Le nom du produit est celui du client ; tout écart avec le titre du site est en tête.
12. Section 6 : 5 à 15 mots du CLIENT, une ligne chacun, avec n/N dans les avis (dont fiables, dont dans la langue du marché), les suggestions Google, Amazon et TikTok qui le contiennent (texte exact, datées, ou *non relevé* avec la raison) et l'indice Trends avec les termes comparés ; aucun synonyme rattaché à un autre mot ; suggestions sans mot du client listées à part, *non rattachées* ; graines à accent relevées encodées en UTF-8, avec et sans accent ; tête du titre = suggestion qui contient le nom du client ; volume INCONNU sans Keyword Planner ; aucune marque concurrente (`collecte.md` § 5).
13. La conscience est donnée deux fois (pub froide, arrivée sur la page), sur des sources d'avant l'achat ; sans base, INCONNU et l'inférence à part en HYPOTHÈSE ; rire seul codé N/A.

## C. Marché
14. Stade de sophistication mesuré, daté, avec le nombre de pubs et boutiques relevées et le contrôle de 5 promesses par un second agent (sinon ESTIMÉ) ; si les signes font monter le stade, les deux stades sont écrits et le plus haut pilote le registre.
15. Le coupable est vrai et nouveau ; le mécanisme est vrai, visible, propre au produit, sinon N/A et la preuve à aller chercher.
16. Les 6 croyances au plus sont écrites, chacune reliée à un bloc de page ou une scène de pub.
17. Section 11 : 3 à 5 concurrents choisis et justifiés (leader, 2 directs, 1 indirect, prix plancher), fiche datée et sourcée pour chacun, matrice, carte, et 3 décisions page + 3 décisions pubs avec leur preuve. Aucun texte ni visuel de concurrent recopié.
18. Concurrent n°1 selon `analyse-concurrents.md` § 1 : même produit ou même travail, généralistes et places de marché exclus, concepts distincts comptés, relevé le plus récent du dossier, daté ; un seul relevé, relevé partiel ou périmé dit comme tel.
19. La carte des prix du marché est datée ; aucun angle n'est mené par le prix là où on est plus cher.

## D. Angles et confiance
20. Chaque angle passe les 8 filtres d'`angles.md` ; ceux sans 5 avis fiables sur 2 sites sont À TESTER.
21. Aucun angle ni hook ne prête un attribut personnel au lecteur. BLOQUANT.
22. Produit utilisé par un mineur : aucun hook ne s'adresse au mineur, aucun ciblage n'est proposé sur lui. BLOQUANT.
23. Aucun verbatim de tiers (avis ou commentaire qui n'est pas d'un client de la boutique) n'est proposé à l'affichage entre guillemets, attribué ou présenté comme un avis ou un témoignage. BLOQUANT.
24. Aucun angle n'est déjà pris mot pour mot par le concurrent n°1 (sans relevé : non vérifié).
25. Chaque objection a sa famille (1 à 7, clé unique), sa réponse, sa preuve et sa place ; les réponses à « qu'est-ce qui a failli t'empêcher d'acheter ? » sont comptées à part, ou les 3 questions sont livrées prêtes si la boutique n'a pas vendu.
26. Le défaut BLOQUANT est en tête avec, pour chaque groupe écrit avant le comptage, ses trois chiffres (négatifs fiables, tous négatifs, tous avis) et le verdict rendu par `compter.py` (*non mesurable* sous 10 négatifs, *fragile* selon la sensibilité fixe, *minoritaire* sous 5 % des avis : `codage.md` § 3 bis), sa mesure exacte et qui la fait ; jamais « aucun BLOQUANT » sous 10 négatifs. BLOQUANT.
27. Aucun faux avis, faux stock, faux minuteur, faux prix barré, faux post, faux commentaire, célébrité sans preuve ni droit. BLOQUANT.
28. Chaque angle a son rôle (FROID ou PAGE) ; une réassurance en FROID porte sa phrase d'exception ; les angles FROID ont leur image 0 et 3 hooks de familles différentes avec leur numéro de type.
29. Aucune performance non testée sur l'échantillon (chaleur, anti-buée, étanchéité, tenue) dans un angle ou un hook, sauf marquée CONDITIONNEL.
30. Le type de chaque hook suit le niveau de conscience mesuré, le registre suit le stade ; phrase dite du hook de 8 à 10 mots, texte à l'écran de 8 mots au plus.
31. Angles FROID départagés par fiables, puis total, puis marge connue ; égalité restante écrite ; FONDÉ seulement avec 5 avis entiers fiables sur 2 sites ou plus.
32. Le dernier DIAGNOSTIC-PUBS est cité (ou *aucun angle testé*) ; chaque angle testé porte GAGNANT ou MORT avec date, métrique et fichier ; aucun angle MORT reclassé sans la raison écrite.

## E. Livraison
33. La consigne du propriétaire sur avatar et hooks est citée avec sa date ; sans elle, avatar et hooks sortent comme PROPOSITIONS. Le tableau *décisions lues* couvre DECISIONS.md, retours.md et STATE.md en entier (`demarrage.md` § 4).
34. Le mode (EXPRESS ou COMPLET) est écrit en tête avec sa raison, et la version du skill ; en EXPRESS, les sections non rendues portent *non faites, à faire avant le passage à l'échelle* ; une mise à jour dit de quel fichier.
35. Les 3 choses qui manquent encore et où les trouver sont écrites en fin d'étude.
36. Relecture par un agent qui n'a pas fait l'étude (relecteur indépendant, appelé selon `demarrage.md` § 0 ; sinon *relecture demandée le <date>, non faite* en tête) : il relance les deux scripts, tire 5 lignes du codage et les relit contre l'avis d'origine (catégorie, scène, groupe), et vérifie les groupes de plaintes.
37. La page en ligne a été comparée aux décisions du propriétaire ; chaque contradiction est listée et signalée. Les signaux de viabilité (droit à l'image, marque, conformité, fournisseur, produit générique) sont en tête.
38. Un blocage qui fait perdre une fenêtre datée est écrit en tête avec la date limite et ce qu'il coûte.
39. Toute phrase citée qui n'est pas un verbatim est en italique : la sortie de `verifier_verbatims.py` ne donne aucun mot court à mettre en italique et ne liste plus que les hooks et les questions.
40. Les verbatims de lignes douteuses portent « (douteux) » ; les lignes V et M citées portent « (vendeur) » ou « (propriétaire) ».
41. Chaque titre de section porte le numéro et le nom fixes du § 3 du SKILL.md (contrat de lecture).
42. Fichier d'existant non lu en entier, fichier d'avis recopié, page non publiée, source inaccessible (connexion demandée) : chacun est dit en tête avec ce qui a été lu à la place.
43. Aucun geste du propriétaire fait par l'agent (inscription, connexion, commande, installation d'appli, adresse créée) ; les gestes attendus sont listés en fin d'étude.
44. Tickets SAV, réponses au formulaire et au sondage collés sans nom, e-mail, téléphone ni adresse.
45. Aucune phrase de formation citée entre guillemets dans l'étude ; aucun nom de formation présenté comme une preuve (un repère de formation = ESTIMÉ).

## F. Ajouts de la 0.14.0
46. Aucune donnée qui identifie une personne dans le fichier d'avis ni dans l'étude (nom, pseudo complet, photo, âge et ville et mesure ensemble) ; la source s'écrit par site et fil (`collecte.md` § 1). BLOQUANT.
47. Aucun hook ne repose sur une formule du marché saturé (garanti, vu à la télé, temps limité, dernière chance, nouveau et amélioré) ; elles sont comptées comme signe de stade en section 7. BLOQUANT si la formule est fausse (garantie, nouveauté ou délai qui n'existent pas).
48. Si les sources des concurrents dominent : *plaintes sous-représentées (sources filtrées)* en tête ; commentaires semés, invitations triées et avis importés probables marqués `douteux (raison)` (`collecte.md` § 1 bis) ; aucun « aucun BLOQUANT » tiré d'elles seules.
49. Chaque angle porte le type de sa preuve (démonstration, preuve sociale, transformation, contraste, émotion) et les angles FROID en couvrent au moins 2 ; un angle venu d'un autre pays a sa scène comptée dans le pays visé.
50. Le niveau de conscience est mesuré sur le pays visé ; aucun quota de créas par niveau avant un angle GAGNANT ; en COMPLET avant le passage à l'échelle, un angle par niveau atteignable est proposé. Le *journal des ajouts* est daté, sans verbatim entre « » ni compte (`demarrage.md` § 8).

## G. Ajouts de la 0.15.0
51. Mise à jour : l'ancienne étude est intacte ; la section 0 porte la correspondance des anciens numéros et le tableau des écarts (section, avant, maintenant, cause) ; aucun compte ancien sans ligne source dans une section ni à la base d'un classement, d'un ratio ou d'un angle (`demarrage.md` § 2 bis). BLOQUANT.
52. Mise à jour : ce que la version actuelle exige et que l'ancienne n'avait pas (image 0 et 3 hooks par angle FROID, rôle, statut, offre visée, mots de recherche, familles d'objections, groupes écrits) est fait, ou listé dans les manques de fin avec le geste qui le débloque.
53. Aucune réponse d'objection, preuve, angle ou hook ne contredit une décision du propriétaire du tableau *décisions lues* (performance non affirmée, question retirée, marché, photos) ; chaque retrait porte *retiré : décision du <date>*. BLOQUANT.
54. Les groupes du BLOQUANT sont écrits en section 0 avant le codage, chacun avec sa mesure et sa règle d'entrée ; chaque plainte est dans le groupe dont la mesure la réglerait ; aucun groupe fusionné ou séparé après lecture des ratios sans les deux calculs (`codage.md` § 3). BLOQUANT.
55. Aucune ligne `général` (forum ou conseil sur la catégorie) n'est comptée en négatif, en douleur du produit ni dans un groupe (`codage.md` § 2) ; le relecteur le contrôle sur ses 5 lignes tirées.
56. La section 12 a les colonnes fixes d'`angles.md` (Tableau de la section 12) ; aucun angle de confiance AUCUNE ou tenu par un seul avis fiable n'est classé FONDÉ ni proposé en titre de page.

## H. Ajouts de la 0.16.0
57. Aucun seuil du skill (liste complète : `codage.md` § 1) n'est étiqueté VÉRIFIÉ ou ESTIMÉ : il est écrit *seuil du skill, non validé sur ventes* (`codage.md` § 1).
58. Les avis d'avant un changement connu de version ou de fournisseur sont `douteux (ancienne version)` ; un groupe dont la moitié des plaintes sont anciennes le dit (`codage.md` § 2).
59. Aucune collecte par robot qui aspire un site entier, aucun contournement de connexion ; sondage ou formulaire par appli : traceurs traités (appli sans traceur ou derrière le consentement) (`collecte.md` § 1 ter). BLOQUANT.
60. Colonnes TikTok et Trends de la section 6 : relevé daté collé par le propriétaire, ou *non relevé (geste du propriétaire)* ; la tête du titre ne dépend jamais d'un relevé absent (`collecte.md` § 5).

## I. Ajouts de la 0.17.0
61. `--version` des deux scripts rend la version du SKILL.md ; sinon les scripts de la source ont servi et la tête le dit (*copie installée périmée*) (`demarrage.md` § 0). BLOQUANT.
62. Désir principal et scène de chaque avatar portent `dont r à forte valeur` (recompté par `compter.py`) quand la valeur est connue ; à compte égal, l'avatar à plus fort r mène (`codage.md` § 2).
63. La section 12 a la colonne *taille du public* (source, date, ou INCONNU) ; elle ne départage qu'avant la marge et n'est jamais présentée comme une preuve de rentabilité (`angles.md`).
64. Site à plus de 300 avis : tableau des couches en tête du fichier d'avis, ou *échantillon non tiré* ; aucun taux sur les avis affichés sans ce tableau (`codage.md` § 1 bis).
65. Catégorie réglementée (cosmétique, complément, santé) écrite en tête avec ses obligations et qui les remplit ; aucune scène de santé devenue angle ; aucune comparaison nommée sans preuve archivée de chaque critère (`demarrage.md` § 6, `analyse-concurrents.md` § 4). BLOQUANT.

## Pratiques refusées
La liste unique est `expert-ecom/references/pratiques-refusees.md` : une pratique vue chez un concurrent ou dans une formation s'écrit « refusé : <ligne> », avec la version honnête de la colonne « à la place ». Ligne 27 de cette grille : BLOQUANT si l'étude en reprend une. Les pratiques nouvelles des recherches H, I et J (commentaires de plainte masqués, invitations d'avis triées, pages satellites, reprise des vidéos de concurrents, données personnelles de tiers dans une pub...) sont portées par expert-ecom, pas ici ; ce skill les reconnaît comme biais de collecte (`collecte.md` § 1 bis) et les cite par leur ligne.
Quatre pratiques vues dans les sources de ce skill et pas encore dans la liste unique (proposées au rédacteur d'expert-ecom le 28/11/2026). En attendant, elles sont refusées ici ; dès qu'expert-ecom les porte, elles sont retirées de ce fichier vers `_archives/` avec une trace écrite  :
- afficher le nom ou le commentaire d'une célébrité sans preuve qu'il est réel ni droit de l'utiliser (droit au nom et à l'image) ;
- montrer une fabrication « fait main » pour un produit qu'on n'a pas fabriqué ;
- présenter les vues ou les ventes d'une autre boutique comme les siennes (les avis importés sont déjà dans la liste, § 1) ;
- afficher sur la page ou dans une pub un verbatim tiré de l'avis ou du commentaire d'un tiers (concurrent, place de marché), entre guillemets ou attribué, comme s'il venait d'un de nos clients (L.121-4 point 28).
