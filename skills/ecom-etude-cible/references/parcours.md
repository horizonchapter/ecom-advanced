# Parcours en étapes : 30 minutes, 2 heures, 1 jour

Version 0.20.0 (2026-11-29). Charger en premier, avant tout autre fichier. Un débutant sait quoi faire d'abord en une minute : choisir sa ligne ci-dessous, suivre les étapes dans l'ordre, ne pas sauter. Durées = seuil du skill, non validé sur ventes (un agent lent ou une source fermée les double).
Règle de choix : produit jamais étudié et aucun avis en main = 30 min d'abord, puis la suite. Argent sur la table (budget pub, stock) ou stade 3 et plus = 1 jour. Le mode écrit en tête de l'étude est EXPRESS (30 min et 2 h) ou COMPLET (1 jour) ; le détail des sections est dans le SKILL.md § 3.

## A. 30 minutes : étude express sur 30 avis (verdict « on creuse ou pas »)
1. (3 min) Écrire `Terminé = ...` (SKILL.md § 0). Lire le produit, le prix, le marché dans les fichiers de la boutique ; absent : poser la question au propriétaire et écrire l'hypothèse.
2. (15 min) Collecter 30 avis entiers dans UNE langue et UN marché : 20 sur la page du produit ou du concurrent n°1 (tri par note croissante), 10 sur un forum ou Reddit (`collecte-par-marche.md`). Au moins 10 négatifs. Une ligne par avis, texte copié tel quel (`gabarits.md` § 1).
3. (7 min) Écrire les groupes du BLOQUANT (4 lignes : nom, mesure, règle d'entrée), PUIS coder une ligne par idée (`gabarits.md` § 2).
4. (3 min) Lancer `compter.py` et `verifier_verbatims.py`, corriger jusqu'à 0 écart.
5. (2 min) Rendre le gabarit court (`gabarits.md` § 6) : verdict, les 3 scènes les plus comptées, le BLOQUANT éventuel, ce qui manque.
Sortie 30 min : statut *BASE SUFFISANTE* (30 avis fiables) ou *BASE FAIBLE*, tout compte en HYPOTHÈSE si faible. Aucun angle n'est classé GAGNANT ; on propose seulement « à tester ».

## B. 2 heures : EXPRESS complet (sections 0, 3, 5, 6, 7, 12, 13)
1. Étapes 1 à 4 de A, avec 60 avis dont 20 négatifs, dont 10 de la classe C (commentaires sous pubs) et 5 questions d'acheteurs si le site les affiche.
2. Section 5 : une ligne par objection de famille 1 à 7, avec sa preuve à produire (`objections-confiance-fr.md` pour la France, `sources-avis-par-pays.md` § 3 ailleurs).
3. Section 6 : dix verbatims, le nom du produit tel que le client le dit, les mots de recherche (`collecte.md` § 5).
4. Section 7 : conscience de la pub froide et de l'arrivée sur la page, `n/N` ou INCONNU (`conscience-sophistication.md`).
5. Section 12 : un angle FROID et un angle PAGE au minimum, image 0 et 3 hooks de familles différentes pour le FROID, en propositions.
6. Contrôles à 0, grille réduite (`grille-diagnostic.md`), relecture demandée.

## C. 1 jour : COMPLET (16 sections)
1. Étapes de B avec 100 avis visés, un tiers de négatifs, 3 sources distinctes au moins (marché + forum + commentaires), formulaire et sondage prêts (`collecte.md` § 2 à § 3 bis).
2. Concurrents : fiche du n°1, relevé daté, prix du marché (`analyse-concurrents.md`).
3. Sections 1, 2, 4, 8 à 11 : `methode-expert.md`, une section après l'autre, chacune avec sa preuve ou N/A.
4. Section 14 (angle neuf) si le marché sature (`angle-neuf-usure.md`), section 16 (intuitions du propriétaire).
5. Contrôles, grille complète, relecture par un autre agent (relecteur indépendant).

## D. Mise à jour d'une étude (30 min à 2 h)
Pas de nouvelle collecte : `demarrage.md` § 2 bis. Nouvelle collecte : nouveau fichier d'avis daté, ancienne étude intacte, mode d'origine gardé.

## E. Les 6 pannes qui coûtent le plus de temps (vues en jouant un cas américain)
- Citer un bout de verbatim sans id dans la section 0 : `verifier_verbatims.py` le rend FAUX. Écrire en *italique* tout ce qui n'est pas un verbatim complet avec id.
- Écrire un verdict de groupe de mémoire : recopier mot pour mot la sortie de `compter.py`, qualificatifs compris (*fragile*, *minoritaire*, *non mesurable*).
- Compter un mot que le client ne dit pas : le script rend 0/N, le mot devient « mot de vendeur, à éviter » (`codage.md` § 5).
- Ranger un avis 4 ou 5 étoiles qui se plaint dans les négatifs : la note connue décide (`codage.md` § 2) ; la plainte reste codée dans le groupe, comptée dans « tous avis ».
- Fixer les groupes après avoir vu les ratios : interdit. Écrire les groupes AVANT la première ligne de codage.
- Mélanger deux marchés ou deux langues dans un fichier : un fichier d'avis par marché et par langue.

## F. Pourquoi une étude déjà faite ne marche pas (diagnostic d'ancien, 5 questions)
1. Les avis venaient-ils d'un seul site ou des seuls acheteurs du concurrent ? (biais, `collecte.md` § 1 bis)
2. Le BLOQUANT a-t-il été mesuré sur l'échantillon, ou seulement lu dans les avis ?
3. L'angle était-il une réassurance envoyée en pub froide ? (`angles.md`, rôle PAGE)
4. Le marché était-il au stade 3 ou 4 avec une promesse de stade 1 ? (`conscience-sophistication.md`)
5. L'étude a-t-elle plus de 60 jours ou précède-t-elle un changement du produit, du prix ou du concurrent n°1 ? (`demarrage.md` § 8)
