# Refus, avertissements, suspensions : lire, corriger, sortir

Chargé pour « mon produit est refusé sur Google », « compte Merchant suspendu », « compte Google Ads suspendu », un avertissement reçu, et pour la routine de contrôle d'un compte en ligne. Rédigé le 2026-11-28, complété au tour 2 (Google Ads suspendu, §2 bis) ; revérifier le 2027-05-28.

## 1. Trois niveaux, trois réponses
- **Produit refusé** (un produit ne diffuse plus) : le motif est dans les diagnostics du produit. On corrige la donnée ou la page, puis le produit est réexaminé à la prochaine synchronisation ou sur demande. Gravité : locale.
- **Avertissement** (le compte entier est menacé, avec une date) : Google prévient au moins 7 jours avant une suspension pour une offre indisponible, une image manipulée ou une allégation non fiable (VÉRIFIÉ, support.google.com/merchants/answer/6150127, lu le 2026-11-28). On traite le jour même, avant toute autre tâche.
- **Compte suspendu** : plus rien ne diffuse, fiches gratuites comprises. Le motif est souvent large (« représentation trompeuse ») et sans détail.

## 2. Du symptôme à la cause (si X alors Y)
- Si « prix non concordant » : une variante, une remise automatique ou un prix « comparé » donne un autre prix que la page, ou le lien `?variant=` ouvre le lot présélectionné au lieu de la variante annoncée (`merchant-center.md` §2, point 11) ; corriger dans Shopify ou le thème, jamais dans Merchant Center seul (sauf la règle de flux qui neutralise un barré de lot décidé, `flux-produit.md` §5).
- Si « disponibilité non concordante » : stock Shopify faux ou produit sans stock chez le fournisseur ; mettre le stock réel.
- Si « valeur incorrecte [identifier exists] » : Google pense qu'un code existe ; chercher le vrai GTIN auprès du fournisseur ou retirer le produit (`flux-produit.md` §4).
- Si « GTIN non valide » : clé de contrôle, longueur ou préfixe ; repasser `scripts/controle_flux.py`.
- Si « image refusée » : texte, logo ajouté, filigrane, bordure ou image trop petite ; refaire l'image principale (`merchant-center.md` §5).
- Si « page de destination inaccessible » : mot de passe, blocage de pays ou de robots, redirection ; ouvrir la page en navigation privée depuis un autre réseau.
- Si « allégation non fiable » : une promesse sans preuve dans le titre, la description ou l'image ; la retirer partout, pas seulement dans le flux.
- Si « représentation trompeuse » : repasser TOUTE la grille de `merchant-center.md` §2 ; dans les témoignages, les causes les plus citées sont l'identité incomplète, des politiques absentes ou contradictoires, un délai caché et des prix différents (ESTIMÉ, forums Shopify, Search Engine Land, Feedonomics, lus en résultats le 2026-11-28).
- Si refus en série juste après une promo : promo écrite dans le titre ou l'image, ou prix soldé sans dates ; retirer, puis `sale_price` daté.
- Si suspension « comptes associés » : un compte lié (même e-mail, même moyen de paiement, même gestionnaire) est suspendu ; Google a une page d'aide dédiée (« Linked account suspension », 13030286, titre lu en résultat, contenu non ouvert : ESTIMÉ).

