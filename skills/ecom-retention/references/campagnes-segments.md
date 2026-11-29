# Campagnes, calendrier et segments

À charger pour une newsletter, une fête, un Black Friday, un calendrier, un segment ou une question de fréquence. Rédigé le 2026-11-28 (0.1.0), complété le même jour (0.1.1 : Black Friday, recherches H et J). Une campagne = un envoi daté à un segment ; un flow part seul (`flows-email.md`). Les offres de fête elles-mêmes (prix, lot, code, dates) sont décidées par ecom-offre et lues dans la section « calendrier » d'OFFRE.md (§7 si le fichier suit le plan d'ecom-offre) ; ce fichier ne tient pas de second calendrier. Révisé en 0.4.0 : sections citées par leur nom, vocabulaire rendu général, un seul encadré « produit saisonnier ».

## 1. Quand faire des campagnes
- Pas de campagne tant que la liste marketing compte moins de 200 contacts consentants (HYPOTHÈSE d'opérateur : le temps passé rapporte moins qu'un flow bien écrit). Ce seuil ne vise que les campagnes : la bienvenue (`flows-email.md` A6) part dès la première inscription par une case libre.
- Une campagne = une idée, un segment, un objectif mesurable (clics, commandes). Une « lettre de nouvelles » sans offre, sans histoire et sans nouveauté vraie n'est pas envoyée.
- Sujets qui méritent un envoi : nouveauté réelle, retour d'un modèle épuisé, ouverture de saison, date limite de commande d'une fête calculée sur le pire délai, photo de clients (avec accord écrit), offre de la section « calendrier » d'OFFRE.md avec une vraie date de fin.

## 2. Fréquence
- Rythme de départ (HYPOTHÈSE) : hebdomadaire pendant la saison de vente, mensuel le reste de l'année.
- Monter d'un cran seulement si, sur les 4 derniers envois, les plaintes restent sous 0,1 % et les désinscriptions sous 0,3 % par envoi (seuils et planchers de volume : `delivrabilite.md` §4, `mesure-suivi.md` §2).
- Redescendre dès qu'un envoi dépasse l'un des deux seuils d'alerte.
- Jamais deux campagnes à moins de 72 h au même segment, et jamais le jour où le contact est dans un flow d'abandon (règle des 24 h, `flows-email.md` §1).

