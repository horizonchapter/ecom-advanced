# Grille de note d'une page produit (100 points)

Version 0.16.0, 2026-11-28. Total : 100 points. Seuils et poids : HYPOTHÈSE de méthode, non calibrés sur des ventes (revue après la première campagne). Historique des versions : `CHANGELOG.md`.
Noter sur les captures 390 px, puis 1440 px, de l'**aperçu d'une copie du thème**. Une maquette HTML ne reçoit pas de note : on rend la liste des points déjà perdus et des `[À COMPLÉTER]`. Si la demande exige un chiffre, il s'écrit « note INDICATIVE, maquette, sans valeur de publication ».

## Règles de calcul
- **Tout ou rien par critère** : un critère se gagne en entier seulement si TOUT ce qu'il demande est prouvé (capture, mesure en px, ligne de l'étude, résultat d'un test). Sauf les critères découpés ci-dessous en sous-points écrits. Aucun point au prorata.
- **Non applicable (N/A)** : liste FERMÉE de 4 cas, aucun autre. (1) Avis : aucun avis réel n'existe, le bloc est absent. (2) Tailles : le produit n'a aucun concept de taille ; jamais N/A si la taille est un défaut BLOQUANT. (3) Mécanisme : l'étude compte 0 douleur avant achat (citer le 0/N ; le contrôleur le vérifie), le bloc est remplacé par la démonstration ; le N/A tient sur le seul 0/N, la démonstration absente se perd sur son propre critère. (4) Test des 3 secondes humain : sur un brouillon seulement, noté « à faire par le propriétaire » ; levé avant le niveau optimisé, qui l'exige. Le test des 3 secondes simulé n'est plus noté : tant que sa calibration manque (`diagnostic.md` §4, point 7), il reste un diagnostic hors note, comme le test de 15 visiteurs. La vitesse n'est jamais N/A : une copie de thème a toujours un aperçu mesurable.
- **Décision du propriétaire** (rang 2) qui retire un élément exigé (prix par article, FAQ sur la fiche, saut de prix...) : le critère est PERDU, jamais N/A, et la ligne dit « écart du propriétaire, décision du JJ/MM ». Seule la présélection a son propre cas (critère « Présélection »).
- **Ordre de suppression** du premier écran (`premier-ecran.md`) appliqué, mesure en px à l'appui : l'élément coupé (3e bénéfice, ligne de prix) ne fait pas perdre son critère.
- Note = points gagnés / points applicables, en pourcentage. Seuil : 85 % (HYPOTHÈSE de méthode, non calibrée sur des ventes ; à revoir à la revue après la première campagne). Ce seuil vaut pour le niveau « optimisé » ; le niveau « lancement test » demande 0 des 13 blocages ci-dessous, 0 interdit et le sous-point « niveau lancement » du premier écran mesuré (SKILL.md §0). La liste des N/A est écrite sous la note, avec ce qui les lèvera ; le contrôleur vérifie chaque N/A.

