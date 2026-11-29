Version 0.7.0, 2026-11-29. La méthode de nom EXÉCUTABLE : 9 étapes dans l'ordre, chacune avec son geste, sa porte de sortie et le fichier où on l'écrit, puis la table de disponibilité par région. Elle complète (sans la répéter) `nom-de-marque.md` (critères et pièges) et `verification-depot.md` (protocole des proches, outils, coûts). Les durées sont des HYPOTHÈSES d'opérateur. Noms d'exemple : FICTIFS, non vérifiés. À charger pour « trouve un nom de marque », « ce nom est libre ? », et au geste 2 à 4 du SKILL.

## 1. Les 9 étapes
| # | Geste | Porte de sortie | Écrit dans | Durée |
|---|---|---|---|---|
| 1 | Poser le brief : produit (mot du client), cible et ton (étude de cible sections 2 et 6, `ton-de-marque.md`), marchés vendus ET prévus dans 2 ans, langues, canal de lancement | brief de 5 lignes ; marché absent = question au propriétaire, jamais « France » | MARQUE.md §0 | 15 min |
| 2 | Fixer les mots-sources : 5 à 10 mots d'usage, de geste, d'émotion, de son (jamais le mot qui décrit la catégorie, il est banni) | liste datée | brouillon de MARQUE.md §2 | 15 min |
| 3 | Produire 40 à 60 candidats avec les 8 procédés du §2 | au moins 40, sinon on continue (`nom-de-marque.md` §4) | idem | 40 min |
| 4 | Filtre éclair : `python scripts/controle_marque.py --nom <liste>` (critères 1 à 3), puis critères 4 à 8 à la main (`nom-de-marque.md` §2) | 5 à 8 survivants, chaque chute avec sa raison en une ligne | idem | 20 min |
| 5 | Noter les survivants avec la grille du §3 | les 3 à 5 meilleurs notes | idem | 10 min |
| 6 | Test de disponibilité par région (§4), du plus tueur au moins tueur : marques, usage réel, domaine, réseaux. Une recherche qui envoie le nom du projet dehors = accord du propriétaire d'abord (interdit de l'agent) | par candidat : « libre », « réserve » (avis d'un conseil) ou « écarté », chaque étape datée | MARQUE.md §3 | 1 à 2 h |
| 7 | Test des 5 personnes (`nom-de-marque.md` §5) : le propriétaire le fait, l'agent prépare la feuille | 4 sur 5 écrivent juste, aucun mot gênant cité 2 fois | MARQUE.md §2 | 30 min |
| 8 | Réserver le jour du choix : pseudos, .com et extension du marché (accord par dépense, geste du propriétaire) | « à réserver, accord demandé le <date> » ou réservé | MARQUE.md §11 | 15 min |
| 9 | Décider : le retenu + 2 réserves, la raison de chaque chute, le coût d'un changement de nom si le nom est déjà en ligne | verdict en une phrase en tête de MARQUE.md | MARQUE.md verdict | 10 min |
Total ~3 h 30 pour un nom neuf. Le piège d'ancien : s'attacher avant l'étape 6. Un nom n'existe pas avant ses 5 étapes de vérification.

## 2. Les 8 procédés de création (avec un exemple FICTIF chacun)
1. **Coller deux racines** : « pli » + « ixo » donne « Plixo » (gourde pliable). Piège : le résultat évoque le produit de trop près si les deux racines sont descriptives.
2. **Couper un mot** : « lumière » devient « Lumo ». Piège : la coupe peut donner un mot vulgaire dans une autre langue.
3. **Changer une lettre** : « brume » en « bruma ». Piège : une lettre de différence d'une marque connue = confusion probable, pas une protection (`nom-de-marque.md` §6).
4. **Emprunter un mot court d'une langue voisine** : « verda » (vert). Piège : un sens gênant pour un natif ; faire relire (`marches.md` §3).
5. **Onomatopée ou son d'usage** : « Mouno » pour un animal. Piège : un son qui s'écrit de deux façons.
6. **Verbe tronqué d'un geste** : « Offri » pour offrir. Piège : trop proche d'un mot descriptif (non déposable).
7. **Nom propre inventé** (prénom plausible) : « Alba », « Tavea ». Piège : fréquent, donc souvent déjà déposé ; vérification plus longue.
8. **Mot arbitraire** (vrai mot sans lien avec le produit) : « Atlas » pour des bougies. Piège : demande plus de pub pour créer le lien (`nom-de-marque.md` §3).
Mélanger au moins 4 procédés ; une liste faite d'un seul procédé donne des noms qui se ressemblent et tombent ensemble au même conflit.

## 3. Grille de notation (0, 1 ou 2 par ligne, 20 points ; élimination d'abord, notes ensuite)
| Critère | 2 | 1 | 0 |
|---|---|---|---|
| Oreille : une seule façon de l'écrire | 5 personnes sur 5 | 4 sur 5 | 3 ou moins |
| Longueur et syllabes | 4 à 8 lettres, 1 à 3 syllabes | 9 lettres ou 4 syllabes | davantage |
| Sens dans les langues du marché | neutre ou positif partout | un doute à faire relire | sens gênant (éliminatoire) |
| Distinctivité (`nom-de-marque.md` §3) | inventé ou arbitraire | évocateur | descriptif (éliminatoire) |
| Gamme (2e et 3e produit) | couvre la niche entière | une réserve | enferme un produit |
| Domaine et pseudos | .com et pseudo libres | une variante libre | aucun libre (éliminatoire si .com exploité dans la niche) |
| Distance d'une marque connue de la catégorie | aucune ressemblance | ressemblance lointaine | proche (éliminatoire) |
| Prononciation en vidéo | claire | une hésitation | confuse |
| Logo possible à 32 px | wordmark court lisible | long mais lisible | illisible |
| Accord avec le ton de MARQUE.md §7 | évident | neutre | contradictoire |
Garder les 3 à 5 meilleurs ; deux candidats à moins de 2 points d'écart : le test des 5 personnes tranche. Une note n'est jamais une vérification : un 20 sur 20 peut tomber à l'étape 6.

## 4. Disponibilité par région (le test de l'étape 6)
Ordre de lecture : les registres des marchés où la boutique vend maintenant, puis ceux des 2 ans. Pour chaque ligne : la requête du protocole des proches (`verification-depot.md` §1 bis : identique, racine avec joker, 3 phonétiques, traduction), la capture datée, le numéro et le titulaire des marques retenues lus sur le registre officiel, jamais sur un miroir.
| Région | Où chercher | Particularité du test | Élimine | Après accord ? |
|---|---|---|---|---|
| France | base de l'INPI, annuaire des entreprises | premier déposé ; l'INPI ne contrôle pas les antériorités au dépôt | marque identique ou proche pour des produits similaires ; société ou enseigne antérieure | oui si le nom est celui du projet |
| Union européenne | eSearch plus de l'EUIPO, TMview ; TMclass pour la classe | une marque de l'UE vaut dans tous les États ; une opposition dans un seul pays suffit à la bloquer | idem, et marque nationale d'un pays voisin | oui |
| Royaume-Uni | recherche de marques de l'office britannique (UKIPO) ; Companies House pour les sociétés | séparé de l'UE depuis le Brexit | marque britannique proche ; société du même nom | oui |
| États-Unis | Trademark Search et TSDR (USPTO) ; registre d'État de la LLC | aucune marque n'est « libre » parce que non déposée : des droits naissent de l'usage ; recherche aussi sur Amazon, Etsy, Google | marque proche en vigueur ou en cours ; usage réel sans dépôt ; conseil américain obligatoire pour un déposant étranger (`marque-us.md`) | oui |
| Canada | base des marques du CIPO ; registre provincial des noms | français ET anglais à relire | marque proche ; sens en français québécois | oui |
| Australie, Nouvelle-Zélande | recherche de marques d'IP Australia, base d'IPONZ | premier déposé | idem | oui |
| Suisse | registre de l'IGE | hors UE : un dépôt UE ne couvre pas | idem | oui |
| Golfe, Amérique latine, Asie | offices nationaux ; base mondiale de l'OMPI (Global Brand Database) pour un premier tri | translittération (arabe, chinois) : le sens et la sonorité à faire relire par un natif ; la Chine dépose avant le propriétaire (piratage de marque, `marches.md` §2) | INCONNU pour la plupart : dire « non couvert », ne jamais conclure | oui |
| Partout | domaine (.com + extension du marché) via un registraire, ICANN Lookup ; pseudos TikTok, Instagram, Facebook, YouTube, Pinterest, un par un à la main | un outil de pseudos n'est pas une vérification de marque | .com exploité dans la niche ; pseudo pris sur le réseau principal du lancement | non pour la consultation, oui pour la réservation |
Règle de rédaction : chaque ligne du tableau devient une ligne datée de MARQUE.md §3 (outil, requête, date, résultat, qui). « Pas fait » reste « pas fait ». « Libre » est un mot interdit sans les étapes datées (« aucune marque proche trouvée par requête X du <date> » est le seul énoncé permis).

## 5. Fiche de candidat (à remplir pour chaque nom gardé)
| Champ | Contenu |
|---|---|
| Nom, procédé, mot du produit devant | |
| Critères 1 à 8 (script + main) | |
| Note sur 20 (§3) | |
| Marques proches par région (numéro, titulaire, classe, date de lecture) | |
| Usage réel (Google, Amazon, Etsy, TikTok Shop) | |
| Domaine et pseudos : état au <date> | |
| Test des 5 personnes : date, résultat, mots associés | |
| Coût d'un changement de nom si déjà en ligne (domaine, pseudos, descripteur, pixel) | |
| Verdict : retenu, réserve vérifiée, écarté + raison | |

## 6. Cas d'école (FICTIF, 5 lignes)
Boutique de gamelles anti-glouton pour chiens, vente US et UK. Mots-sources : manger, lent, grain, patte, tour. 52 candidats par 6 procédés. Filtre éclair : « Mouno » passe, « GamelleLente » tombe (descriptif, 12 lettres), « Tour-Pat » tombe (tiret), « Pawz » passe le script mais tombe à la main (orthographe d'oreille, deux façons). 5 survivants notés ; 3 vérifiés aux États-Unis (Trademark Search puis TSDR, accord demandé), au Royaume-Uni (recherche UKIPO) et sur .com ; 1 écarté par une marque proche en classe 31. Retenu : le mieux noté qui passe les 3 régions et le test des 5 personnes ; les deux autres restent en réserve vérifiée.
