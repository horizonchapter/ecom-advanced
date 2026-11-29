# Collecter les avis, marché par marché et langue par langue

Version 0.20.0 (2026-11-29). Complète `collecte.md` (ordre de valeur des sources, légal) et `sources-avis-par-pays.md` (liste des sources de 16 marchés). Ici : GESTES concrets pour lire et copier, sans outil payant. Tout geste d'interface ci-dessous est ESTIMÉ (habitude d'opérateur, pages non rouvertes ce jour) : ouvrir la source, constater, et écrire la date dans l'en-tête du fichier d'avis. Source fermée ou derrière connexion : *inaccessible (raison)*, geste du propriétaire. Légal : `collecte.md` § 1 ter ; lecture à la main, pas de moissonnage.

## 1. Règles de toute collecte
- Un fichier d'avis par marché ET par langue (`avis-bruts-AAAA-MM-JJ-<pays>.md`). Verbatim jamais traduit ; la traduction va à côté, étiquetée.
- Quotas visés en EXPRESS : 30 avis entiers, dont 10 négatifs ; en COMPLET : 100, un tiers de négatifs, 3 sources distinctes au moins. Moins de 10 négatifs : collecte élargie avant tout verdict.
- Le produit étudié a peu d'avis : lire les 3 concurrents directs (même usage, même prix à 30 % près), et l'écrire en tête (*produits voisins*).
- Noter pour chaque site le nombre d'avis affichés, la note moyenne, la date, et si tous les négatifs ont été lus.

## 2. Places de marché
| Source | Geste (ESTIMÉ) | Piège |
|---|---|---|
| Amazon.com (anglais US) | page produit, lien des avis, filtrer 1 à 3 étoiles, puis lire « les plus récents » ; refaire avec « achat vérifié » | produits regroupés par variantes : les avis d'une autre variante comptent comme avis du produit voisin ; avis offerts : `douteux (produit offert)` |
| Amazon.co.uk (anglais britannique) | même geste ; vocabulaire britannique (boot, trainers, hoover) à noter dans le champ lexical | l'avis peut venir d'un autre pays de la famille Amazon : noter le site affiché |
| Amazon.de (allemand) | même geste ; lire les avis dans la langue ; un avis traduit automatiquement est `douteux (traduction automatique)` | garder « Rezension » non traduit dans le texte copié |
| Walmart, Target, Etsy, Otto, Allegro, Mercado Libre | filtre par note ; même quota | avis syndiqués (le même texte sur plusieurs sites) : un seul compté |
Les marchés dans d'autres langues : même geste, lecteur de la langue obligatoire (`sources-avis-par-pays.md` § 2) ; sinon *inaccessible (langue)*.

## 3. Avis de boutique et de marque
- Trustpilot : page de la marque, filtrer 1 à 3 étoiles, lire aussi les réponses de la marque (le délai de réponse est un fait pour le groupe livraison et service). Une marque jeune a peu d'avis : le dire.
- Pages d'avis d'une boutique sur son propre site : `douteux (avis affiché par la marque)`, jamais seul.

## 4. Discussions
- Reddit : recherche `<produit> review`, `<produit> worth it`, `<catégorie> regret` ; lire les fils entiers, copier le commentaire entier d'un auteur. Un conseil sur la catégorie sans le produit = `général`. Sous-forum cité dans la source.
- Forums de niche (parents, auto, jardin, cuisine, sport) : même règle ; un forum = un site pour la confiance.
- Questions et réponses d'acheteurs sur la place de marché : classe A, note INCONNUE.

## 5. Vidéo courte et réseaux
- TikTok et Instagram : commentaires sous les pubs concurrentes = classe C, comptés à part. Copier le texte, l'id de la pub, le nombre de j'aime ; ne jamais copier de nom. Questions du type « does it fit... » sont des niveaux 4 de conscience (`conscience-sophistication.md`).
- YouTube : commentaires sous un test ou un déballage, classe C.

## 6. Avis d'applications et de logiciels (produit numérique ou accessoire connecté)
- App Store et Google Play : filtrer 1 à 3 étoiles, tri « plus récents » ; noter la version de l'appli (un avis d'une version ancienne = `douteux (ancienne version)`).
- Outils en ligne et abonnements : les plaintes de facturation et d'annulation sont le groupe `livraison et service` ; elles ne passent jamais en angle.

## 7. Par langue : quoi chercher dans les mots
| Marché | Mots de plainte à chercher (ESTIMÉ) | Remarque |
|---|---|---|
| États-Unis | `broke`, `returned`, `waste of money`, `smells`, `doesn't fit`, `slides` | vocabulaire de la peur : `scam`, `fake reviews` |
| Royaume-Uni | `rubbish`, `fell apart`, `sent back`, `not as described` | `Royal Mail`, `Evri` : plaintes de livraison |
| Allemagne | `Mangel`, `zurückgeschickt`, `riecht`, `Qualität` | exigence de facture, retours gratuits |
| France | `déçu`, `renvoyé`, `arnaque`, `fuite` | voir `objections-confiance-fr.md` |
Liste de départ, jamais une liste de preuves : seul le texte des avis lus compte.

## 8. Contrôle avant de coder
- 30 avis entiers ? 10 négatifs ? 2 sites au moins ? Une langue ? Date de collecte dans l'en-tête ? Classes déclarées ? Aucun nom ni e-mail ?
- Non : élargir la collecte (autre site, autre concurrent) avant de coder, sinon *BASE FAIBLE* écrit en tête.
