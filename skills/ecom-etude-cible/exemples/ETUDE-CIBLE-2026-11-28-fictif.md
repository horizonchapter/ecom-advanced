# Étude de cible : gourde isotherme pour enfant (CAS FICTIF, extrait des sections 0, 5, 6, 7, 12 et du codage)

Modèle de FORME seulement : produit, avis, comptes et hooks sont inventés. Contrôles, tous deux à 0, lancés depuis le dossier du skill (ailleurs : chemin complet, `demarrage.md` § 0) : `python scripts/verifier_verbatims.py exemples/ETUDE-CIBLE-2026-11-28-fictif.md exemples/avis-bruts-2026-11-28-fictif.md` (les hooks et les 3 questions sont listés *sans id*, c'est attendu) et `python scripts/compter.py` avec les deux mêmes fichiers.
Sections 1 à 4, 8 à 11 et 13 à 16 non écrites ici : une vraie étude en mode COMPLET les rend toutes, dans cet ordre ; en mode EXPRESS elle rend 0, 3, 5, 6, 7, 12 et 13 et écrit les autres *non faites*.

## 0. En tête
- Produit : gourde isotherme 350 ml pour enfant. Marché : France. Skill : ecom-etude-cible 0.17.0 (scripts `--version` : 0.17.0). Mode : COMPLET (extrait), première étude (pas une mise à jour). Fichier compté : `avis-bruts-2026-11-28-fictif.md`, N = 10 avis A (10 avis entiers, 9 fiables), plus 2 commentaires C comptés à part.
- Statut de la base : *BASE FAIBLE* (9 avis entiers fiables, moins de 30) : tout compte de l'étude est HYPOTHÈSE. Biais : 6 avis sur 10 viennent d'amazon.fr ; 2 réponses au formulaire viennent d'acheteurs qui ont franchi leur objection. Négatifs : 5 sur 10, au-dessus du tiers visé.
- Décisions lues (DECISIONS.md, retours.md, STATE.md en entier, cas fictif) :
| Date | Décision | Sections touchées | Effet |
|---|---|---|---|
| 2026-11-20 | *ne rien écrire sur la durée de fraîcheur tant que le test n'est pas fait* | 5, 12 | aucune réponse ni hook sur les heures de fraîcheur |
| 2026-11-25 | *France seulement pour le premier test* | 0, 7 | conscience et mots de recherche relevés en France |
- Consigne sur avatar et hooks : aucune : propositions. Dernier DIAGNOSTIC-PUBS : aucun (aucun angle testé).
- Concurrent n°1 : non mesuré (cas fictif) ; filtre 6 des angles *non vérifié*.
- Utilisateur mineur (enfant de 6 ans) : l'avatar qui mène est le parent qui paie ; aucun hook ne s'adresse à l'enfant, aucun ciblage proposé sur lui.
- **Défaut BLOQUANT non mesurable (5 négatifs) : fuite, à vérifier en priorité.** Groupes écrits avant le codage (type contenant, `codage.md` § 3), avec leur mesure et leur règle d'entrée : fuite (gourde couchée 1 h dans un sac, filmée ; entre : toute eau sortie bouchon fermé) ; bec (vidéo d'ouverture ; entre : ouverture, fermeture, bec abîmé) ; livraison et service (photo du colis, délai de réponse ; entre : colis, délai, contact). Négatifs (note 1 à 3, ou INCONNUE avec plainte) : fiables A001, A002, A004, A005, A010 ; douteux : aucun. A008 et A009 ne sont pas négatifs (peur et prix dits par des acheteurs, sans défaut ni plainte).
- Ratios (avis entiers) : fuite 3/5 négatifs fiables · 3/5 tous négatifs · 3/10 tous avis (3 x 4 > 5, au-dessus du seuil) ; bec 1/5 négatifs fiables · 1/5 tous négatifs · 1/10 tous avis ; livraison et service 1/5 négatifs fiables · 1/5 tous négatifs · 1/10 tous avis. Verdict : moins de 10 négatifs, donc aucun verdict sûr dans un sens ou dans l'autre (`codage.md` § 3 bis) ; la fuite passe le seuil : *BLOQUANT non mesurable*, traitée comme un BLOQUANT tant que la mesure n'est pas faite. Avis affichés sur amazon.fr : non relevés dans ce cas fictif (taux affiché non calculé). Mesure : gourde couchée 1 h dans un sac, filmée, sur l'échantillon, par le propriétaire ; collecte élargie à 10 négatifs au moins (avis 1 à 3 étoiles des concurrents) dans les manques de fin.
- Gestes attendus du propriétaire : coller les 3 questions du formulaire (section 5) ; s'inscrire à la lettre du concurrent avec son adresse dédiée.

