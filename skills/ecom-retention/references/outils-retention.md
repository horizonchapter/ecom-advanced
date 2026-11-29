# Outils de rétention : lequel, quand changer, combien

À charger pour « Klaviyo ou Shopify Email ? » et avant toute appli d'e-mail, de SMS, d'avis ou de fidélité. Rédigé le 2026-11-28 (0.1.0). Règle d'achat commune : `expert-ecom/references/outils-couts.md` §1 (gratuit d'abord, un outil = un gain mesuré, tout achat = accord du propriétaire pour CET achat). L'agent ne crée aucun compte et ne lance aucun essai qui demande une carte.

## 1. Prix lus le 28/11/2026 (relire la page le jour de la décision)
- **Shopify Messaging** (nom affiché par l'aide Shopify pour l'ancien Shopify Email) : 10 000 e-mails gratuits par mois calendaire sur les plans Basic, Grow, Advanced et Plus, au-delà 1 $ par tranche de 1 000 jusqu'à 300 000, 0,65 $ au-delà, 0,55 $ au-delà de 750 000. VÉRIFIÉ (help.shopify.com, « Shopify Messaging cost », ouverte le 28/11/2026, page non datée ; revérifier avant usage).
- **Klaviyo gratuit** : jusqu'à 250 profils actifs et 500 envois d'e-mail mensuels, avec 5 $ de crédit mensuel de messages mobiles. **Klaviyo E-mail** : 20 $ par mois pour 500 profils actifs et 5 000 e-mails. VÉRIFIÉ (klaviyo.com/pricing, ouverte le 28/11/2026, page non datée, prix en dollars hors taxes).
- **Applis d'avis** : l'appli gratuite Shopify Product Reviews a été retirée (ESTIMÉ, 2023 à 2024 selon les sources) ; une appli d'avis au plan gratuit est donc nécessaire pour A5 (Judge.me ou équivalent, plan gratuit annoncé par l'éditeur, ESTIMÉ, 28/11/2026 ; choix et conditions : `execution-shopify.md` §3). Installation et acceptation des conditions = le propriétaire.
- **Applis de fidélité, d'après-paiement, de suivi de colis** : prix INCONNU dans ce skill (voir ecom-page-produit et ecom-offre pour les applis de page ; suivi à la marque : `execution-shopify.md` §2 bis).
- **Veille** : les applis installées par une boutique concurrente qui vend (suivi de colis, upsell, avis, SMS) se lisent avec un outil de veille ou dans le code de ses pages (ESTIMÉ, vidéo de démonstration d'un outil payant lue le 28/11/2026) ; c'est une idée de pile à tester, jamais une preuve qu'elle rapporte. Outil de veille payant = accord du propriétaire.
Lecture d'opérateur : le plan gratuit de Klaviyo (500 e-mails par mois) ne tient même pas les flows de la phase A d'une boutique qui vend ; Shopify Messaging, si.

## 2. Choix
- **Phase A et B** : Shopify Messaging, les notifications client, Shopify Flow, Shopify Forms et Shopify Inbox (paiement et panier abandonnés, bienvenue, après achat : modèles présents dans Marketing > Automatisations, ESTIMÉ, liste à lire dans l'admin). Coût : 0 € à ce volume. Quel outil pour quel flow, et le repli quand le statut « livré » ne remonte pas : `execution-shopify.md` §2.
- **Passer à un outil payant (Klaviyo ou autre) quand les trois sont vrais** (HYPOTHÈSE d'opérateur) : (1) un besoin que le natif ne fait pas, écrit en une ligne (navigation abandonnée fine, segment par comportement, SMS dans le même outil, test A/B de flow) ; (2) au moins 1 000 contacts consentants ou 100 commandes par mois ; (3) le gain estimé en euros par mois dépasse 3 fois l'abonnement, calculé avec le RPR mesuré.
- **Comparer d'autres outils** (Brevo, Omnisend...) : non comparés ici, INCONNU. Une comparaison se fait sur le prix au nombre de contacts réel, l'authentification du domaine, la gestion du consentement et des pixels (`legal-email-sms.md` §3).

## 3. Migration (quand le propriétaire a dit oui)
1. Exporter les contacts AVEC leur statut de consentement et sa date ; aucun contact non consentant importé comme abonné.
2. Authentifier le nouveau domaine d'envoi avant tout envoi (`delivrabilite.md` §3).
3. Recréer les flows, puis couper les anciens le même jour : jamais deux outils qui relancent le même panier.
4. Garder l'ancien outil en lecture 30 jours pour comparer le RPR.

## 4. Applis à refuser avant la première vente
Fidélité à points, SMS payant, plan payant d'une appli d'avis (le plan gratuit suffit), « boost de conversion » par faux compteur ou fausses notifications d'achat (pratiques refusées), outil d'e-mail payant quand le natif suffit. Raison : coût fixe sans ventes à protéger (`expert-ecom/references/erreurs-debutant.md`, erreur 11).