## 3. Calendrier : une ligne de la section « calendrier » d'OFFRE.md = une campagne à écrire
1. Lire la section « calendrier » d'OFFRE.md (dernière version datée). Chaque période écrite par ecom-offre (dates, raison d'acheter vraie, mécanique, fin) donne une campagne ; une période sans ligne n'a pas de campagne.
2. Pour chaque ligne, ce skill ajoute seulement ce qui est propre à l'e-mail : le segment (§4), la date d'envoi, la date limite de commande reprise d'OFFRE.md (calculée sur le pire délai, jamais à l'œil), l'objet et l'aperçu, le corps.
3. OFFRE.md sans section « calendrier » : le dire en tête du livrable, aucune campagne de fête, renvoi à ecom-offre.
Garde-fous e-mail, quel que soit le calendrier :
- **Pas de « soldes » sans stock acheté et payé depuis au moins un mois** (art. L.310-3 du Code de commerce, VÉRIFIÉ selon `ecom-offre/references/calendrier-offres.md` §4). En expédition directe, le mot est interdit dans l'objet comme dans le corps ; une promotion ordinaire reste possible en janvier, avec la règle des 30 jours du prix de référence.
- Prix barré : règle unique d'`ecom-page-produit/references/legal-fr.md`.
- Pas de déstockage en dropshipping (il n'y a pas de stock).
**Black Friday et fin d'année : la part de l'e-mail** (les offres, leurs dates et leurs montants restent à ecom-offre, section « calendrier » d'OFFRE.md). Repères lus le 28/11/2026 : le guide d'opérateur construit une suite en 4 temps (annonce que l'événement approche, invitation à rejoindre une liste prioritaire, avant-première pour cette liste vers la mi-novembre, envois du week-end) et lance environ 2 semaines avant la date ; le guide Q4 d'une agence (édition 2024, données surtout nord-américaines) collecte la liste prioritaire de mi-octobre à mi-novembre et lui donne environ 24 h d'avance. ESTIMÉ (annoncé par les deux sources). Version retenue ici :
1. **Liste prioritaire** = inscription par une case libre, non cochée, qui dit ce que la personne recevra et jusqu'à quand ; jamais un concours qui impose l'inscription (`legal-email-sms.md` §4). Elle alimente le segment « accès anticipé » (§4), même pour un contact qui n'est pas VIP par ses achats.
2. **Une ligne de la section « calendrier » = un envoi.** Sans ligne datée, pas d'avant-première. Une offre plus forte plus tard sur le même produit n'est pas écrite par ce skill : elle vient d'ecom-offre ou n'existe pas (même logique que la relance qui ne monte pas, `flows-email.md` §5).
3. **Annonces de réduction** : « jusqu'à -X % », « -X % aujourd'hui » ou un prix barré ne s'écrivent qu'avec le prix de référence, le plus bas des 30 jours avant la réduction (art. L.112-1-1 du Code de la consommation ; VÉRIFIÉ, source secondaire : recherche J du chantier, fiche DGCCRF relue le 28/11/2026 ; règle unique : `ecom-page-produit/references/legal-fr.md`). Boutique ouverte depuis moins de 30 jours : le plus bas prix depuis l'ouverture.
**Encadré : produit saisonnier (cas type).** Un produit vendu sur une seule saison (hiver, été, rentrée) : (a) la fréquence du §2 suit la saison, mensuelle hors saison ; (b) le Black Friday qui tombe en début de saison remplace la campagne d'ouverture, il ne s'y ajoute pas (HYPOTHÈSE) ; (c) un envoi par zone de vacances scolaires seulement si l'adresse donne la zone et que la section « calendrier » écrit les dates ; (d) inactif = 12 mois sans achat (`flows-email.md` C2) ; (e) le réachat se fabrique par les nouveautés de la saison suivante et le cadeau (`ltv-fidelite.md` §3).
Exemple daté (boutique non ouverte, liste vide, saison suivante préparée pour l'année d'après) : un cas réel non publié ici.

## 4. Segments : qui reçoit quoi
On part de la décision d'envoi, pas d'une liste de critères. Sous 1 000 contacts, 3 segments au plus (HYPOTHÈSE : un groupe de quelques dizaines de personnes ne donne aucun chiffre lisible) ; on ajoute un segment seulement quand il change le message.
- **Peut-on lui écrire du marketing ?** Case cochée, ou client existant dans le cadre de l'exception (`legal-email-sms.md` §1). Non : il ne reçoit que le transactionnel. Ce tri passe avant tous les autres.
- **Annonce d'ouverture de saison ou de nouveautés** : tous les consentants ayant cliqué dans les 180 derniers jours ; les acheteurs de la saison passée reçoivent la version « ce que tu as pris l'an dernier, voici les nouveautés ».
- **Date limite de Noël** : acheteurs « cadeau » ou « groupe » de la saison passée, lus dans le métachamp client `pour_qui` (valeurs `cadeau`, `groupe`), rempli par la question « pour qui » du formulaire après achat (`flows-email.md` B4) ; à défaut de réponse, le lot acheté (lot de 3 et plus = « groupe », HYPOTHÈSE) ; puis le reste des consentants actifs.
- **Accès anticipé** : VIP (2 commandes ou lot du haut, `flows-email.md` C3) et inscrits de la liste prioritaire (§3).
- **Par zone** (produit saisonnier, encadré du §3) : consentants dont l'adresse donne la zone ; les autres reçoivent l'envoi général.
- **Inactifs** : sans clic depuis 180 jours, ils sortent des campagnes et passent par l'extinction (`flows-email.md` C4).

## 5. Erreurs fréquentes
- Envoyer à toute la base, consentants ou non, « juste cette fois » : faute légale (`legal-email-sms.md` §1) et plaintes.
- Juger une campagne à l'ouverture : se fier aux clics et aux commandes.
- Empiler 3 offres dans un envoi : rien n'est lisible, aucune n'est testée.
- Copier le calendrier d'un produit consommable (relance tous les mois) sur un produit saisonnier.
- Promettre une date de livraison avant Noël que le pire délai ne tient pas.
- Écrire « soldes » dans l'objet d'une boutique sans stock.
