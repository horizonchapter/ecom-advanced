# Mesure, planchers de volume, tests d'objet et suivi

À charger pour le geste 8 du SKILL (mesure de la semaine), pour « ça marche, mes relances ? », avant de lancer un test d'objet, et chaque fois qu'un taux semble alarmant sur une petite boutique. Rédigé le 2026-11-28 (0.1.0), complété le même jour (0.1.1, recherches H et I).

## 1. Repères pour juger si un flow marche (jamais des cibles)
| Repère | Valeur | Étiquette |
|---|---|---|
| Paniers abandonnés, tous sites | 70 % environ (moyenne de 50 études, 2006 à 2025) | ESTIMÉ (annoncé par Baymard, page vue en résultat de recherche le 28/11/2026, tous pays) |
| Paiements abandonnés qui ont coché la case marketing | à lire dans Shopify après 30 jours d'ouverture | INCONNU |
| Destinataires d'un flow d'abandon qui commandent | 3 % environ | ESTIMÉ (annoncé par Klaviyo, rapport 2024, marché US) |
| Revenu par destinataire (RPR) du panier abandonné | 3 $ environ | ESTIMÉ (annoncé par Klaviyo, rapport 2025, marché US) |
| Chiffre d'affaires apporté par les e-mails, en part du total | 15 à 30 % ; 26 % sur 6 mois sur une boutique de 2,1 M€ | ESTIMÉ (annoncé par une formation, puis par le guide d'opérateur lu le 28/11/2026, sans preuve) ; produit d'hiver peu racheté : bas de la fourchette (HYPOTHÈSE) |
| Messages SAV reçus, en part des commandes | sous 5 % ; signal d'alarme au-dessus de 10 % | ESTIMÉ (annoncé par le guide PDF, grille de validation, vu en image le 28/11/2026) ; jugé à partir de 30 commandes livrées dans le mois |
Règle : une boutique neuve mesure ses 30 premiers jours, puis compare à elle-même mois après mois. Un repère sert à repérer une panne, pas à fixer un objectif.

**Panne à chercher** (HYPOTHÈSE, calcul : à 3 % de conversion, zéro commande sur 100 destinataires arrive moins de 5 fois sur 100) :
- Flow d'abandon à 0 commande après 100 destinataires, ou à 0 clic après 50 : panne probable avant tout jugement de texte. Ordre de recherche : (1) le lien rouvre-t-il le bon panier sur téléphone ? (2) le déclencheur part-il (envoi d'essai, journal de l'automatisation) ? (3) l'e-mail arrive-t-il en boîte de réception (`delivrabilite.md` §6) ? (4) seulement ensuite, l'objet et l'objection traitée.

## 1 bis. Attribution : revenu attribué n'est pas revenu gagné
- Le RPR et le « CA e-mail » affichés par l'outil sont du revenu **attribué** : toute commande passée dans une fenêtre après un clic (ou une ouverture) compte pour l'e-mail. Fenêtre et modèle de Shopify Messaging et de Klaviyo : INCONNU au 28/11/2026, à lire dans les réglages de l'outil le jour du premier suivi et à écrire en tête de la section 7 (« fenêtre : N jours après clic / ouverture »). Une fenêtre qui compte les ouvertures gonfle le chiffre (ouvertures faussées, `legal-email-sms.md` §3) : régler au clic quand l'outil le permet.
- La même commande est souvent comptée aussi par Meta (et par Google) : **jamais additionner le CA e-mail et le CA pub**. Le total vrai est celui de Shopify (rapport des ventes) ; les parts par canal se disent « attribuées par l'outil X, fenêtre Y ».
- **Incrémental** : avant d'écrire « le flow rapporte X € », en phase C et au-dessus des planchers du §2, garder un groupe témoin (10 % des entrants du flow tirés au hasard, aucun envoi, HYPOTHÈSE d'opérateur), sur au moins 4 semaines ; revenu incrémental = revenu par entrant du groupe qui reçoit - revenu par entrant du témoin. Fonction de groupe témoin dans l'outil : INCONNU ; à défaut, une fenêtre d'arrêt du flow comparée à la même période, dite « indicatif ». Le témoin ne s'applique jamais aux transactionnels (A1, A1b, A1c, A2).
- Avant ce test, le rendu écrit « revenu attribué » et jamais « revenu généré ».

