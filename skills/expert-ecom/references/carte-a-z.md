# Carte A à Z : les 10 étapes, leurs portes et leurs seuils de passage

À charger pour « par où je commence », « lance ma boutique de A à Z », « je fais quoi maintenant ». Rédigé le 2026-11-28, complété le 2026-11-28 (recherches H, I, J). Chaque étape lit le fichier de la précédente ; une étape sautée se dit. Les seuils de volume sont des repères d'opérateurs (ESTIMÉ), pas des promesses.

## 0. Comment s'en servir
1. Lire STATE.md et DECISIONS.md du projet, la liste de `strategie/`. Cocher les étapes dont la porte est franchie (fichier daté présent, condition remplie).
2. L'étape actuelle = la première porte non franchie. On ne travaille pas plus loin sans le dire (« on fait la page sans OFFRE.md : risque X »).
3. Rendre : étape actuelle, ce qui manque pour passer, le skill à appeler, une seule action concrète.

## 1. Les étapes
**1. Produit (ecom-recherche-produit).** Entrée : une idée ou une niche ; la veille des boutiques qui montent, la lecture des pubs et l'estimation du CA d'un concurrent (ordre de grandeur seulement, ESTIMÉ) sont faites par ce skill, un outil de veille payant attend l'accord du propriétaire. Porte : au moins 3 annonceurs distincts avec des pubs actives et durables DANS LE PAYS VISÉ (HYPOTHÈSE de seuil ; des pubs dans un autre pays ne franchissent pas la porte), véhicule financier calculé, différenciation écrite en une phrase, verdict VALIDÉ, À TESTER ou REFUSÉ. Piège : le produit qu'on aime.
**2. Cible (ecom-etude-cible).** Entrée : la fiche produit, des avis réels. Porte : verbatims comptés vérifiés par script, désir principal, objection n°1, défaut BLOQUANT jugé, angles FROID et PAGE.
**3. Offre (ecom-offre).** Entrée : étude, devis du colis commun par palier. Porte : CPA maximal positif à chaque palier proposé, présélection calculée en euros par commande, garantie et livraison écrites. Si le ROAS d'équilibre dépasse le plafond du propriétaire, on revient ici avant toute pub.
**4. Marque (ecom-marque).** Porte : nom vérifié (avec l'accord du propriétaire pour toute recherche extérieure), ton, descripteur bancaire, pack de profil listé. Peut avancer en parallèle de l'étape 3.
**5. Légal et statut (expert-ecom).** Porte : SIRET, paiements activés par le propriétaire, mentions EI, CGV avec politique de retours chiffrée et voie de rétractation choisie (scellé ou dépréciation, jamais « pas de retour si porté »), médiateur (adhésion payante : accord du propriétaire), fonction de rétractation, plateforme de réception des factures électroniques, informations avant commande, bouton « commande avec obligation de paiement », encadré des garanties, confidentialité et consentements (contrôlés par ecom-page-produit puis publication-sure (skill optionnel, si installé : https://github.com/horizonchapter/publication-sure) : tableau de `legal-vente-fr.md` §7), TVA du flux et TVA des services UE tranchées par écrit, aucun frais à la porte (IOSS ou droits acquittés écrit), opérateur GPSR nommé, REP textile et composition traitées (`legal-vente-fr.md` §4), échantillon reçu et délai mesuré. Tant que cette porte est fermée, la boutique ne s'ouvre pas au public, quoi qu'il arrive ailleurs.
**6. Boutique (ecom-page-produit, puis publication-sure).** Le type de page se choisit selon le produit, pas selon la mode : compris en 2 secondes = fiche ; beaucoup de variantes = collection ; catégorie nouvelle ou bien-être = page qui explique avant de vendre ; marché qui compare = listicle ; advertorial seulement marqué comme publicité, avec un vrai auteur (détail et structures : ecom-page-produit ; pratiques à refuser : `pratiques-refusees.md`). Porte : grille de la page notée, premier écran contrôlé à 390 px, publication-sure PASSE, et **une commande test réelle de bout en bout** : un vrai paiement passé puis remboursé par le propriétaire, chaque étape cochée avec sa date (paiement accepté, e-mail de confirmation reçu et lisible, commande transmise au fournisseur ou à DSers, numéro de suivi reçu puis envoyé au client, remboursement visible sur le versement). Une étape non cochée = porte fermée.
**7. Google (ecom-google).** Porte : Merchant Center propre (identité, politiques, prix, délais identiques au site), flux sans erreur, fiches gratuites seulement avant les premières ventes.
**8. Pubs et organique (ecom-ads).** Porte : économie en tête du plan, budget dans le plafond, règles de coupe écrites avant le lancement, plan organique de la semaine. Lancement et paiement : Le propriétaire. Avant la création du compte pub (geste du propriétaire) : fuseau horaire = celui du pays de vente, devise = celle de la banque ; une fois le compte dépensé, ni l'un ni l'autre ne se change, il faut un nouveau compte et l'historique est perdu (ESTIMÉ, guides tiers concordants, 28/11/2026 ; aide Meta à ouvrir). Page Facebook remplie de quelques vrais posts avant la première pub.
**9. Rétention et SAV (ecom-retention).** Porte : flows de base prêts (bienvenue, panier abandonné, paiement abandonné, après achat, demande d'avis), réponses SAV prêtes ; le propriétaire active et envoie.
**10. Pilotage (expert-ecom).** Tableau chaque semaine, P&L chaque mois, une décision par mois.

## 2. Avant et après la première vente
- Avant : étapes 1 à 6 seulement, plus les fiches gratuites Google et les flows de base. Tout le reste (Google Ads, scaling, fidélité, SMS, deuxième produit, applis payantes) attend.
- Après : on mesure ; les HYPOTHÈSES deviennent des chiffres ; la revue des skills se déclenche à 10 commandes ou 200 € de pub dépensés.

## 3. Seuils de passage (repères, ESTIMÉ, annoncés par des formations et des opérateurs)
| Seuil | Ce qui change |
|---|---|
| 10 commandes, ou 200 € de pub | premiers vrais chiffres : revue des skills (phase 2), provision retours remplacée par le réel après 30 commandes |
| Environ 10 commandes par jour, régulières | agent de sourcing privé au lieu d'une plateforme ; contrôle qualité par lot |
| Environ 50 commandes par jour | stock tampon chez l'agent (trésorerie immobilisée à calculer) |
| Plus de 100 commandes par jour, stables | stock ou logisticien dans l'UE, analyse de coût à faire |
| Plafond micro à l'approche, ou dépenses durablement au-dessus de la moitié du CA | question du passage en société (`statut-fiscal-fr.md` §6) |
| 1 000 à 5 000 commandes d'historique | seulement alors, un abonnement peut s'envisager (litiges au premier prélèvement) |
| Deux personnes répondent au SAV | outil de tickets au lieu d'une boîte e-mail simple |
| CA d'environ 5 000 à 10 000 € par mois | premier assistant SAV ; environ 10 000 à 30 000 €, un monteur vidéo (ESTIMÉ, annoncé par une formation) |
| Premier produit rentable depuis plusieurs semaines | seulement alors un 2e produit, un 2e canal ou un 2e marché (voir §6) |

## 4. Porte de montée : passer du test au scaling
Repères d'opérateurs (ESTIMÉ, annoncés par des formations, reformulés et regroupés par nous) ; on ne monte pas tant qu'un groupe entier reste rouge.
- **Économie** : plusieurs créas ET l'offre au-dessus du ROAS d'équilibre calculé (pas d'un ROAS de formation) depuis plusieurs jours ; conversion stable sur 7 jours ; panier moyen encore améliorable par les lots.
- **Qualité** : remboursements sous 8 %, tickets SAV sous 5 % des commandes, litiges sous 1 % (`pnl-tableau-de-bord.md` §3).
- **Opérations** : fournisseur ou agent capable de servir 2 à 3 fois le volume, délai réel tenu.
- **Créas** : plus d'un angle qui gagne, pour ne pas tout perdre à l'usure d'une seule pub.
- **Signaux rouges qui interdisent de monter** : tailles complexes qui font revenir les colis, produit fragile, promesse santé à la limite, produit pas compris en 3 secondes, marché très réglementé.

## 5. L'état d'un projet
L'état d'une boutique (étapes franchies, ce qui bloque) se lit CE JOUR dans STATE.md, DECISIONS.md et la fiche d'entreprise du dossier de la boutique (`administratif/MON-ENTREPRISE.md`), jamais dans ce fichier. Un état daté, lu comme contre-exemple : un cas réel non publié ici.

## 6. Paliers lointains (rien à faire avant un premier produit rentable)
- **Posture** : on lance sans quitter ses études ou son travail ; le revenu extérieur paie les tests et le temps rare oblige à faire l'essentiel (ESTIMÉ, avis d'auteur). Aucun conseil de tout quitter.
- **Portefeuille** : la stabilité vient de plusieurs produits, canaux et marchés qui tournent ensemble, mais un à la fois au début : le 2e produit arrive quand le 1er tourne et qu'une partie est déléguée (ESTIMÉ ; cohérent avec le principe d'un seul cap). Le modèle à suivre est un concurrent récent de taille moyenne qui dépense et qui tient, jamais une marque géante (trop loin en marketing).
- **2e produit** : de préférence celui qui corrige un défaut que le premier crée (ESTIMÉ, repère de formateur), dans la même niche pour garder ce qu'on a appris ; chiffré comme un upsell (`economie-unitaire.md` §9).
- **2e marché** : seulement sur un produit déjà rentable sur le 1er (`marche-pays.md`).
- **Délégation, dans cet ordre** (ESTIMÉ, avis d'opérateurs) : SAV en interne, puis suivi financier et P&L, puis fiches produit et montage de test, puis achat média ; une agence peut convenir pour le montage, jamais pour l'achat média. Recrutement : annonce précise, petit test, puis test payé en conditions réelles, plusieurs candidats ; consignes courtes (vidéo de quelques minutes, captures annotées), objectifs chiffrés par rôle, récap écrit. Toute embauche, tout paiement : Le propriétaire.

## 7. Table de la carte A à Z (portes de sortie, skill, fichier)
Lu depuis SKILL.md §2, avant de dire l'étape où en est un projet ou la porte à franchir.
| # | Étape | Porte de sortie (on ne passe pas sans) | Skill | Fichier dans `strategie/` |
|---|---|---|---|---|
| 1 | Produit | preuve de demande datée, véhicule financier jugé, verdict | ecom-recherche-produit | FICHE-PRODUIT-AAAA-MM-JJ.md |
| 2 | Cible | verbatims comptés, angles FROID et PAGE, défaut BLOQUANT jugé | ecom-etude-cible | ETUDE-CIBLE-AAAA-MM-JJ.md |
| 3 | Offre | marge par palier, CPA maximal > 0, présélection calculée | ecom-offre | OFFRE.md |
| 4 | Marque | nom vérifié, ton, descripteur bancaire | ecom-marque | MARQUE.md |
| 5 | Légal et statut | SIRET, TVA du flux, GPSR, pages légales, paiements tranchés | expert-ecom | case « tranché le, par » |
| 6 | Boutique | grille de page notée, mobile 390 px, publication-sure PASSE | ecom-page-produit | pages dans une copie du thème |
| 7 | Google | Merchant Center propre, flux sans erreur | ecom-google | GOOGLE-AAAA-MM-JJ.md |
| 8 | Pubs et organique | économie en tête, règles de coupe écrites avant | ecom-ads | PLAN-PUBS-AAAA-MM-JJ.md |
| 9 | Rétention et SAV | flows prêts, réponses SAV prêtes (le propriétaire envoie) | ecom-retention | RETENTION-AAAA-MM-JJ.md |
| 10 | Pilotage | tableau chaque semaine, P&L chaque mois | expert-ecom | TABLEAU-DE-BORD-AAAA-Sxx.md, PNL-AAAA-MM.md |
Une étape sautée se dit en tête (« offre non écrite : la page affichera des prix sans marge connue »).
