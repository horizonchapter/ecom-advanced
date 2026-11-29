# Délivrabilité : que l'e-mail arrive en boîte de réception

À charger pour « mes e-mails tombent en spam », avant le premier envoi, à tout changement d'outil ou de domaine. Rédigé le 2026-11-28 (0.1.0). Toucher au DNS ou aux réglages du compte = geste du propriétaire ; l'agent prépare les valeurs et le chemin, il ne saisit ni clé ni mot de passe.

## 1. Pourquoi c'est la première chose
Un e-mail de commande ou d'expédition qui part en spam fabrique des « je n'ai aucune nouvelle », puis des contestations « non reçu » (15 € de frais chacune chez Shopify Payments France, `sav-retours-litiges.md` §4). La délivrabilité protège d'abord le transactionnel, ensuite le marketing.

## 2. Ce que les messageries exigent (règles datées)
- **Gmail, tous les expéditeurs** : SPF ou DKIM sur le domaine d'envoi, DNS direct et inverse valides, connexion TLS, taux de spam sous 0,3 % dans Postmaster Tools. **Au-delà de 5 000 messages par jour vers Gmail** : SPF ET DKIM, DMARC (la politique `p=none` suffit), alignement du domaine « De » avec SPF ou DKIM, désinscription en un clic (en-têtes List-Unsubscribe et List-Unsubscribe-Post) et lien visible dans le corps. La même page conseille de rester sous 0,1 %. VÉRIFIÉ (support.google.com/a/answer/81126, ouverte le 28/11/2026 ; en vigueur depuis le 01/02/2024 ; revérifier le 2027-05-28).
- **Yahoo** : exigences proches depuis 2024 ; **Microsoft (Outlook, Hotmail)** : exigences proches pour les gros expéditeurs depuis le 05/05/2025. ESTIMÉ (sources secondaires concordantes, recherche G du 28/11/2026 ; revérifier le 2027-05-28).
- Règle : même à 50 envois par jour, on règle tout comme un gros expéditeur dès le premier envoi ; les filtres anti-spam notent chaque domaine, quel que soit son volume (ESTIMÉ, consensus).

## 3. Réglages sur Shopify (le propriétaire fait, l'agent coche)
1. **Adresse d'expéditeur au domaine de la boutique** (contact@<domaine>), jamais une adresse gmail ou outlook. Avec une adresse gratuite, Shopify envoie d'ordinaire depuis son propre domaine authentifié et met l'adresse du marchand en réponse (ESTIMÉ, aide Shopify « Setting up your email » vue en résultat de recherche le 28/11/2026, à vérifier) : les e-mails de commande arrivent, mais au nom de Shopify, avec une marque peu reconnaissable pour le client, et une adresse gratuite de messagerie grand public en expéditeur échouerait au contrôle DMARC de Gmail ; le marketing ne peut pas être authentifié au nom de la boutique. Une boutique qui affiche une adresse gratuite (gmail, outlook) la remplace avant l'ouverture.
2. **Authentifier le domaine** : Paramètres > Notifications > E-mail de l'expéditeur > authentifier le domaine ; Shopify affiche des enregistrements CNAME (ils règlent à la fois SPF et DKIM), à coller chez le gestionnaire du domaine ; une coche verte confirme. ESTIMÉ (aide Shopify « Setting up your email » vue en résultat de recherche le 28/11/2026 ; nombre de CNAME variable, prendre ceux de l'admin ; chemin à vérifier, l'interface change). Domaine acheté chez Shopify : enregistrements posés automatiquement (ESTIMÉ, communauté).
3. **DMARC** : un enregistrement TXT `_dmarc.<domaine>` de forme `v=DMARC1; p=none; rua=mailto:<A_REMPLIR>` ; passer à `p=quarantine` seulement après 4 semaines de rapports sans échec d'un expéditeur légitime (HYPOTHÈSE d'opérateur).
4. **Un outil de plus = un domaine de plus à authentifier** (Klaviyo : sous-domaine d'envoi dédié, ESTIMÉ). Tant que l'enregistrement manque, l'outil n'envoie rien de marketing.
5. **Test** : envoi d'essai vers une adresse Gmail et une Outlook du propriétaire ; en-têtes « SPF : PASS, DKIM : PASS, DMARC : PASS » lus dans « afficher l'original ». Sans les 3 PASS, pas d'activation.

## 4. Seuils et gestes
| Indicateur (par envoi) | Vert | Alerte : on réduit et on cherche | Arrêt des campagnes |
|---|---|---|---|
| Plaintes (spam) | sous 0,1 % | 0,1 à 0,3 % | 0,3 % et plus (VÉRIFIÉ, Google) |
| Désinscriptions | sous 0,3 % | 0,3 à 0,5 % | au-dessus de 0,5 % deux envois de suite (ESTIMÉ, repère d'opérateurs) |
| Rebonds durs | sous 1 % | 1 à 2 % | au-dessus de 2 % : liste à nettoyer avant tout envoi (ESTIMÉ) |
Le script `scripts/retention.py taux` calcule ces trois taux depuis le rapport de l'outil (états « vert », « ALERTE », « ROUGE » = les trois colonnes ; pour les désinscriptions, ROUGE sur deux envois de suite = arrêt). **Sous 1 000 envois, les taux ne se lisent pas** : on juge le nombre absolu par envoi (plaintes : 1 = lire la cause, 2 = alerte, 3 = arrêt ; désinscriptions : 3 = alerte, 6 = arrêt ; rebonds durs : 10 = alerte, 20 = arrêt), et le script rend « VOLUME INSUFFISANT » à la place d'un faux ROUGE (planchers HYPOTHÈSE d'opérateur, `mesure-suivi.md` §2). Postmaster Tools de Google (gratuit) se branche quand le volume quotidien le permet (ESTIMÉ).

## 5. Hygiène de liste
- Jamais de liste achetée, louée ou importée sans consentement : illégal (`legal-email-sms.md` §1) et ruine la réputation du domaine.
- Montée en charge (HYPOTHÈSE) : commencer par les inscrits des 30 derniers jours qui ont cliqué, puis ouvrir au reste de la liste sur 2 à 4 semaines.
- Extinction des inactifs au clic (`flows-email.md` C4).
- Double confirmation (double opt-in) pour les inscriptions hors achat : Paramètres > Notifications > Notifications client > Confirmation marketing client (VÉRIFIÉ, help.shopify.com « Collecting customer contact information », ouverte le 28/11/2026). Elle n'est pas exigée en France (ESTIMÉ, la CNIL demande un accord univoque), mais elle filtre les fausses adresses.

## 6. Diagnostic « mes e-mails tombent en spam », dans l'ordre
1. Expéditeur gratuit ou domaine non authentifié ? Corriger d'abord (§3).
2. SPF, DKIM, DMARC en PASS sur un envoi d'essai ?
3. Plaintes ou rebonds au-dessus des seuils du §4 ? Couper les envois aux non-cliqueurs de 90 jours.
4. Contenu : objet en majuscules ou rafale de « ! », une seule grosse image sans texte, lien raccourci, « Re: » trompeur : à retirer (`expert-ecom/references/copy/titres-et-formules.md` §5).
5. Fréquence montée trop vite : revenir au rythme du §2 de `campagnes-segments.md`.
Erreur de débutant : changer d'outil pour « repartir à zéro ». La réputation suit le domaine, pas l'outil.
