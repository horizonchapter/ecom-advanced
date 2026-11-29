# Sourcing : fournisseur, agent, devis, échantillon, contrôle qualité, délais

À charger pour « trouve un fournisseur », « agent », « devis », « j'ai reçu l'échantillon », et à la porte 4. Rédigé le 2026-11-28, revu le 2026-11-28 (relecture d'un ancien), complété en 0.1.3 (colis de plus de 150 €, filières REP, AQL, coût rendu, échantillon de référence, stock de la variante), puis en 0.1.4 (seuils de délai, numéro de suivi, lot à variantes par unité). Rappel : l'agent prépare les questions et la commande ; écrire à un fournisseur ou à un agent, commander et payer sont des gestes du propriétaire.

## 1. Quand changer de mode d'approvisionnement (règles de bascule, repères de volume ESTIMÉ, annoncés par une formation, `SOURCES.md`)
On part du mode le moins engageant et on ne monte qu'au signal écrit ; chaque bascule change le coût complet, donc on relance `scripts/porte2.py` avec le nouveau devis (coût rendu, §3) avant de basculer.
- **Tant que le produit n'a pas passé la porte 5** : plateforme d'expédition directe (AliExpress, CJdropshipping) ou agent qui accepte les petits volumes, rien payé d'avance, une fois l'échantillon jugé et le délai chronométré à la ligne standard. Ce qu'on accepte : prix et délai moins tenus. Ce qu'on refuse : un stock « pour avoir un meilleur prix ».
- **Si les commandes arrivent chaque jour (repère : une dizaine)** : agent attitré, pour le prix, le contrôle des lots et l'encart dans le colis. Un agent sérieux refuse souvent trois colis par jour : ne pas le solliciter avant.
- **Si le volume tient plusieurs semaines (repère : 50 par jour et plus)** : quelques centaines d'unités payées d'avance chez l'agent, pour raccourcir le délai et éviter la rupture, seulement si la trésorerie le permet (`expert-ecom/references/tresorerie.md`).
- **Si le volume dépasse durablement une centaine par jour** : stock chez un logisticien dans l'UE (livraison en quelques jours), après un calcul de stockage écrit.
Les formations disent de passer par un agent dès le premier jour et écartent les plateformes grand public (opinion d'auteur, ESTIMÉ) ; pour un test à 150 €, une plateforme suffit si le délai réel est mesuré, et l'agent vient quand les commandes sont quotidiennes. Avant de monter le budget sur un produit qui marche : l'agent doit pouvoir tenir 2 à 3 fois le volume du jour, par écrit (repère d'une formation, ESTIMÉ).

## 2. Lire et classer une fiche fournisseur
1. Note et NOMBRE d'avis : sous 20 avis, la note ne classe rien (une fiche à 5,0 sur 3 avis est sans valeur statistique).
2. Taux d'avis positifs de la boutique, ancienneté, nombre de vendus, nombre de variantes stables.
3. Avis avec photos : la photo client contre la photo de la fiche ; défauts répétés listés (matière, taille, impression, odeur).
4. Description : matière, dimensions, entretien, pays d'expédition, délai annoncé, port par colis.
5. Variantes à risque : personnage ou marque reconnaissable, visage d'une personne réelle (red flags de `grille-produit.md` §3) : écartées ou mises en question.
6. Classer par : conformité prouvée par les photos clients, puis nombre d'avis au-dessus du seuil, puis délai, puis prix. Le moins cher n'est jamais le premier critère.
7. Retenir un fournisseur ET un de secours (même produit, autre boutique) : une fiche qui disparaît arrête la boutique le jour même.

## 3. Ce qu'une demande de devis doit faire écrire (liste d'informations, en anglais simple, rédigée par l'agent avec nos mots)
- Lien exact du produit et des variantes ; quantité visée par jour (honnête : « test »).
- Prix unitaire ; MOQ (quantité minimum) du fournisseur et de l'agent ; port PAR COLIS pour chaque palier (1, 2, 4 unités partent-elles ensemble ?) ; jours de préparation, jours de route.
- Nom de la ligne de transport (la ligne standard des vrais clients, pas l'express), transporteur du dernier kilomètre en France (La Poste ou Colissimo attendu) et suivi relayé jusqu'à la livraison, avec le trajet réel et le pays de départ visibles (masquer l'origine est refusé : `expert-ecom/references/pratiques-refusees.md` §5 ; un suivi aux couleurs de la boutique est accepté).
- Délai de remise du numéro de suivi après la commande : il doit remonter dans Shopify, puis vers PayPal si PayPal est activé ; sans suivi transmis, un auteur cite des retenues d'environ 20 % des fonds pendant plusieurs jours (ESTIMÉ, annoncé, vidéo de juillet 2025 ; règle de trésorerie : `expert-ecom/references/tresorerie.md`).
- Lot d'un produit à tailles ou couleurs : chaque unité du lot peut-elle avoir sa propre variante dans le même colis, au même port ? (la buy box d'un lot le demande, ecom-offre et ecom-page-produit)
- Poids et dimensions EMBALLÉS, par palier (c'est eux qui fixent le port, pas le poids du produit nu).
- Une vidéo filmée dans leur entrepôt, sur une unité prise au stock, pas les visuels de la fiche.
- Niveaux de qualité : prix et photos de chaque niveau proposé par l'usine (souvent 2 ou 3 : bas, moyen, haut), et lequel sera envoyé, écrit. Sans précision, un agent peut chiffrer le haut et expédier le bas (ESTIMÉ, annoncé par un formateur). Le niveau moyen suffit souvent : le choix se juge sur l'échantillon, pas sur le prix.
- Prix et délai d'un échantillon.
- Qui paie les 3 € de droit et les 2 € de frais de traitement UE (colis de 150 € ou moins) ; envoi rendu droits acquittés (DDP), écrit noir sur blanc, ou sous IOSS ; le client paiera-t-il quelque chose à la livraison (réponse attendue : non, par écrit).
- Valeur déclarée en douane par colis et par palier. Colis de plus de 150 € : ni forfait de 3 € ni IOSS ; devis DDP écrit qui chiffre le code TARIC et son taux de droits, la TVA d'import et les frais de dédouanement du transporteur (`validation-5-portes.md` §2 point 1 bis).
- GPSR, pour TOUT produit (pas seulement les catégories réglementées) : nom et adresse de l'opérateur économique établi dans l'UE, et cette adresse sur l'étiquette ou l'emballage. Sans réponse écrite, c'est probablement le vendeur qui devient responsable (HYPOTHÈSE, `expert-ecom/references/legal-vente-fr.md` §3).
- Filière REP du produit et des emballages (textile, jouet, sport et loisirs, ameublement, électrique : `grille-produit.md` §4 bis) : qui est le metteur sur le marché en France, son identifiant unique (IDU) s'il en a un, logo Triman et information de tri prévus ou non (`expert-ecom/references/legal-vente-fr.md` §4).
- Matière et composition en fibres, dimensions (tour de tête, longueur, poids), documents de conformité si la catégorie en demande.
- Origine des images imprimées (si le produit en porte) : générées, libres ou sous droits.
- Retour d'un article défectueux : qui paie, comment. Niveau de contrôle de chaque lot écrit au devis : un niveau AQL de la norme d'échantillonnage (ISO 2859-1), par exemple 0 défaut critique, 2,5 majeur et 4,0 mineur au niveau d'inspection général II, valeurs courantes des sociétés d'inspection pour des biens de consommation (ESTIMÉ, savoir d'opérateur) ; la liste des défauts critiques, majeurs et mineurs du produit est écrite par nous, celui du BLOQUANT en critique.
- Stock disponible de chaque variante chez le fournisseur et délai de réassort : la variante menée qui manque arrête les ventes.
- Options de marque (encart, emballage) : seulement à titre d'information, rien n'est commandé avant la porte 5.
Chaque réponse s'écrit « ESTIMÉ (annoncé par le fournisseur, date) » dans la section 6 de la fiche ; elle sert de repli, elle ne vaut jamais une mesure.
**Coût rendu par colis** (landed cost) : achat + port + droits ou devis DDP + frais de traitement + paiement, par palier, écrit en section 6. C'est lui, jamais le prix unitaire de la fiche fournisseur, qui compare deux fournisseurs et qui entre dans `porte2.py`.

## 4. L'échantillon (porte 4)
**Commande (préparée par l'agent, passée par le propriétaire)** : 1 à 3 unités, chez 2 fournisseurs si possible ; les variantes les plus vendues et la plus à risque (couleur claire, impression fine, plus grande taille). L'échantillon est **commandé comme un client** : même fournisseur, même transporteur, même option de livraison que les commandes réelles, livré à l'adresse du propriétaire en France. Un échantillon envoyé en express (DHL, envoi prioritaire de l'agent) ne mesure que la qualité : le délai reste ESTIMÉ jusqu'à une commande à la ligne standard. Noter la date et l'heure de commande : c'est le point zéro du délai.
**À réception, jour 0 :**
1. Délai réel = réception moins commande, en jours ouvrés ; noter la ligne réellement utilisée (lue sur l'étiquette et le suivi), le transporteur du dernier kilomètre, l'état du colis et ce que le client aurait payé à la porte (doit être 0 €). Étiquette : adresse de l'opérateur GPSR présente ou non, composition en fibres présente ou non.
2. Photos de contrôle à côté des photos de la fiche (conformité seulement). Les prises de vue pour la page et les pubs suivent `ecom-page-produit/references/shot-list.md`, pas ce fichier.
3. Mesures au mètre ruban, en cm, écrites (ex. tour de tête mini et maxi, ouverture des yeux) ; matière et étiquette de composition ; odeur, coutures, finition de l'impression.
**Jours 1 à 5 : usage réel** : porté ou utilisé comme le client le ferait (sous un casque, au froid, au lavage si l'étiquette le permet) ; ce qui se dégrade est écrit.
**Défaut BLOQUANT** : les deux ratios sont lus dans la dernière ETUDE-CIBLE (sans étude : « BLOQUANT présumé (ESTIMÉ) », SKILL.md §7). Si l'un dépasse 25 %, la mesure qui le règle est faite sur l'échantillon et écrite. Mesure qui confirme le défaut : porte 4 ROUGE. Levée : règle unique de `ecom-page-produit/references/arbitrage-et-preparation.md` §1, non réécrite ici.
**Verdict de l'échantillon** : conforme, conforme avec écart (à montrer sur la page), ou non conforme (nouveau fournisseur). Chaque mesure faite par le propriétaire sur l'objet est VÉRIFIÉ (mesure du propriétaire, date).
**Échantillon de référence** (golden sample) : l'unité conforme retenue est gardée par le propriétaire, étiquetée (date, fournisseur, variante), jamais portée ni vendue ; ses mesures et photos de contrôle vont en section 6. Chaque lot et chaque réassort se jugent contre elle, et une seconde unité identique peut être laissée à l'agent pour qu'il compare sur place.

## 5. Contrôle qualité en production (dès l'agent ou le stock)
Nos étapes, dans l'ordre où l'argent est en jeu :
1. **Avant de payer un lot** : la liste des défauts et le niveau AQL écrits au devis (§3) font foi ; le défaut du BLOQUANT est classé critique (0 accepté). Le repère « 2 % de défauts par lot » d'une formation (ESTIMÉ) ne remplace pas ce niveau : il se compare, après le premier lot, à notre propre taux mesuré.
1 bis. **Inspection avant expédition** : dès le premier lot payé d'avance, contrôle par l'agent ou par une société d'inspection, au niveau AQL écrit, contre l'échantillon de référence ; son coût entre dans le coût rendu (montant INCONNU tant qu'aucun devis n'est demandé).
2. **Le jour du départ** : l'agent envoie la vidéo du carton ouvert et de 3 unités prises au hasard, mesurées sur le défaut écrit et posées à côté de l'échantillon de référence ; sans vidéo, le lot ne part pas (Le propriétaire valide).
3. **À chaque réassort** : le contrôle du point 2 se refait. Une usine ou un agent peut baisser la qualité au moment où le volume monte, et les mauvais avis arrivent alors par paquets (ESTIMÉ, constat d'un formateur) ; l'agent s'engage par écrit à prévenir d'un changement de matière ou d'usine.
4. **Après livraison** : le taux de remboursement, la note, les messages du SAV et les réponses du formulaire après achat (ecom-retention) sont lus chaque semaine ; s'il monte ou si la note passe sous 3,5, le budget ne monte plus et on remonte au lot en cause (`sop-decisions.md`).
5. **Emballage personnalisé** : seulement après la porte 5 ; avant, on paie des boîtes qui ne servent à rien.

## 6. Délais
- **Seuils de décision** (pire délai mesuré, commande à livraison, jours ouvrés, ligne standard ; HYPOTHÈSE d'opérateur, recalibrée après 3 produits) : 12 jours au plus, porte 4 possible en VERTE ; 13 à 20, ORANGE ; plus de 20, ROUGE en pub payante et ORANGE en organique (`validation-5-portes.md` §4, avec la raison : diffusion bridée par Meta quand les acheteurs se plaignent des délais, VÉRIFIÉ). Un délai annoncé de plus de 20 jours ouvrés active déjà le red flag « délai long » au geste 1 (`grille-produit.md` §3).
- Repères Chine vers France : 15 à 45 jours en envoi standard, 5 à 10 jours ouvrés depuis un entrepôt UE d'une plateforme : ESTIMÉ (comparatif de blog commercial, 05/2026, contradictoire avec d'autres). Le seul chiffre qui compte est le délai mesuré.
- Délai affiché au client = pire délai mesuré à la ligne standard (échantillon commandé comme un client, puis premières commandes) + traitement du fournisseur. Le vendeur répond du délai annoncé, même quand le fournisseur expédie (`expert-ecom/references/legal-vente-fr.md` §1).
- Un délai qui dépasse l'annonce : message proactif aux clients en attente (préparé par ecom-retention, envoyé par le propriétaire) et aucune nouvelle vente à ce délai.

## 7. Pièges de sourcing
- Photos de la fiche qui ne sont pas celles du produit envoyé ; variantes qui changent sans prévenir ; même usine derrière 5 boutiques au même prix.
- Lot calculé comme N fois le port d'une unité sans devis du colis commun.
- Ajouter un petit cadeau d'une autre catégorie dans le colis : 5 € de droits en plus.
- Croire un « délai 7 jours » d'une fiche sans l'avoir mesuré.
- Payer un emballage, un logo ou un stock avant la porte 5.