## 2 bis. Google Ads suspendu (compte neuf surtout)
Règles lues sur support.google.com/adspolicy/answer/13704200 (paiement et facturation, ouverte le 2026-11-28, VÉRIFIÉ) et support.google.com/google-ads/answer/9841640 (vue d'ensemble, lue le 2026-11-28, VÉRIFIÉ).
| Symptôme | Cause | Geste du propriétaire (l'agent prépare) |
|---|---|---|
| Annonces en pause, demande de confirmer le moyen de paiement (code, petit paiement ou pièce) | activité de paiement jugée suspecte ; pause temporaire, pas encore une suspension | répondre à la demande, sur le même moyen de paiement, dans les 30 jours ; seul un administrateur relance le compte |
| Compte suspendu « paiement suspect » | même cause, non levée | vérification du paiement demandée par Google, puis UN recours, une fois la vérification faite ; un recours à la fois, plusieurs recours pour la même suspension peuvent ne pas être traités, et un abus suspend les recours 7 jours |
| Compte suspendu « solde impayé » | facture ou prélèvement refusé, doute sur les paiements à venir | payer le solde depuis le compte (encore possible quand il est suspendu), puis UN recours (procédure « factures impayées », aide 3292269, titre vu en résultat, ESTIMÉ) |
| Rejet de débit demandé à la banque sur un débit Google réel | litige bancaire = motif de suspension | ne jamais contester un débit réel ; une erreur de facturation passe par l'assistance de facturation |
| « Contournement des systèmes » | nouveau compte après une suspension, comptes liés, données ou site maquillés pour l'examen | violation grave : pas de recours utile sans changement réel ; aucun nouveau compte |
Conduite : ne pas changer de carte en boucle ni en ajouter plusieurs pour « débloquer » (chaque carte refusée s'ajoute à l'historique, ESTIMÉ, forums d'opérateurs) ; ne jamais recréer de compte : les comptes qui partagent un e-mail, un moyen de paiement ou un compte administrateur sont suspendus avec lui, et un nouveau compte créé par l'annonceur suspendu l'est aussi (VÉRIFIÉ, 13704200). Le compte suspendu reste lisible : on y lit le motif et sa date, notés dans le journal de la boutique avec la carte utilisée et la date du premier débit. Prévention sur un compte neuf : une seule carte au nom de l'entreprise individuelle, même nom et adresse que la validation de l'annonceur (`google-ads-petit-compte.md` §9), pas de code promotionnel acheté ni cumulé (motif cité par 13704200).

## 3. Sortir d'une suspension (ordre exact)
1. Ne rien créer de neuf. Chez Google Ads, les comptes liés à un compte suspendu peuvent l'être aussi, un nouveau compte peut être suspendu à son tour, et contourner les systèmes est une violation grave après laquelle on ne peut plus annoncer (VÉRIFIÉ, support.google.com/google-ads/answer/9841640, lu le 2026-11-28). Même logique côté Merchant Center (ESTIMÉ). Un second compte est refusé (`expert-ecom/references/pratiques-refusees.md` §4).
2. Lire le motif exact et sa date dans Merchant Center ; noter, dans le journal de la boutique, la date, le motif et l'état du site ce jour-là (captures).
3. Corriger tout le site, pas seulement le point nommé : grille complète, pages légales relues, flux repassé au script.
4. Attendre que la correction soit en ligne (vérifiée en navigation privée), puis UNE demande de réexamen, faite par le propriétaire. Plusieurs demandes ratées allongent l'attente entre deux demandes (environ 7 jours après un second refus, ESTIMÉ, documentation WooCommerce et forum Shopify, 2026-11-28).
5. Si le motif reste flou après correction : contacter l'assistance Merchant Center (geste du propriétaire), avec la liste datée des corrections.
6. Pendant la suspension : aucun budget Google, et le plan bascule sur les autres canaux.

## 4. Routine d'un compte en ligne
- Chaque jour où un prix ou un stock a bougé, et chaque matin d'une solde, 5 minutes : nouveaux produits refusés ou limités ; problèmes triés par nombre de produits touchés, le plus gros d'abord (une correction en lève souvent beaucoup) ; prix changés la veille identiques au site ; les 10 produits qui font les ventes approuvés et en stock (ESTIMÉ, routine d'agence lue le 2026-11-28, adaptée).
- Chaque semaine : termes de recherche (négatifs à ajouter, mots à reprendre dans les titres), part d'impressions des produits qui vendent, avis.
- Avant une solde ou une fête : zéro refus sur les produits qui vendent une semaine avant ; données produit (prix soldé daté compris) envoyées 3 à 5 jours ouvrés avant, jamais plus de 30 jours avant ; promotion soumise au moins 24 h avant, examen jusqu'à 72 h (VÉRIFIÉ, support.google.com/merchants/answer/10878280, ouverte le 2026-11-28 ; détail dans `flux-produit.md` §5) ; éléments de fête d'une Performance Max chargés au moins 2 semaines avant (VÉRIFIÉ, support.google.com/google-ads/answer/11546049, lu par la recherche G le 2026-11-28) ; aucun mot de l'événement (« Black Friday ») dans les titres.
- Chaque changement de domaine, de nom, d'adresse ou de politique : contrôle complet, comme un raccordement.

## 5. Refusé, même pour sortir plus vite
Un nouveau compte ou une nouvelle entité, un site miroir montré à Google et un autre aux clients, un GTIN emprunté, une adresse inventée, un délai raccourci pour l'examen puis rallongé, une demande de réexamen avant correction, des copies d'un même article dans le flux. Chacun transforme une suspension en fermeture définitive. La politique « abus du réseau » de Merchant Center cite nommément les annonces en double, les nouveaux comptes ou sites créés après un refus ou une suspension, la répartition d'offres non conformes sur plusieurs comptes et la manipulation des données pour passer les contrôles automatiques (VÉRIFIÉ, support.google.com/merchants/answer/6150118, ouverte le 2026-11-28). Liste commune et version honnête : `expert-ecom/references/pratiques-refusees.md`.
