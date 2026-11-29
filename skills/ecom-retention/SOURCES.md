# Sources

Public and official sources only: laws, platform documentation, public studies and open web pages, each read and dated by the author of the skill. Every rule in the skill carries its own label (VÉRIFIÉ, ESTIMÉ, HYPOTHÈSE, INCONNU) and its date, so a reader can check a rule at the source.

Format: source | type | read on | idea taken (own words) | where in the skill | label.

+ practitioner material reworded into rules (no copied text). The anti-copy check found no run of 8 identical words between the skills and the written material they were built from.

| Source | Type | Read on | Idea taken | Where | Label |
|---|---|---|---|---|---|
| cnil.fr, prospection par courrier électronique et SMS (page du 10/06/2026) | officielle | 2026-11-28 | consentement, exception client existant, mentions, réponse sous un mois | legal-email-sms §1, §2 ; sms §1 | VÉRIFIÉ |
| cnil.fr, recommandation pixels (14/04/2026) et FAQ (22/07/2026) | officielle | 2026-11-28 | pixel = traceur, exemptions, relance de panier promotionnelle, ancien stock d'adresses | legal-email-sms §3 ; flows-email §2 | VÉRIFIÉ |
| support.google.com/a/answer/81126 | officielle | 2026-11-28 | exigences Gmail, seuils 0,1 % et 0,3 % | delivrabilite §2, §4 | VÉRIFIÉ |
| help.shopify.com, Shopify Messaging cost | officielle | 2026-11-28 | 10 000 e-mails gratuits, prix au-delà | outils-retention §1 | VÉRIFIÉ |
| help.shopify.com, Collecting customer contact information | officielle | 2026-11-28 | cases de consentement, présélection par région, double confirmation | legal-email-sms §4 ; delivrabilite §5 | VÉRIFIÉ |
| help.shopify.com, Setting up your email (en résultat de recherche) | officielle | 2026-11-28 | authentification du domaine par CNAME, DMARC à part | delivrabilite §3 | ESTIMÉ |
| help.shopify.com, Chargebacks and inquiries ; Responding to chargebacks | officielle | 2026-11-28 | 15 € en France, demande d'information contre contestation, 7 à 21 jours | sav-retours-litiges §4 | VÉRIFIÉ (remboursement des frais : INCONNU) |
| Communauté Shopify (automatisation de paiement abandonné, champ « À ») | tierce | 2026-11-28 | envoi par défaut aux abonnés marketing | flows-email §2 | ESTIMÉ |
| klaviyo.com/pricing | officielle | 2026-11-28 | plan gratuit et plan E-mail | outils-retention §1 | VÉRIFIÉ |
| Fiche Visa VAMP 2025 et prestataires (Chargebacks911, PayPal Braintree) | tierce | 2026-11-28 | 1,5 % et 1 500 événements en Europe au 01/04/2026 ; 0,9 % chez deux prestataires | sav-retours-litiges §5 | ESTIMÉ (contradiction 1,5 % contre 0,9 %) |
| Recherches Mastercard ECM | tierce | 2026-11-28 | seuils 2026 non confirmés | sav-retours-litiges §5 | INCONNU |
| The Media Leader, charte AF2M 2026 | tierce (presse) | 2026-11-28 | 8 h - 21 h 30, dimanche toléré, fonctionnel exclu | sms §1 | ESTIMÉ |
| Articles sur la fonction de rétractation (economie.gouv.fr en extrait, cabinets) | officielle et tierce | 2026-11-28 | renvoi vers `expert-ecom/references/legal-vente-fr.md` §2 | sav-retours-litiges §3 | ESTIMÉ |
| help.shopify.com, Reasons for a chargeback or inquiry | officielle | 2026-11-28 | motifs, pièces, pas de remboursement après ouverture d'une contestation | sav-retours-litiges §4 | VÉRIFIÉ |
| help.shopify.com, Shopify Payments refunds (en résultat de recherche) | officielle | 2026-11-28 | frais de carte d'origine non rendus au remboursement | sav-retours-litiges §4 | ESTIMÉ |
| help.shopify.com, Shopify Flow « Fulfillment event created » | officielle | 2026-11-28 | déclencheur limité aux expéditions de services tiers, statuts dont « livré » | execution-shopify §1 | VÉRIFIÉ |
| Communauté Shopify et aide Judge.me (statut livré, déclencheurs de Messaging, retrait de Product Reviews) | tierce | 2026-11-28 | « livré » remonte mal, déclencheur par défaut « expédiée », appli d'avis retirée | execution-shopify §1, §3 ; outils-retention §1 | ESTIMÉ |
| apps.shopify.com Judge.me, comparatif Omnisend | tierce | 2026-11-28 | plan gratuit d'avis | execution-shopify §3 | ESTIMÉ |
| apps.shopify.com Shopify Inbox (en résultat de recherche) | officielle | 2026-11-28 | appli gratuite de messages | sav-retours-litiges §1 | ESTIMÉ |
| Pages d'aide PayPal « Délais de signalement des litiges », « Protection des achats » (en résultat, ouverture en 403) ; guide Justifit | officielle et tierce | 2026-11-28 | 180 jours, 20 jours, attente de 7 jours ; 10 jours vendeur (tiers) | sav-retours-litiges §6 | ESTIMÉ |
| Documentation Stripe et Adyen, journal des changements Shopify (3-D Secure) | tierce | 2026-11-28 | transfert de responsabilité pour fraude, limites | sav-retours-litiges §4 | ESTIMÉ |
| Baymard, taux d'abandon de panier (en résultat de recherche) | tierce | 2026-11-28 | environ 70 % en moyenne de 50 études | mesure-suivi §1 | ESTIMÉ |
| paypal.com/uk/brc/article/how-to-improve-customer-service-with-a-personalised-message (article du 08/09/2022) | officielle | 2026-11-28 | message vu par l'acheteur avant le litige, chemin du réglage | sav §6, legal-email-sms §8 | VÉRIFIÉ |
| Page d'aide PayPal en français sur les réponses aux litiges (extrait de recherche, ouverture en 403) | officielle | 2026-11-28 | réponse du vendeur sous 10 jours | sav §6 | ESTIMÉ |
| Fiches App Store Shopify d'applis de synchro du suivi PayPal ; fil de la communauté PayPal | tierce | 2026-11-28 | pas de synchro native trouvée, applis souvent payantes | sav §6 | INCONNU (natif), ESTIMÉ (applis) |
| legifrance.gouv.fr, art. L221-23 du Code de la consommation (version en vigueur depuis le 28/05/2022), ouvert | officielle | 2026-11-28 | essai permis, seule la perte de valeur au-delà est due, information préalable exigée, coût du retour | sav §3, flows-email §6 | VÉRIFIÉ |
| legifrance.gouv.fr, annexe à l'article R221-3 (version du 19/06/2026), ouverte | officielle | 2026-11-28 | accusé de réception de la rétractation en ligne : support durable, contenu, date et heure | flows-email §3 (A1c) | VÉRIFIÉ |
| french-business-law.com, reproduction de l'art. L221-13 (extrait de recherche, page non ouverte) | tierce | 2026-11-28 | remplacée par la ligne Légifrance ci-dessous | - | remplacé |
| legifrance.gouv.fr, art. L221-13 (LEGIARTI000044563210, version en vigueur depuis le 28/05/2022), ouvert | officielle | 2026-11-28 | confirmation sur support durable, délai raisonnable, au plus tard à la livraison, informations de L.221-5 et formulaire type | flows-email §3 (A1), legal §8 | VÉRIFIÉ |
| legifrance.gouv.fr, art. L221-5 (version en vigueur depuis le 19/06/2026, ordonnance 2026-2), ouvert | officielle | 2026-11-28 | informations précontractuelles : garanties légales (5°), médiateur (6°), rétractation, formulaire et fonction en ligne (7°), frais de renvoi (8°) | flows-email §3, sav §2, §3 | VÉRIFIÉ |
| legifrance.gouv.fr, art. L221-18 (version du 01/07/2016), ouvert | officielle | 2026-11-28 | commande en plusieurs colis : délai de rétractation depuis la réception du dernier | sav §2, flows-email A1 | VÉRIFIÉ |
| legifrance.gouv.fr, art. L217-7, L217-10, L217-11 (versions du 01/10/2021), lus dans la page de la section | officielle | 2026-11-28 | présomption de défaut 24 mois, mise en conformité sous 30 jours, sans frais | sav §2, flows-email A1 | VÉRIFIÉ |
| help.shopify.com « Shopify Payments reserves », ouverte | officielle | 2026-11-28 | réserve fixe ou en %, raisons (contestations, délais longs, pic de ventes), lecture dans Finances > Versements, appel par e-mail | sav §4 | VÉRIFIÉ |
| legifrance.gouv.fr, Code de la consommation, art. L.121-20 (version du 01/07/2016), lu dans la page du code | officielle | 2026-11-28 | loterie publicitaire interdite seulement si déloyale | legal-email-sms §4, §8 | VÉRIFIÉ |
| legifrance.gouv.fr, loi n° 2004-575, art. 20 (version du 05/01/2008) | officielle | 2026-11-28 | publicité en ligne identifiable, annonceur identifiable | legal-email-sms §2 bis, §8 | VÉRIFIÉ |
| LCEN art. 21 et L.34-5 CPCE dernier alinéa (commentaires et réponse ministérielle en résultat de recherche) | tierce | 2026-11-28 | offres et jeux identifiables ; identité et objet non trompeurs | legal-email-sms §2 bis | ESTIMÉ (textes non ouverts) |
| legifrance.gouv.fr, Code civil art. 1641 à 1649 (section lue) | officielle | 2026-11-28 | vices cachés : garantie, restitution ou réduction, 2 ans depuis la découverte | flows-email A1, sav §2 | VÉRIFIÉ |
| service-public.gouv.fr F10485 (vérifiée le 01/01/2026) | officielle | 2026-11-28 | remboursement sous 14 jours, report, même moyen, port, majorations (L.221-24, L.242-4) | sav §2 et §3, flows-email A1d | VÉRIFIÉ |
| entreprendre.service-public.gouv.fr F33338 (vérifiée le 16/10/2026) | officielle | 2026-11-28 | médiateur inscrit, informations, gratuité, réclamation écrite d'abord, amende | flows-email A1, sav §2 | VÉRIFIÉ |
| cnil.fr, FAQ cookies et autres traceurs | officielle | 2026-11-28 | relance de panier par e-mail = traceurs soumis au consentement ; refus aussi simple ; 6 mois | legal-email-sms §3 bis, flows-email §2 | VÉRIFIÉ ; lignes directrices du 29/04/2026 ESTIMÉ |
| douane.gouv.fr « Petits colis : ce qui change » ; fiche « Réglementation sur le guichet unique de TVA ou IOSS » (02/06/2021) | officielle | 2026-11-28 | droit de 3 € par catégorie depuis le 01/07/2026, frais de 2 € depuis le 01/11/2026, jamais réclamés à un particulier ; IOSS | sav §2, legal §8 | VÉRIFIÉ |
| docs.stripe.com « Codes de motif du litige » | tierce (prestataire) | 2026-11-28 | codes Visa 10.4, 13.1, 13.3, 13.6, 12.6.1, 13.2 ; Mastercard 4837, 4855, 4853, 4860, 4834, 4841 | sav §4 | VÉRIFIÉ (source secondaire) |
| help.shopify.com « Self-serve returns », « Fraud analysis » | officielle | 2026-11-28 | retours demandés par le client depuis sa commande ; Flow pour les commandes à risque | execution-shopify §2, sav §4 | VÉRIFIÉ (chemins et modèle Flow : ESTIMÉ) |
| Règlement (CE) n° 1223/2009 (EUR-Lex, ouverture sans texte lisible) | officielle | 2026-11-28 | personne responsable UE, effets indésirables graves | sav §2 | ESTIMÉ (texte non lu) |

- references/marches.md et niches.md (2026-11-28) : pages ouvertes : hlc.com (bouton de rétractation, VÉRIFIÉ source secondaire) ; extraits de recherche non ouverts : cabinets sur l'annulation de la règle d'abonnement de la FTC (8 juillet 2025) et la règle sur les avis, CRTC sur CASL, ESTIMÉ ; amendes : lois, ESTIMÉ. Reformulé.
