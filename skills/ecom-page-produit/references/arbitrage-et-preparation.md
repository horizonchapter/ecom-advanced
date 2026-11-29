# Arbitrage avec les décisions du propriétaire, et mode PRÉPARATION

Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`). Raison : la mise en situation a buté 5 fois sur des décisions du propriétaire sans savoir qui gagne, et finissait sur un blocage sans fin (pas d'échantillon, donc page jamais publiable). C'est le cas NORMAL d'une boutique avant sa première vente : le skill doit dire quoi livrer et quoi demander.

## 1. Ordre de priorité (le même pour tout le skill, et règle commune aux 3 skills ecom : ecom-etude-cible et ecom-ads renvoient à ce tableau)
| Rang | Source | Peut-elle être levée par le propriétaire ? |
|---|---|---|
| 1 | Interdits (section 5 du SKILL.md) et règle légale établie (source officielle lue) | Non. Une décision contraire ne s'applique pas : on écrit son coût et on la soumet au propriétaire avec la règle et sa source. |
| 2 | Décision écrite du propriétaire : DECISIONS.md, retours.md, OFFRE.md, charte validée, plafonds (budget, ROAS cible) | Elle s'applique sur les règles du rang 3, avec l'écart cité et daté dans le rendu (ex. « présélection Duo, décision du JJ/MM ; écart de marge estimé : X € par commande »). |
| 3 | Règle du skill (présélection, longueur, ordre des blocs, date plutôt que délai...) | Oui, par une décision écrite. |
Cas particuliers :
- Un point légal en HYPOTHÈSE juridique (ex. prix barré sur un lot, `legal-fr.md`) n'est pas une règle établie : le propriétaire tranche, avec le risque écrit et la mention « à faire valider par un professionnel ».
- Les blocages de preuve (taille non mesurée, promesse centrale sans photo) sont des règles du skill fortes : levées seulement par la mesure faite et écrite, ou par une décision ÉCRITE du propriétaire, prise après le calcul du coût (section 3) et l'avis contradictoire, et avec l'étiquette visible exigée en section 3. Jamais levées pour afficher quelque chose de faux.
- Deux décisions du propriétaire se contredisent : la plus récente, datée, gagne ; le conflit est signalé.
- L'agent ne tranche jamais lui-même un conflit entre le rang 1 et le rang 2 : il le soumet.

## 2. Mode PRÉPARATION
Quand l'utiliser : échantillon pas en main, entreprise pas déclarée (pas de SIRET), paiements pas actifs, adresse de retour ou délai pas validés. Chaque condition est vérifiée dans le dernier fichier daté qui la porte (SIRET : `administratif/MON-ENTREPRISE.md` ; paiements, échantillon : STATE.md ; retours, délai : DECISIONS.md), jamais reprise de la demande, d'une checklist ou d'un document de chantier plus ancien ; une condition périmée dans la demande est signalée en écart, puis ignorée.
Livrable permis, marqué en tête `NON PUBLIABLE : conditions = <liste>` :
- textes de chaque bloc, 3 propositions de promesse et de titre ;
- page montée en brouillon dans une copie non publiée du thème, ou maquette HTML pour le texte seulement ;
- liste des images et vidéos à produire (shot list, `shot-list.md` §5), ligne de marge et de présélection recopiée d'OFFRE.md §3 (ou « offre à construire avec ecom-offre » si elle manque) ;
- liste des points déjà perdus à la grille (pas de note sur 100 sur une maquette ; si la demande exige un chiffre : « note INDICATIVE, maquette, sans valeur de publication ») ;
- image 1 du brouillon : la meilleure photo réelle ou autorisée du produit lui-même ; une scène générée de personnes qui portent le produit n'y va pas (SKILL.md, section 0), même pour un aperçu ;
- toute ligne dont l'information manque est retirée du brouillon montré, et listée dans les `[À COMPLÉTER]` du rendu.
Interdit en mode PRÉPARATION : test de 15 visiteurs compté comme mesure (sa porte n'est pas passée ; fait quand même, il est PARTIEL et ne sert qu'à trouver les défauts de structure et de méthode), toute pub qui envoie vers la page, toute mise en ligne.
`Terminé` du mode : `brouillon complet, chaque [À COMPLÉTER] relié à un geste du propriétaire, coût du blocage chiffré, plafond de la grille rendu, page de tête au format court (§2 bis)`.

## 2 bis. Format court du rendu en PRÉPARATION
Raison : en PRÉPARATION, la plupart des contrôles sont « non faits » ; les rendre tous en tête noie la décision (test à l'aveugle du 28/11/2026 : un rendu juste, mais où les pages à écrire arrivaient en section 3, après une grille de 30 lignes). Le propriétaire doit savoir en 30 secondes quoi coller et quoi faire.
Page de tête, 25 lignes au plus, dans cet ordre :
1. Ce qui n'a pas pu être lu ou fait, avec la cause (une ligne, règle de transparence).
2. Verdict en une phrase : `NON PUBLIABLE`, et la condition qui bloque le plus longtemps.
3. **Prêt à coller aujourd'hui** : les pages et blocs écrits, chacun avec son emplacement dans la boutique et son renvoi en annexe.
4. **Les 5 premiers gestes du propriétaire**, dans l'ordre qui débloque : geste, coût (en € avec étiquette, ou INCONNU), ce qu'il débloque. Les suivants vont en annexe.
5. **Coût d'attendre** : chiffré quand c'est possible (ventes de la fenêtre perdue x marge par commande d'OFFRE.md, ESTIMÉ), sinon « non chiffrable : il manque <donnée>, produite par <skill> » ; date limite d'une saison ou d'une fête écrite (`structure-boutique.md` §4 bis).
6. Plafond de la grille en une ligne (`grille-100.md`, « Rendu en PRÉPARATION »).
Annexes, dans l'ordre : fichiers lus et dates ; écarts entre fichiers ; textes complets ; état des pages ; lots et présélection ; contrôle des pages et tableau de cohérence ; détail de la grille ; tests A/B planifiés ; `[À COMPLÉTER]`. Un tableau seulement quand il compare au moins 3 lignes de même nature ; jamais une liste à plus de deux niveaux.

## 3. Le propriétaire refuse ou retarde l'échantillon (ou une autre entrée bloquante)
1. Chiffrer avec decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) : coût de l'entrée (ex. quelques unités d'échantillon) contre le chiffre d'affaires de la fenêtre perdue (date limite d'une saison ou d'une fête, calculée sur le délai maximal).
2. Avocat du diable sur le calcul.
3. Présenter au propriétaire, qui tranche, 3 options au plus :
   - A (recommandée par défaut) : commander l'échantillon, mesurer, filmer ;
   - B : afficher la mesure écrite du fournisseur, étiquetée « mesure du fournisseur, non vérifiée par nous », preuve écrite gardée dans le dossier, et compenser le risque (échange ou retour offert pour cette cause) si la marge le permet ; la grille garde 0 point sur « Tailles » ;
   - C : page de précommande honnête (date d'expédition et conditions écrites) : HYPOTHÈSE juridique à faire valider, et impossible avant la déclaration de l'entreprise.
4. Écrire la décision et sa date dans DECISIONS.md du projet (par le propriétaire ou à sa demande), puis appliquer.

## 4. Gestes réservés au propriétaire, dans l'ordre où ils débloquent la page
1. Commander l'échantillon (geste d'argent).
2. Mesurer et filmer l'échantillon en usage réel (ou le faire faire).
3. Déclarer l'entreprise avant la première vente, obtenir le SIRET.
4. Activer les moyens de paiement, donner la liste de ceux qui sont actifs.
5. Fixer l'adresse de retour (pays compris), le délai validé et la politique de retour ; obtenir la réponse écrite du fournisseur sur les frais à la réception (envoi hors UE).
6. Souscrire le médiateur de la consommation (dépense).
7. Commande test sur téléphone, de chaque lot.
Chaque jour de retard a un coût écrit dans le rendu quand une date d'occasion existe (§2 bis, point 5). Un geste déjà fait selon le dernier STATE.md ou MON-ENTREPRISE.md n'est pas relisté ; un geste sans coût connu porte INCONNU et l'endroit où le lire.

## 5. Ce qui n'est pas encore prouvé, et comment l'écrire en attendant
| Élément non prouvé | Dans le brouillon publiable |
|---|---|
| Mécanisme (ex. « reste visible sous le casque ») | Bloc absent, ou argument de catégorie étiqueté ; jamais un nom inventé |
| Promesse centrale | Hors du titre et de la promesse tant que sa photo réelle manque |
| Taille | Section 3 ci-dessus ; jamais « taille unique » seule |
| Chaleur, matière, lavage | Seulement ce que dit l'étiquette ou la fiche technique ; sinon rien |
| Délai | Fourchette validée par le propriétaire, étiquetée ESTIMÉ en interne ; deux sources qui se contredisent : la borne la plus tardive de chacune |
| Frais à la réception (envoi hors UE) | Ligne retirée tant que la réponse écrite du fournisseur manque ; page NON PUBLIABLE (grille, blocage 12) |
| Lieu du vendeur | Jamais seul : avec le pays d'expédition, dans la ligne de confiance ; vendeur non déclaré = ligne retirée, blocage 4 |
| Image du produit porté | Photo réelle ou rien ; image générée seulement plus bas, étiquette « Illustration » discrète |
| Chaleur ou critère n°1 de la catégorie | Ce que dit l'étiquette ou la fiche technique ; sinon rien, et le comparatif sort |
| Temps d'utilisation | Seulement mesuré sur l'échantillon ; sinon non écrit |

## 6. Fichier amont absent, ou écrit avant le pack
Cas normal d'une boutique commencée avant le pack : OFFRE.md sans §3 calculé, sections non numérotées, MARQUE.md absent, skill amont (ecom-offre, ecom-marque) écrit mais pas installé.
1. Lire le fichier par le nom de ses sections, comme le contrat de lecture le prévoit pour une vieille étude ; citer sa date en tête.
2. Pour chaque valeur que la page affichera (prix, lots, retours, livraison, nombre de variantes, bonus), relever la décision datée la plus récente qui la touche (DECISIONS.md, retours.md, STATE.md). La plus récente gagne (§1, cas particuliers), l'écart est écrit avec ses deux dates. Exemples de valeurs qui dérivent : durée de retour, seuil de livraison, nombre de modèles, bonus promis.
3. Une valeur qu'aucun fichier ne donne reste `[À COMPLÉTER : <valeur>, <skill qui la produit>]` ; la page ne la calcule pas (prix, marge, présélection : jamais).
4. Un bonus, un cadeau ou une remise promis par un fichier ancien sans preuve d'existence (fichier du bonus, réglage Shopify) n'est pas affiché ; une remise qui rend un lot moins cher qu'un autre lot (roue, code) est signalée à ecom-offre comme offre qui se cannibalise.
5. Dans les gestes du propriétaire : « refaire <fichier> avec <skill> », avec ce que la refonte débloque (souvent : blocage 8 de la grille).
