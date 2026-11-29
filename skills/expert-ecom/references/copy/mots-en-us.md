# Mots en anglais américain : registre, unités, mots utiles, mots à risque (FTC et lois d'État)

Lu par tout skill qui écrit un texte public pour une boutique qui vend aux États-Unis (page, pub, e-mail, SAV, flux Google). Rédigé le 2026-11-28. Étiquettes : règle commune 2 ; « savoir d'opérateur » = connu du métier, non relu ce jour, ESTIMÉ. Le mot du client compté dans l'étude (avis Amazon.com, Reddit, TikTok américains) gagne toujours sur toute liste ci-dessous. Revérifier : 2027-05-28 (`../regles-datees.md`).

## 1. Registre et forme
- Anglais américain natif, jamais une traduction mot à mot d'un texte français : le texte se refait depuis les mots des clients américains (ecom-etude-cible).
- Orthographe : color, center, favorite, organize, gray, jewelry, aluminum, catalog ; jamais un mélange avec l'orthographe britannique sur la même page.
- Unités : pouces et pieds (in, ft), livres et onces (lb, oz), onces liquides (fl oz), degrés Fahrenheit ; la mesure métrique peut suivre entre parenthèses. Tailles de vêtements et de chaussures américaines (S, M, L ; US 8), jamais les tailles européennes seules.
- Dates : mois/jour/année (11/28/2026) ou en lettres (Nov 28) ; heure en a.m./p.m. ; fuseau dit pour une date limite (ET, PT).
- Prix : « $29 » ou « $29.00 », point décimal, prix affiché hors sales tax (taxe ajoutée au paiement, normal pour le client) ; écrire « + tax » seulement si utile.
- Ton : direct, concret, bénéfice d'abord, phrases courtes ; tutoiement implicite (you) ; humour possible si la marque l'a choisi (MARQUE.md).
- Mots du parcours que le client attend : « Free shipping over $X », « Ships in 1-2 business days », « Arrives by Dec 18 », « 30-day returns », « Secure checkout », « Questions? Text or email us ».

## 2. Mots qui rassurent ou font agir (HYPOTHÈSE d'expert : à tester, jamais à empiler)
- Fait plutôt que promesse : date d'arrivée, entrepôt aux États-Unis (« Ships from our US warehouse ») seulement si vrai, durée de retour, garantie écrite.
- Action : Add to cart, Get yours, Shop now, Order by [date] for Christmas delivery (date calculée par `../../scripts/pnl.py`).
- Preuve : nombre réel d'avis, photo de client réelle, « as seen in » seulement avec l'article réel.

## 3. Mots creux (à couper)
revolutionary, game-changer, premium quality sans preuve, best-in-class, must-have, elevate, unleash, seamless, effortless, « Introducing... » ; tics d'IA (triplets d'adjectifs, tirets longs en série). Passer un contrôle anti-style-IA (skill optionnel filtre-ia, si installé : https://github.com/horizonchapter/filtre-ia) sur tout texte public.

## 4. Mots juridiquement risqués aux États-Unis (à n'écrire qu'avec la preuve)
| Mot ou pratique | Règle et risque | Ce qu'on écrit |
|---|---|---|
| « Free », « free gift », « buy one get one free » | guide de la FTC sur l'usage du mot « free » (16 CFR 251) : rien de caché dans le prix de l'article payant, conditions écrites près de l'offre (ESTIMÉ, savoir d'opérateur) | « free » seulement si le prix normal n'a pas été monté pour le payer, conditions à côté |
| « Made in USA », drapeau, « American-made » | règle de la FTC (16 CFR 323, depuis le 13/08/2021) : sans réserve, « tout ou presque tout » fabriqué aux États-Unis ; une photo d'étiquette en ligne compte (ESTIMÉ, Federal Register 2021 dans les résultats du 28/11/2026) ; la Californie a sa propre loi | origine réelle (« Designed in [ville], made in China ») ; jamais un drapeau qui suggère l'origine |
| « Clinically proven », « doctor recommended », « vet recommended », « dermatologist tested » | allégation de santé ou d'expert : preuve scientifique « compétente et fiable » exigée (orientations de la FTC sur les produits de santé, ESTIMÉ) ; « vet recommended » suppose une enquête réelle auprès de vétérinaires | jamais sans l'étude ou l'enquête publiable ; sinon décrire le produit |
| Allégation de maladie (cure, treat, prevent, heal, relieves anxiety) | produit qui devient un médicament ou un dispositif au sens de la FDA ; compléments : aucune allégation de maladie (DSHEA) (ESTIMÉ) | refusé ; décrire l'usage (« helps keep... » seulement avec preuve) |
| « Guaranteed », « lifetime warranty », « satisfaction guaranteed » | loi Magnuson-Moss sur les garanties écrites et lois d'État : conditions de la garantie disponibles avant l'achat (ESTIMÉ) | garantie écrite sur la page avec ses conditions, sinon ne pas l'écrire |
| « Was $49, now $29 », « compare at » | prix de comparaison : la FTC et plusieurs États (Californie) exigent un vrai prix antérieur pratiqué de bonne foi ou un prix réel du marché (ESTIMÉ) | prix barré seulement s'il a été pratiqué et daté ; jamais un « compare at » inventé |
| Avis, notes, « 5-star », témoignages | règle de la FTC contre les faux avis (16 CFR 465, depuis le 21/10/2024) : faux avis, avis achetés, avis d'employés non signalés, suppression d'avis négatifs interdits ; pénalité civile par infraction (`../regles-datees.md`) | avis réels seulement, lien de l'avis à l'achat, aucun avis trié |
| Influenceur, créateur, affilié | guide de la FTC sur les recommandations (Endorsement Guides) : lien matériel signalé clairement (#ad, « Paid partnership ») (ESTIMÉ) | mention visible dans la pub et la publication |
| « BPA-free », « non-toxic », « lead-free », « eco-friendly », « biodegradable » | allégation à prouver par un essai (pour l'environnement : Green Guides de la FTC ; la Californie encadre « biodegradable » et le symbole de recyclage) (ESTIMÉ) | seulement avec le rapport d'essai du lot vendu |
| Avertissement de la Proposition 65 | produit qui expose à une substance listée vendu en Californie : avertissement avant l'achat, sur la page (ESTIMÉ, OEHHA) | libellé officiel en vigueur, jamais inventé (`../marches-monde.md` §3) |
| Renouvellement automatique (abonnement) | lois d'État sur l'abonnement (Californie et autres) : conditions claires avant le paiement, consentement, résiliation en ligne simple (ESTIMÉ) | prix, fréquence, résiliation écrits au-dessus du bouton |
| « Limited stock », « only 3 left », compte à rebours | pratique trompeuse si faux (section 5 de la loi FTC) | seulement si vrai et daté ; jamais une minuterie qui redémarre |

## 5. Accessibilité et confidentialité (rappel)
Texte alternatif de chaque image, contrastes et bouton lisibles (litiges liés à l'ADA fréquents contre les boutiques en ligne, ESTIMÉ) ; politique de confidentialité aux exigences des lois d'État (Californie) ; e-mail et SMS : CAN-SPAM, TCPA (ecom-retention).