## Blocage : NON PUBLIABLE quelle que soit la note
1. Un interdit de la section 5 du SKILL.md.
2. Un défaut BLOQUANT de l'étude non traité (ex. taille non mesurée), sauf la sortie écrite de `arbitrage-et-preparation.md`.
3. Promesse centrale affichée sans sa photo réelle (ex. « visible sous le casque »).
4. Vendeur non identifié : entreprise non déclarée, SIRET absent, adresse ou contact absents.
5. Mentions légales (avec « EI » pour une entreprise individuelle), CGV, politique de retour ou fonction de rétractation en ligne absentes (`structure-boutique.md` §4, `legal-fr.md`).
6. Informations produit obligatoires absentes : sécurité des produits (opérateur responsable dans l'UE, fabricant, avertissements), composition pour un textile ; ou catégorie réglementée (cosmétique, complément, jouet, protection) dont les obligations ne sont pas tranchées par écrit (`legal-fr.md`).
7. Droits non vérifiés : motif ou visage imprimé, marque d'un tiers, photos et vidéos.
8. Offre non construite : OFFRE.md absent, ou sans marge et présélection calculées par palier (§3, ecom-offre) ; ou la page affiche un palier, un prix, un bonus ou une garantie absents d'OFFRE.md ou qu'OFFRE.md rejette (le rejet au ROAS cible se décide dans OFFRE.md, pas ici).
9. Paiements non actifs : la boutique ne peut pas encaisser.
10. Un marqueur interne visible (`[À COMPLÉTER]`, `[VISUEL À PRODUIRE]`, `[ÉCHANTILLON]`, `[MESURE]`).
11. Livraison vers un pays hors France sans fiche pays datée (`legal-fr.md`, fin).
12. Envoi hors UE sans réponse écrite du fournisseur sur les frais à la réception (taxes payées à l'achat, ou le montant), ou cette réponse absente de la ligne de confiance.
13. Produit dont l'attrait est visuel ou la réaction des autres (drôle, déguisement, cadeau à effet) sans photo ou vidéo réelle du produit porté en image 1 ; ou scène générée de personnes qui portent le produit en image 1 ou dans la buybox.

## Premier écran (35)
| Point | Critère | Points |
|---|---|---|
| Test des 3 secondes, humain | 3 personnes hors du projet, sur un vrai téléphone, premier écran montré 3 s ; gagné si au moins 2 sur 3 répondent juste aux 5 questions (c'est quoi, combien pour UN, tu peux le renvoyer, qu'est-ce que tu crois recevoir exactement, quand et où sera-t-il livré ?) ; une des 3 a le profil de celui qui offre quand la section 2 ter s'applique ; réponses notées mot pour mot avec la date (N/A sur brouillon, cas 4) | 6 |
| Premier écran mesuré, niveau lancement (sous-point) | à 390 x 664 et à la hauteur du navigateur intégré si elle est connue (la plus petite des deux), lot présélectionné ET plus gros lot : image 1, preuve (si elle existe), titre et prix finis dans la hauteur visible ; barre collante présente dès que le bouton sort ; bouton de la buybox, bas de la réassurance ligne 1 et objection n°1 finis avant 1,5 hauteur visible (996 px à 664) ; positions en px, appareil et date écrits. Mesure à 844 px seulement = 0 ; mesure non faite (`premier-ecran.md`, « Comment capturer ») = 0, jamais estimée | 3 |
| Premier écran mesuré, niveau optimisé (sous-point) | bouton, réassurance ligne 1 et objection n°1 finis dans la hauteur visible, mêmes conditions ; ou, dès environ 100 sessions mobiles enregistrées, au moins 80 % qui atteignent le bouton de la buybox ou touchent la barre collante (part et période écrites) | 3 |
| Promesse | une ligne, désir n°1 de l'étude avec les mots du client, résultat concret | 3 |
| Image 1 | la scène du hook de la pub (ou de l'avatar), nette, au plus 6 mots dessus, autres images signalées | 4 |
| Prix lisible | prix d'entrée (« dès ») ou quantité écrite d'abord (ou ligne retirée par l'ordre de suppression, chaque carte portant son prix) ; au plus 4 prix à payer distincts dans le premier écran, comptés selon `premier-ecran.md` (« Mots et tailles » : totaux des cartes, ligne de prix, bouton, prix barré ; prix par article, économie et saut écrits en phrase dans la carte hors du compte) ; aucun montant presque égal à un autre à côté ; saut de prix dans la carte, pas dans la ligne de prix | 2 |
| Bénéfices | 2 ou 3 lignes d'une ligne (le 3e sort en premier par l'ordre de suppression, mesure à l'appui), bénéfice avant caractéristique, mots du client, aucun prix ; le critère n°1 de la catégorie y est, ou dans la ligne d'objection | 3 |
| Bouton | un seul bouton plein, prix dedans, 48 px de haut, paiement express moins voyant | 3 |
| Réassurance sous le bouton | paiement sécurisé + logos réels des moyens activés affichés par le réglage du thème, dates de livraison réelles (ou délai validé par le propriétaire), retours en une ligne avec qui paie ; en période de cadeau, date limite de commande à la place de la date ; pays livrés dits | 5 |
| Objection n°1 | réponse chiffrée à l'objection n°1 de l'étude, au-dessus du bouton si c'est la taille ou le délai, juste sous le bouton sinon (règle unique de `premier-ecran.md`, ligne 13), 14 px au moins, aussi contrastée que le prix | 3 |

## Offre et prix (15)
| Point | Critère | Points |
|---|---|---|
| Lots | 2 ou 3 cartes aux tailles de l'étude, prix total et par article, économie en phrase, saut au centime, public nommé (prix par article, économie et saut en phrase sous le total : hors du compte des 4 prix du critère « Prix lisible ») | 4 |
| Choix de variante | variantes visuelles en vignettes photo avec un nom descriptif, le choix change l'image, une vignette par article du lot, aperçu des articles choisis ; liste de noms seuls = 0 | 2 |
| Présélection | carte à la plus forte marge en euros par commande parmi les lots qu'un acheteur ordinaire peut vouloir, calcul écrit (jamais choisie au ROAS d'équilibre le plus bas), ou décision écrite du propriétaire citée avec l'écart de marge ; badge seulement s'il est prouvé | 1 |
| Prix final visible | frais de livraison sur la fiche et dans le panier, total avant le paiement, remise appliquée seule, droits et taxes à l'import dits si l'envoi vient de hors UE | 4 |
| Garantie | engagement commercial réel au-delà du droit légal (durée au-delà des 14 jours de rétractation, ou conditions plus larges), écrit dans les CGV, chiffré, près du prix ; droits légaux mentionnés sans être présentés comme un avantage de l'offre (L.121-4 10°, `legal-fr.md`). Repère de métier pour que le mot « garantie » rassure : 30 jours ou plus (HYPOTHÈSE) ; retours de 15 à 29 jours sans autre avantage = « retours sous N jours », 0 sur ce critère, sans blocage | 3 |
| Urgence | vraie et datée, la même partout, ou absente | 1 |

## Preuve (18)
| Point | Critère | Points |
|---|---|---|
| Avis | réels, datés, répartition visible, chacun lève une objection différente (N/A cas 1) | 5 |
| Démonstration | vidéo ou image tournée par nous qui montre le produit faire ce que la page promet, dans l'usage réel | 5 |
| Tailles et mesures | mesurées sur l'échantillon, en cm, avec repère visuel (N/A cas 2) | 5 |
| Mécanisme | 3 étapes en images, « déjà essayé » tiré de l'étude (n/N), nommé, prouvé (N/A cas 3) | 3 |

## Objections et confiance (17)
| Point | Critère | Points |
|---|---|---|
| FAQ | 6 à 8 objections mot pour mot de l'étude, réponses courtes et honnêtes, aucune en double avec la mini FAQ, aucune qui fait naître un doute absent de l'étude | 3 |
| Comparatif | contre les solutions que l'étude compte (déjà possédées ou essayées, n/N, aucune catégorie inventée), 5 critères dont le n°1 de la catégorie, aucune case non prouvée ni « selon vendeur » ; critère n°1 non prouvé, ou moins de 4 critères prouvés : bloc absent, 0 point | 3 |
| « Pas pour toi si » | présent, honnête, sans phrase qui fait peur ; aucune exclusion qui écarte un acheteur ou un destinataire de l'étude, limites écrites en chiffres | 1 |
| Bloc final | promesse, le lot sélectionné, bouton | 2 |
| Vraie marque | en mode zéro preuve, ligne de confiance sous les logos de paiement (vendeur, ville, pays d'expédition, frais à la réception), contact réel testé, « Suivre ma commande », une seule langue, prix au format « 19,90 € », fiche express | 4 |
| Cohérence | une seule valeur pour chaque chiffre et chaque affirmation sur la fiche, le tiroir, le paiement, les pages de politique, les e-mails, les images et la pub ; même prix que OFFRE.md et le calculateur ; nombre de clients, nombre d'avis et note cohérents entre eux et sourcés (Shopify, appli d'avis) ; test des contradictions passé (lieu, délai, coût, retour, unité lus côte à côte : aucun fait vrai contredit plus bas) | 4 |

## Forme et vitesse (15)
| Point | Critère | Points |
|---|---|---|
| Peu de texte | environ 80 mots au plus dans le premier écran hors menu et barre d'annonce, paragraphes de 2 lignes, texte courant 16 px, prix et conditions 14 px, étiquettes 13 px, contraste AA | 3 |
| Longueur | sous environ 50 €, 7 blocs au plus après la buybox ; aucun bloc ni ligne sans son image ou son information ; chaque question une seule fois ; infos logistiques selon la carte de `peu-de-texte.md` §3 (pas plus) ; variantes montrées dans la buybox et une image de galerie seulement | 2 |
| Cohérence visuelle | 1 police de titre, 1 de texte, 1 couleur d'action, mêmes arrondis et espacements | 1 |
| Images | même lumière, même fond ; aucune image de banque reconnaissable ; droits vérifiés ; comparées à l'échantillon | 2 |
| Vitesse | labo avant lancement : Lighthouse mobile sur l'aperçu de la copie ET sur une copie de base du thème (même thème sans nos ajouts) le même jour, 3 mesures chacune, médiane ; gagné si le LCP, le TBT et le CLS ne reculent pas de plus de 10 % contre la base ; terrain après le trafic : seuils web.dev (LCP 2,5 s, CLS 0,1, INP 200 ms), noté à part sans changer la note de lancement | 4 |
| Rien de cassé | chaque lot, variante et le panier testés sur téléphone ; pour chaque lot, total du panier = total affiché sur la carte, contrôlé et daté à chaque changement de prix, de remise ou d'OFFRE.md (`mise-en-oeuvre-shopify.md` §4) ; aucun lien mort, aucun texte par défaut du thème (phrase de frais d'expédition comprise), aucun nom d'autre boutique, aucune faute | 3 |

## Rendu de la note
`Note : 68/86 applicables = 79 %, NON PUBLIABLE (blocage 2 : taille non mesurée). N/A : avis 5 (aucun client, bloc absent), test des 3 s humain 6 (brouillon, à faire par le propriétaire avant le niveau optimisé), mécanisme 3 (étude : 0/52 douleur avant achat). Perdus : démonstration 5 (pas de vidéo), tailles 5 (non mesurée).` Chaque point perdu, chaque N/A et chaque blocage donne une action et son responsable.

## Rendu en PRÉPARATION (sans capture, aucune note)
Sans aperçu capturé, la note n'existe pas : la plupart des critères dépendent d'une capture ou d'un test. On rend une seule ligne, le **plafond atteignable**, pour dire si 85 % reste possible avant publication.
- **Perdu certain** : critère dont le manque est prouvé par un fichier daté, quelle que soit la future capture (pas d'échantillon donc pas de mesure en cm ; logos d'un paiement non actif ; retours de moins de 30 jours sur « Garantie » ; écart de cohérence écrit).
- **Non mesuré** : critère qui dépend d'une capture, d'une mesure en px ou d'un test pas faits. Il ne compte ni en gagné ni en perdu certain dans le plafond.
- **Plafond** = (points applicables - perdus certains) / points applicables, en %, arrondi à l'entier inférieur.
- Rendu : `Plafond : 62 % (88 applicables, 33 perdus certains ; les 3 plus lourds : tailles 5, démonstration 5, réassurance 5). 85 % : impossible avant échantillon et paiements. Blocages : 2, 9, 13.` Le détail critère par critère va en annexe, jamais en tête. Aucun « gagné » n'est compté sans capture, la présélection comprise.

## Contrôle des pages de la boutique (réussi ou échoué, hors des 100 points de la fiche)
À passer sur l'aperçu de la copie du thème avant toute pub, en même temps que la note de la fiche. Un point échoué = la boutique reste NON PUBLIABLE s'il est marqué (B), sinon il est corrigé avant la première pub.
1. (B) Mentions légales complètes avec « EI », hébergeur, contact ; mêmes nom et adresse que les CGV et les réglages Shopify (`structure-boutique.md` §4).
2. (B) CGV, retours, livraison, confidentialité présentes, sans texte générique qui contredit la fiche (durée de retour, délai, seuil de livraison) ; CGV avec l'encadré imposé de la garantie légale de conformité et des vices cachés (texte fixé par l'annexe de l'article D211-2 du code de la consommation, ESTIMÉ, `legal-fr.md`) et le médiateur ; IDU de la REP textile (produit textile) et de la REP emballages quand ils existent, sinon la case « qui est le metteur sur le marché » tranchée par écrit dans la base (`expert-ecom/references/legal-vente-fr.md` §4) ; mêmes nom et SIRET que `administratif/MON-ENTREPRISE.md` ; chaque page relue texte en main (`structure-boutique.md` §4, « Relecture »), une page non relue = non vérifié, jamais réussi.
3. (B) Fonction de rétractation en ligne en deux étapes, accessible depuis le pied de page, la page de suivi et le compte, accusé de réception testé (`legal-fr.md`).
4. (B) Fabricant et responsable UE affichés sur la fiche (GPSR).
5. Accueil qui renvoie à la fiche en un bouton ; aucune promo périmée, aucun carrousel automatique.
6. Page de remerciement avec dates, suivi, contact et au plus une offre ; « Suivre ma commande » en pied de page.
7. Contact testé (un message envoyé par le propriétaire, réponse reçue).
8. 404 et recherche vide qui renvoient à la fiche vedette.
9. Tableau de cohérence `élément | page | valeur` rempli, une seule valeur par élément (`structure-boutique.md` §6).
10. Liste « vraie marque » passée (`structure-boutique.md` §7).
11. (B) Réglages cochés sur l'aperçu (`structure-boutique.md` §2, étape 1) : livraison = OFFRE.md, texte des taxes juste (franchise : « TVA non applicable, art. 293 B du CGI », jamais « taxes incluses »), Marchés limités aux pays qui ont leur fiche, commande sans compte, notifications et expéditeur en français.
12. Événements publicitaires vérifiés dans l'outil de test de la plateforme avant la première pub qui pointe sur la page : vue de produit, ajout au panier, paiement commencé, achat, avec la valeur en EUR (ecom-ads). Échoué = aucune pub, pas un blocage de publication.
Rendu : `Pages : 10/12 ; échoués : 3 (B, rétractation sans accusé), 7 (contact non testé) ; NON PUBLIABLE`.