## 5. Objections et mise en confiance
Négatifs (rappel de la section 0, pour le recompte) : fiables A001, A002, A004, A005, A010 ; douteux : aucun.
| Objection | Famille | n/N (dont fiables) | Verbatim | Réponse | Preuve | Où | Statut de la preuve |
|---|---|---|---|---|---|---|---|
| Fuite dans le sac (BLOQUANT non mesurable, à vérifier en priorité) | 1, ça marche pour moi | 4/10, dont 4 fiables (A001, A005, A008, A010) + 1 commentaire C | « le bouchon fuit dans le cartable » [A001] ; « j'avais peur que ça fuie dans le cartable » [A008] | dire le test et son résultat, jamais *100 % étanche* sans lui | vidéo d'1 h couchée dans un sac | sous le bouton | à produire |
| Bec dur à ouvrir | 1, ça marche pour moi | 1/10, dont 1 fiable (A002) | « le bec est dur à ouvrir pour un enfant de 6 ans » [A002] | âge d'usage écrit | vidéo d'un enfant qui ouvre (accord du parent) | fiche, photo 3 | à produire |
| Prix | 4, le bon prix | 1/10, dont 1 fiable (A009) | « 25 euros pour une gourde ça fait réfléchir » [A009] | durée d'usage contre les gourdes en plastique jetées | comparatif contre ses tentatives (A006) | sous le prix | à produire |
| Service client absent | 5, le bon vendeur | 1/10, dont 1 fiable (A004) | « le service client ne répond pas » [A004] | délai de réponse réel écrit | contact visible, délai tenu | pied de fiche, page contact | existe |
Réponses à la 3e question du formulaire : 2 (A008 fuite, A009 prix), comptées aussi ci-dessus. Confiance MOYENNE (réponse à une question).
Questions prêtes pour le formulaire (ton : tu, selon MARQUE.md fictif) : « Pourquoi tu as acheté cette gourde ? » ; « Qu'est-ce que tu avais essayé avant ? » ; « Qu'est-ce qui a failli t'empêcher d'acheter ? ».

## 6. Verbatims et langage
| Id | Note | Origine | Verbatim | Usage permis |
|---|---|---|---|---|
| A003 | 5/5 | tiers (amazon.fr, autre vendeur) | « enfin une gourde qui garde l'eau fraîche » [A003] | vocabulaire et angle seulement : jamais affiché entre guillemets ni attribué |
| A008 | INCONNUE | nos clients (formulaire) | « j'avais peur que ça fuie dans le cartable » [A008] | réponse anonyme au formulaire : vocabulaire et objection ; un témoignage affiché exige un avis publié par ce client |
| A006 | INCONNUE | tiers (forum) | « elles sentent toutes le plastique au bout d'une semaine » [A006] | vocabulaire et angle seulement |
- **Nom du produit** : les clients disent *gourde* (3/10, dont 3 fiables) ; le titre du site fictif dit *bouteille thermos premium* : écart remonté en tête.
- **Mots de recherche** (relevé fictif du 2026-11-28, France ; graines encodées en UTF-8 ; Amazon non relevé dans cet extrait ; volume INCONNU sans Keyword Planner). Une ligne par mot du client :
| Mot du client | Dans les avis | Suggestions qui le contiennent | Trends (comparés ensemble, 12 mois, France ; relevé collé par le propriétaire, fictif) | Usage |
|---|---|---|---|---|
| gourde | *gourde* 3/10, dont 3 fiables, dont 3 en français | Google : *gourde enfant*, *gourde isotherme enfant* ; TikTok (collé par le propriétaire, fictif) : *gourde enfant* | *gourde enfant* 100, *gourde isotherme enfant* 35 | tête du titre Shopping et de la fiche : *gourde enfant* (correspondance partielle avec *gourde*, écrite) |
| cartable | *cartable* 2/10, dont 2 fiables, dont 2 en français | aucune (Google, TikTok) | non comparé | texte de pub et de page, jamais en tête de titre |
Suggestions non rattachées (aucun mot du client) : *gourde inox 350 ml* (Google) : attribut du flux. Mot de vendeur du site, absent partout : *bouteille thermos* 0/10, à éviter.
Première proposition pour ecom-google : *gourde enfant*. Aucune marque concurrente retenue.

## 7. Conscience (extrait)
- Pub froide : INCONNU (base 2 : 1 N4 [C001], question sur le produit ; 1 N2 ou N4 [C002]). Inférence à part, HYPOTHÈSE : N2, la fuite est le problème vécu.
- Arrivée sur la page : non mesurée dans cet extrait.
- Type de page proposé (ecom-page-produit décide) : fiche produit (objet connu, compris en 2 s), avec la preuve de la fuite sous le bouton ; un seul avatar dans l'extrait, donc une seule page. Valeur des clients : *valeur INCONNUE* (aucun export de commandes ni avis qui parle de rachat).

