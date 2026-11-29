# SMS : quand, comment, combien

À charger dès que le mot SMS apparaît. Rédigé le 2026-11-28 (0.1.0), complété le même jour (0.1.1, recherches H et J). Verdict par défaut : pas de SMS marketing la première saison ; le SMS se gagne sur des chiffres.

## 1. Droit
- Consentement préalable pour un particulier, ou exception client existant, comme l'e-mail (VÉRIFIÉ, cnil.fr, page du 10/06/2026). Case SMS dédiée, distincte de la case e-mail (`legal-email-sms.md` §4).
- Mention « STOP » (ou équivalent gratuit) à la fin de chaque SMS marketing : ESTIMÉ (pratique des opérateurs et de la charte AF2M, texte non ouvert). Règle : toujours présente ; le script `retention.py flows` refuse un SMS marketing sans elle.
- Horaires : la charte « Business Messaging » 2026 de l'AF2M, applicable au 01/03/2026, garde la plage 8 h - 21 h 30, conseille du lundi au samedi et accepte, sans le conseiller, l'envoi le dimanche et les jours fériés ; les messages fonctionnels (livraison, authentification) ne sont pas concernés. ESTIMÉ (presse spécialisée, The Media Leader, lue en résultat le 28/11/2026 ; charte non ouverte ; revérifier le 2027-03-01).
- **Règle prudente** : lundi au samedi, 10 h - 20 h, jamais le dimanche ni un jour férié. Le script signale tout envoi hors de cette plage et refuse un envoi hors 8 h - 21 h 30.

## 2. Usages, du plus rentable au moins rentable (HYPOTHÈSE d'opérateur)
1. Suivi de livraison (fonctionnel) : réduit les « où est mon colis » ; seulement si l'outil le fait sans abonnement.
2. Paiement abandonné du lot le plus cher, un seul SMS, 1 à 4 h après l'abandon, contact consentant.
3. Annonce rare : ouverture de saison, date limite de Noël vraie.
Refusé : plusieurs SMS en quelques heures avec une remise qui monte (pratique de formation écartée : plaintes, coût, client dressé à attendre).
Repère lu et écarté (guide d'opérateur et sous-page SMS, lus le 28/11/2026, ESTIMÉ, cadence d'auteur) : 4 SMS de panier abandonné, à 10 min, puis 4 h, 6 h et 14 h après le précédent, avec une remise de 10 % à 20 % sur tout le site. Calcul : un abandon à 18 h donne des SMS à 18 h 10, 22 h 10 et 4 h 10, deux hors de la plage du §1 ; la cadence ne tient donc qu'avec un report au créneau autorisé suivant, que l'outil doit savoir faire. Retenu : notre usage 2 (un SMS, consentement SMS coché, dans la plage prudente), un deuxième seulement après mesure en phase B.

## 3. Coût et seuil de rentabilité
- Prix par SMS vers la France : INCONNU au 28/11/2026 pour Klaviyo dans son nouveau système de prix (recherche G : ancien système à 7 crédits par SMS France contre 1 aux États-Unis, VÉRIFIÉ via l'aide Klaviyo citée ; environ 75 $ les 1 000 SMS France, ESTIMÉ, guide tiers). Le prix réel se lit sur la page de l'outil le jour de la décision.
- Rentable si : (commandes récupérées x CM2 par commande) > (SMS envoyés x prix par SMS) + abonnement. Avant données : estimer les commandes récupérées au plus bas (HYPOTHÈSE : 1 % des destinataires) et refuser si le calcul ne passe pas.
- Poids annoncé : le guide d'opérateur lu le 28/11/2026 dit avoir tiré 188 000 $ de CA des SMS en 12 mois sur une boutique, soit 8,3 fois leur coût (ESTIMÉ, annoncé par l'auteur, invérifiable, boutique d'un autre volume) : un ordre de grandeur, jamais une prévision.
- Seuil de mise en route proposé : 100 commandes et un taux de paiement abandonné connu (HYPOTHÈSE). Tout abonnement ou recharge de crédits SMS = accord du propriétaire (interdit de l'agent).

## 4. Écrire un SMS
- 160 caractères au plus pour un SMS simple (au-delà, il compte double, ESTIMÉ selon les outils) ; accents et emojis peuvent réduire la limite (ESTIMÉ).
- Nom de la marque en premier, une seule idée, un lien, « STOP » à la fin.
- Même prix, même délai, même promesse que la page ; aucun faux chrono.
