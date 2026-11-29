# Erreurs de débutant, classées par coût

À charger pour le bilan d'un test, le plan d'un débutant, « pourquoi je ne gagne rien alors que je vends », « qu'est-ce que je fais de travers » (vue d'ensemble du business ; une pub précise qui ne marche pas = ecom-ads, une page qui ne convertit pas = ecom-page-produit). Chaque erreur a son skill de contrôle. Rédigé le 2026-11-28, complété le 2026-11-28 ; synthèse des recherches A à J (`SOURCES.md`), en nos mots ; plusieurs entrées recoupent les erreurs classiques des formations (origine dans `SOURCES.md`), reformulées, chiffrées à notre plafond et complétées.

## 1. Celles qui ferment la boutique ou le compte
1. Faux avis, faux stock, faux chrono, contenus récupérés : amende, compte pub fermé, retrait. Contrôle : `pratiques-refusees.md`, tous les skills.
2. Scaler avec un prestataire de paiement neuf, un SAV absent et un délai non tenu : chargebacks, fonds bloqués. Contrôle : expert-ecom (tableau), ecom-retention.
3. Ouvrir un nouveau compte (Merchant Center, pub, paiement) après une suspension : fermeture en cascade. Contrôle : ecom-google, ecom-ads.
4. Vendre un produit réglementé (protection, jouet, cosmétique) sans documents. Contrôle : `legal-vente-fr.md` §4, ecom-recherche-produit.
5. Ignorer la TVA du flux d'import ou l'opérateur GPSR : redressement ou retrait. Contrôle : expert-ecom.

## 2. Celles qui brûlent le budget
6. Lancer la pub sans CPA maximal complet (droits, paiement, retours, cotisations oubliés). Contrôle : `economie-unitaire.md`, ecom-ads porte économie.
7. Tester avec trop peu (10 € par jour, 1 ou 2 créas) puis conclure ; ou conclure « ça marche » sur 2 ventes. Contrôle : ecom-ads (puissance du test).
8. Juger sur une journée, modifier pendant le test (budget, offre, ciblage). Contrôle : ecom-ads.
9. Doubler le budget d'un coup ; monter tous les jours sans nouvelle gagnante. Contrôle : ecom-ads scaling.
10. Juger au ROAS affiché par la plateforme au lieu du MER et des ventes Shopify. Contrôle : expert-ecom P&L.
11. Payer des outils et applis avant la première vente (espionnage, e-mail payant, SMS, fidélité, avis). Contrôle : `outils-couts.md`.
12. Ignorer la trésorerie et dépenser tout en pub. Contrôle : `tresorerie.md`.
13. Prendre les budgets et seuils d'une formation (2 000 ou 5 000 € de trésorerie, 50 à 100 € par jour, ROAS 1,3) pour des règles à 150 €. Contrôle : expert-ecom règle 8, `tresorerie.md` §2 règle 9.
13 bis. Citer un cas chiffré de formation sans le recalculer (profit sans TVA ni cotisations, total arrondi vers le haut). Contrôle : `economie-unitaire.md` §7.
13 ter. Lancer un A/B test sans le volume qui permet de conclure, ou comparer deux périodes différentes. Contrôle : `economie-unitaire.md` §7 (`pnl.py --ecart`).

## 3. Celles qui font perdre des semaines
14. Se former ou chercher le produit parfait sans rien tester.
15. Choisir un produit parce qu'il est drôle ou joli, sans preuve de demande payée. Contrôle : ecom-recherche-produit.
16. Lancer un produit jamais tenu en main ; afficher le délai du fournisseur. Contrôle : ecom-recherche-produit (porte échantillon).
17. Changer de niche toutes les deux semaines (rester au moins 3 mois sur une niche, repère de formation, ESTIMÉ).
18. Oublier la saison : lancer un produit d'hiver en décembre sans plan pour l'été. Contrôle : ecom-recherche-produit (saisonnalité).
19. Écrire la page avant l'étude de cible ; écrire avec ses mots au lieu de ceux du client. Contrôle : ecom-etude-cible, `copy/`.
20. Empiler offre neuve, page neuve et créa neuve dans le même test : rien n'est lisible. Contrôle : ecom-offre, ecom-ads.
21. Croire le CA, le trafic ou la dépense estimés des outils d'espionnage (la dépense dépend d'un CPM supposé ; le trafic des petites boutiques qui montent est souvent sous-estimé). Contrôle : ecom-recherche-produit.
21 bis. Lancer en Europe un produit prouvé seulement aux États-Unis : la demande n'y est pas encore « éduquée ». Contrôle : `carte-a-z.md` porte 1 (preuve dans le pays visé).
21 ter. Créer le compte pub avec le mauvais fuseau ou la mauvaise devise : il faut un nouveau compte. Contrôle : `carte-a-z.md` porte 8.

## 4. Celles qui coûtent des ventes chaque jour
22. Rupture entre la pub et la page (autre scène, autre offre, autre ton). Contrôle : ecom-page-produit.
23. Mettre une promo ou un prix dans le titre Google, prix différents entre flux et page. Contrôle : ecom-google.
24. Remise à chaque relance e-mail. Contrôle : ecom-retention.
25. Client inquiet sans réponse 48 h : il ouvre un litige pour une commande de 15 € ; réclamation PayPal sans réponse sous 10 jours : perdue d'office. Contrôle : ecom-retention, `tresorerie.md` §4.
26. Pas de SPF, DKIM, DMARC : les e-mails de commande en spam, puis « jamais eu de nouvelles ». Contrôle : ecom-retention.
27. Nom de marque déposé trop tard ou ® affiché sans enregistrement. Contrôle : ecom-marque.
28. Déléguer toute la connaissance du client à une IA : la lire soi-même. Contrôle : `copy/protocole-ia.md`.

## 5. Celles d'un deuxième produit ou d'une autre boutique (ajoutées le 2026-11-28, test de généricité)
29. Reprendre le plafond, le marché, le fournisseur ou le statut fiscal d'un autre projet ou d'un exemple : le verdict ne dit plus rien du produit. Contrôle : `parametres-projet.md`.
30. Vendre un produit à régime propre (cosmétique, électrique, lampe, jouet, bougie) avant d'avoir lu les documents du fournisseur : retrait du marché, amende, compte de paiement gelé. Contrôle : `reglementation-par-type.md`.
31. Forcer un lot de 2 sur un produit qu'on ne possède qu'une fois (harnais, lampe, appareil) : la carte présélectionnée ne se vend pas, la page paraît incohérente. Contrôle : ecom-offre (palier composition).
32. Livrer un deuxième pays « parce que c'est la même langue » sans fiche (TVA au-delà du seuil OSS, moyen de paiement local, délai) : marge fausse et paniers abandonnés. Contrôle : `marche-pays.md` §4 bis.
33. Juger un produit de plus de 100 € sur un test de pub froide de quelques centaines d'euros : le CPA central dépasse souvent le prix, le test ne peut que « perdre ». Contrôle : `porte2.py` (alerte), ecom-ads.