## 2. Planchers de volume (aucune décision sur du bruit)
Une seule contestation sur 20 transactions fait 5 %, une seule plainte sur 200 envois fait 0,5 % : ces taux ne veulent rien dire. Planchers (HYPOTHÈSE d'opérateur, revus à la première revue du skill), appliqués par `scripts/retention.py taux`, qui rend « VOLUME INSUFFISANT » à la place de ROUGE ou ALERTE :
| Indicateur | Sous le plancher, on juge... | Plancher pour juger en taux |
|---|---|---|
| Contestations bancaires | une par une : cause, échanges SAV, suivi, descripteur | 3 contestations ET 100 transactions par carte sur la période ; en dessous de l'un des deux, une par une, quel que soit le taux |
| Plaintes (spam) | en nombre par envoi : 1 = lire la cause, 2 = ALERTE, 3 = arrêt des campagnes | 1 000 envois |
| Désinscriptions | en nombre par envoi : 3 = ALERTE, 6 = arrêt | 1 000 envois |
| Rebonds durs | en nombre par envoi : 10 = ALERTE, 20 = arrêt | 1 000 envois |
| Retours | commande par commande (cause notée) | 30 commandes livrées dans le mois |
| Test d'objet | pas de test (§3) | 1 000 destinataires par variante |
Sous le plancher, chaque événement reste écrit dans le suivi avec sa cause : c'est ce qui fera voir une série avant le taux.

## 3. Test d'objet : protocole
1. **Seulement sur une campagne** d'au moins 1 000 destinataires par variante (HYPOTHÈSE). Une seule variable (l'objet), le même aperçu, la même heure d'envoi, répartition au hasard faite par l'outil.
2. **Lecture** : au clic d'abord, puis à la commande. À 6 % de clics, 1 000 par variante ne départagent qu'un écart d'environ 3 points ; pour 2 points il faut environ 2 500 par variante (ESTIMÉ, calcul de taille d'échantillon, seuil de 95 %, puissance de 80 %). Écart plus petit que ce qui se lit : on garde l'objet le plus clair et on note « non départagé ». À la commande, c'est pire : à 3 % de destinataires qui commandent, 1 000 par variante ne voient qu'un écart d'environ 2,2 points (70 % relatif) et 10 000 par variante environ 0,7 point (23 %). Calcul fait le 28/11/2026, formule n ≈ 16 p(1-p) / d², même seuil et même puissance. Règle : avant tout test, écrire l'écart que le volume attendu permet de voir ; s'il dépasse l'écart espéré, le test est déclaré « indicatif » et ne décide rien.
3. **Dans un flow, ou sous ce volume** : pas de test. On garde l'objet le plus clair ; on le change seulement si, après 4 semaines, les clics du flow sont nettement sous ceux des autres flows de la boutique. Que Shopify Messaging sache tester un objet dans un flow : INCONNU au 28/11/2026.
4. Les deux objets restent livrés pour chaque e-mail, le second marqué « à tester quand le volume le permet ».
Erreur de débutant : déclarer un « gagnant » sur 100 envois. Le hasard seul crée des écarts de plusieurs points à ce volume.

## 4. Suivi chaque semaine (section 7 du dernier RETENTION-*.md)
Le suivi vit dans la section « 7. Suivi » du `strategie/RETENTION-AAAA-MM-JJ.md` le plus récent ; `strategie/SUIVI-PUBS.md` appartient à ecom-ads et n'est pas réécrit (contrat de lecture). Une ligne par flow et par semaine, chaque lundi :
`flow | semaine (AAAA-Sxx) | destinataires | clics | commandes | CA attribué € | RPR attribué € | désinscriptions | plaintes | rebonds durs | état (script) | geste décidé`
Puis une ligne par semaine pour les délais réels (`execution-shopify.md` §2 bis) : `semaine | commandes livrées | paiement vers premier scan (médiane, pire) | premier scan vers livraison (médiane, pire) | écart au délai affiché`. Un pire délai mesuré au-dessus du délai affiché deux semaines de suite = délai de la page et d'OFFRE.md à corriger (ecom-offre, ecom-page-produit) avant toute nouvelle hausse de budget pub (HYPOTHÈSE d'opérateur).
En tête de la section : outil, fenêtre d'attribution lue (§1 bis), date de lecture.
Puis une ligne par mois pour le SAV : messages reçus et leur part des commandes (§1), contestations du mois et de la cohorte (§5 de `sav-retours-litiges.md`), litiges PayPal, retours, avis de 1 à 3 étoiles et leur cause, causes notées.
**Pub qui monte d'un palier = SAV qui monte** : ecom-ads monte le budget par paliers (repère d'auteur lu le 28/11/2026 : 50, 100, 150, 200 €/jour puis plus, ESTIMÉ ; plafond du propriétaire en premier). Avant chaque palier, l'agent relit la dernière ligne SAV et délais : messages SAV au-dessus de 10 % des commandes, pire délai au-dessus du délai affiché, ou contestations au-dessus de l'alerte (au-dessus des planchers) = « palier déconseillé » écrit dans le RETENTION, avec la cause ; la décision reste au propriétaire et à ecom-ads (HYPOTHÈSE d'opérateur).

## 5. Calibrage : chaque seuil HYPOTHÈSE a son remplaçant
Aucun seuil de ce skill n'est encore mesuré sur une vente (0.x, règle commune 8). À la revue obligatoire après la première saison, chaque ligne ci-dessous est remplacée par la valeur lue, ou gardée avec la raison écrite :
| Seuil (HYPOTHÈSE) | Où | Remplacé par |
|---|---|---|
| Phase B à 10 commandes | SKILL §3.2 | nombre de commandes à partir duquel les flows d'abandon ont eu au moins 100 destinataires |
| Campagnes dès 200 contacts, B5 dès 500 abonnés | SKILL §4, `campagnes-segments.md` §1 | clics et commandes des premières campagnes rapportés au temps passé |
| Planchers : 3 contestations et 100 transactions, 1 000 envois, 30 commandes livrées | §2 | inchangés tant que le volume ne les dépasse pas ; revus avec un professionnel du paiement au premier dépassement |
| Alerte contestations 0,5 %, gel à 1 % | `sav-retours-litiges.md` §5 | taux de cohorte de la saison et message éventuel du prestataire |
| 30 VIP, 300 clients pour la fidélité, 100 clients et 6 mois pour monter le CPA sur la LTV | `flows-email.md` C3, `ltv-fidelite.md` §1 et §4 | cohorte réelle à 6 et 12 mois |
| SMS dès 100 commandes, 1 % de commandes récupérées | `sms.md` §3 | taux de paiement abandonné mesuré et prix du SMS du jour |
| Délais de relance (1 h, 25 h, 60 h ; avis à J+5) | `flows-email.md` §3 | clics et commandes par e-mail du flow, au-dessus des planchers |
| Réponse SAV sous 24 h, client qui écrit à sa banque après 48 h | SKILL §1.8 | délai réel entre le premier message et les contestations reçues | Un nouveau RETENTION daté reprend le suivi de l'ancien en tête de sa section 7, sans le recopier en entier : il cite la date du fichier précédent.