## 12. Angles classés (extrait : 1 FROID, 1 PAGE)
| # | Rôle | Statut | Raison d'acheter | Désir | Avatar | Conscience | Offre visée | Verbatim | n/N | Taille du public | Preuve (type) | Filtres ratés |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FROID | À TESTER (4 fiables, moins de 5), CONDITIONNEL au test | Le cartable reste sec, même gourde couchée | ne plus retrouver les cahiers trempés | parent qui prépare le sac | froide INCONNU (HYPOTHÈSE N2) | INCONNU (pas d'OFFRE.md dans l'extrait) | « fuit dès qu'elle est couchée dans le sac » [A005] | *fuite dans le sac* 4/10, dont 4 fiables | INCONNU (aucune statistique ouverte dans l'extrait ; à chercher : nombre d'élèves en primaire, source publique datée) | test filmé (démonstration) | 6 non vérifié (concurrent n°1 non mesuré) |
| 2 | PAGE | À TESTER | Fuite levée sous le bouton | acheter sans peur | parent | page : non mesurée | INCONNU | « le bouchon fuit un peu quand on la secoue » [A010] | 4/10, dont 4 fiables (A001, A005, A008, A010), BLOQUANT non mesurable | sans objet (angle PAGE) | même vidéo (démonstration) | aucun |
Extrait à 1 angle FROID : dans l'étude entière, les angles FROID couvrent au moins 2 types de preuve (ici, le 2e serait un contraste contre les gourdes déjà essayées, À TESTER).
Exception écrite : un angle de réassurance passe en FROID ici, contre la règle d'`angles.md`, car la fuite est le problème vécu avant l'achat (C002) et dans 3 négatifs sur 5 ; ecom-ads le juge au premier test, sans priorité sur un angle de scène.
Image 0 de l'angle FROID : un cartable ouvert sur une table, une main de parent sort des cahiers secs, la gourde couchée au fond, visible à 0,5 s.
Hooks proposés (type par niveau N2 : nommer le problème vécu, `copy/titres-et-formules.md` § 2 ; types et familles : `ecom-ads/references/hooks.md`) :
1. Famille A, type 1 (geste dès 0 s, N1-N3) : texte à l'écran « Cahiers secs, gourde couchée » ; phrase dite du hook « Test filmé : une heure couchée dans le cartable » ; 1er plan : cartable qu'on ouvre. Tourné seulement après le vrai test sur l'échantillon, avec sa vraie durée ; test raté : hook retiré.
2. Famille B, type 16 (si / alors, N2-N3) : texte à l'écran « Une gourde qui fuit dans le sac ? » ; phrase dite du hook « Si une gourde a déjà fui dans le cartable, regarde ce test » ; 1er plan : cahier trempé tenu par un coin.
3. Famille C, type 27 (zone cachée, N2-N3) : texte à l'écran « Le fond du cartable, à 16 h » ; phrase dite du hook « Personne ne regarde le fond du cartable avant le soir » ; 1er plan : gros plan sur le fond du cartable, la gourde couchée à 2 s.
Conformité : aucune performance promise ni test affirmé avant le test filmé (CONDITIONNEL) ; aucun attribut du lecteur : les hooks parlent de la gourde et du cartable, jamais de *ton enfant* ni de *ton fils* (situation familiale, filtre 5) ; ils s'adressent au parent qui prépare le sac, jamais à l'enfant ; aucun verbatim de tiers affiché.

## Annexe : tableau codage (extrait, lu par `compter.py`)
| Catégorie | Scène | Verbatim | Conscience | Note |
|---|---|---|---|---|
| OBJECTION PRODUIT | fuite dans le sac | « le bouchon fuit dans le cartable » [A001] | N/A | groupe=fuite |
| OBJECTION PRODUIT | fuite dans le sac | « fuit dès qu'elle est couchée dans le sac » [A005] | N/A | groupe=fuite |
| PEUR | fuite dans le sac | « j'avais peur que ça fuie dans le cartable » [A008] | N/A (après achat) | réponse au formulaire |
| OBJECTION PRODUIT | fuite dans le sac | « le bouchon fuit un peu quand on la secoue » [A010] | N/A | groupe=fuite |
| OBJECTION PRODUIT | fuite dans le sac | « ça fuit dans le sac ou pas ? » [C002] | N2 ou N4 | ligne C |
| OBJECTION PRODUIT | bec dur à ouvrir | « le bec est dur à ouvrir pour un enfant de 6 ans » [A002] | N/A | groupe=bec |
| OBJECTION PRODUIT | reçue abîmée | « reçue cabossée » [A004] | N/A | groupe=livraison et service |
| OBJECTION ACHAT | service client absent | « le service client ne répond pas » [A004] | N/A | groupe=livraison et service |
| PRIX | prix | « 25 euros pour une gourde ça fait réfléchir » [A009] | N/A | réponse au formulaire |
| RÉSULTAT | eau fraîche à la récré | « garde l'eau fraîche jusqu'à la récré » [A003] | N/A | |
| DÉJÀ ESSAYÉ | gourdes en plastique | « on a essayé trois gourdes en plastique » [A006] | N/A | |
| DÉSIR | la montrer aux copines | « ma fille la montre à toutes ses copines » [A007] (douteux) | N/A | |
| OBJECTION PRODUIT | lave-vaisselle | « elle passe au lave vaisselle ou pas ? » [C001] | N4 | ligne C, question sur le produit |
