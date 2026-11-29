# Exécution sur Shopify : quel outil natif, quel déclencheur, quel repli

À charger au moment de rendre les flows prêts à monter (geste 4 et 5 du SKILL), et dès que le propriétaire demande « je le règle où ? ». Rédigé le 2026-11-28 (0.1.0), complété le même jour (0.1.1, recherche H ; 0.4.0 : A1d, retours libre-service, Flow anti-fraude, page de suivi à la marque). Tout ce tableau est ESTIMÉ tant que la ligne n'a pas été lue dans l'admin de la boutique (pages d'aide et fils de la communauté Shopify vus le 28/11/2026 ; revérifier le 2027-05-28 ou au premier montage). L'agent écrit les textes et la ligne « Le propriétaire fait : <chemin> » ; le propriétaire monte, active, installe.

## 1. Le piège du statut « livré » en expédition directe
- Le déclencheur Shopify Flow « Fulfillment event created » réagit aux mises à jour de suivi (prise en charge, en transit, livré) des expéditions gérées par un service tiers ; une expédition saisie à la main ne le lance pas, Shopify oriente alors vers « Order fulfilled » (VÉRIFIÉ, help.shopify.com « Fulfillment event created », ouverte le 28/11/2026 ; revérifier le 2027-05-28).
- Le statut « livré » ne remonte que pour les transporteurs qui le transmettent (ESTIMÉ, aide Judge.me et fils de la communauté Shopify, 28/11/2026). Colis venu de Chine avec un numéro relayé par un transporteur local : souvent absent ou en retard (HYPOTHÈSE d'opérateur).
- L'automatisation marketing de Shopify Messaging part par défaut de « commande expédiée » ; « commande livrée » n'apparaît pas pour certains marchands (ESTIMÉ, fil de la communauté Shopify ; liste officielle des déclencheurs non trouvée, INCONNU).
- **Règle** : avant de monter A4 ou A5, le propriétaire regarde 3 commandes réelles. Si au moins 2 sur 3 affichent « Livré » dans la chronologie de la commande, on déclenche à la livraison ; sinon, repli : déclencheur expédition, délai = pire délai affiché sur la page (en heures, jours ouvrables convertis) + le délai du flow. Le repli est écrit dans le JSON (`_repli`).

## 2. Tableau flow, outil, déclencheur, repli
| Flow | Outil natif (gratuit au volume de départ) | Déclencheur | Repli |
|---|---|---|---|
| A1 confirmation | Notifications client (Paramètres > Notifications) | commande payée | aucun : modèle natif réécrit |
| A1b expédition | Notifications client, « confirmation d'expédition » | numéro de suivi saisi | jamais de délai fixe après le paiement : sans suivi, pas d'e-mail |
| A1d remboursement effectué | Notifications client, modèle de remboursement (nom à lire dans Paramètres > Notifications) | remboursement fait | modèle prêt envoyé par le propriétaire le jour du remboursement |
| Retours libre-service | Comptes clients Shopify : le client demande un retour ou une annulation depuis sa commande, la boutique accepte ou refuse, ajoute un échange, des instructions et une étiquette ; règles d'éligibilité, de délai et de frais de retour réglables (VÉRIFIÉ, help.shopify.com « Self-serve returns », lue le 28/11/2026 ; chemin d'activation et comptes clients requis : à lire dans l'admin) | demande du client | fonction de rétractation du site (ecom-page-produit) ; le délai réglé n'est jamais plus court que le délai légal |
| Commande à risque élevé | Shopify Flow : commande créée, condition « risque élevé » de l'analyse de fraude, mettre l'expédition en attente et ajouter l'étiquette « à revoir » (Shopify dit que Flow peut automatiser le traitement des commandes à risque, VÉRIFIÉ, aide « Fraud analysis » ; modèle exact ESTIMÉ) | commande payée | revue manuelle de chaque commande signalée avant transmission au fournisseur ; jamais d'annulation automatique |
| A2 toujours en route | Shopify Flow : expédition, attendre 7 jours, condition « non livré », envoyer l'e-mail | expédition | Flow ne sait pas envoyer ce texte au client : liste des commandes expédiées depuis 7 jours tirée chaque lundi et jeudi, e-mail préparé par l'agent, envoyé par le propriétaire |
| A3 paiement abandonné | Shopify Messaging, automatisation « paiement abandonné » | paiement commencé, non fini, case marketing cochée | aucun |
| A4 après achat, A5 avis | Shopify Messaging (A4) ; appli d'avis au plan gratuit (A5) | livraison | expédition + pire délai affiché (§1) |
| A6 bienvenue (ex-B1) | Shopify Messaging, automatisation « bienvenue » | inscription à la liste par une case libre | aucun |
| B2 panier abandonné | Shopify Messaging, automatisation « panier abandonné » | ajout au panier d'un contact identifié qui a accepté les cookies | aucun : visiteur anonyme ou cookies refusés = pas de relance |
| B3 cross-sell | Shopify Messaging, automatisation après premier achat | commande payée (délai = livraison estimée + 10 jours) | aucun |
| B4 formulaire après achat | question sur la page de remerciement (ecom-page-produit l'écrit), ou Shopify Forms | commande payée | e-mail A4 qui pose les trois questions (dont « pour qui »), réponse lue par le propriétaire et reportée dans le métachamp client `pour_qui` |
| Pop-up d'inscription | Shopify Forms, case marketing libre | visite | aucun |
| C1 à C4 | Shopify Messaging, campagne ou segment | segment du jour | export du segment, envoi en campagne |
Chaque ligne : ESTIMÉ (noms des automatisations et des écrans à lire dans Marketing > Automatisations et dans l'appli Shopify Flow ; l'interface change).

## 2 bis. Page de suivi à la marque et délais réels
- Une appli de suivi donne une page de suivi au nom de la boutique et un tableau du temps de préparation et de transit par commande, qui montre si l'agent ou le fournisseur expédie assez vite (ESTIMÉ, vidéo de formation sur les applis Shopify lue le 28/11/2026). Utile dès la phase A si le plan gratuit suffit ; installation et conditions = accord du propriétaire.
- **Refusé** : le mode qui masque les étapes ou l'origine du colis « pour éviter les plaintes » (pratique conseillée par la même source). Les délais annoncés doivent être réels et l'origine n'est pas cachée à un client qui la demande (qualification exacte en omission trompeuse : HYPOTHÈSE juridique) ; un suivi à la marque qui montre les vraies étapes est accepté.
- **Mesure** : chaque lundi, médiane et pire délai (90e centile) de deux durées, paiement vers premier scan et premier scan vers livraison, sur les commandes livrées de la semaine (`mesure-suivi.md` §4). Le pire délai mesuré, pas celui du fournisseur, fixe le délai de A2, le repli de A4 et A5, et la date limite de commande des campagnes de fête.

## 3. Avis : une appli est nécessaire
- L'appli gratuite Shopify Product Reviews a été retirée (dépubliée en 2023, widgets coupés en 2024 ; ESTIMÉ, fils de la communauté Shopify et documentation d'éditeurs, dates qui divergent, 28/11/2026).
- Choix par défaut : une appli d'avis à plan gratuit, Judge.me ou équivalent (plan gratuit annoncé sans limite d'avis ni de commandes, ESTIMÉ, annoncé par l'éditeur et un comparatif tiers, 28/11/2026). Avant l'installation : lire la page de prix et les conditions du jour, vérifier qu'elle permet la même demande à tous les acheteurs et la publication des avis négatifs (`ecom-page-produit/references/legal-fr.md`). Installer une appli et accepter ses conditions = geste du propriétaire, avec son accord écrit.
- Critère de choix en plus : l'appli sait-elle transmettre les avis produit à Google (étoiles dans Shopping) ? Le playbook Merchant Center lu le 28/11/2026 annonce un cas où les étoiles font passer le taux de clic de 2 à 5 % (ESTIMÉ, un seul cas annoncé, invérifiable). Le flux et les étoiles relèvent d'ecom-google ; ici on note seulement la compatibilité, lue sur la fiche de l'appli.
- Refusé : appli qui filtre les avis par note avant publication, ou qui renvoie les contents vers la plateforme publique et les autres vers un formulaire privé (procédé d'une appli vantée par le guide d'opérateur lu le 28/11/2026), import d'avis d'un autre vendeur (`expert-ecom/references/pratiques-refusees.md` §1).

## 4. Erreurs de montage fréquentes
- E-mail d'expédition programmé « 48 h après le paiement » : il annonce un colis qui n'est pas parti, et le client vérifie un suivi vide.
- Délai compté deux fois (déclencheur « livraison + 5 jours » et attente de 5 jours dans l'outil) : le script le signale (`_plus_`, `_jour_` dans le nom).
- Deux outils qui relancent le même panier pendant une migration (`outils-retention.md` §3).
- PayPal activé sans le message de service client ni le suivi transmis (`sav-retours-litiges.md` §6) : deux réglages à poser le jour de l'activation, pas après le premier litige.
- Flow activé sans envoi d'essai : chaque flow est testé une fois sur une adresse du propriétaire (lien, prix, désinscription) avant l'activation.
