# ecom-page-produit (version 0.20.2)

Fiche produit et pages de la boutique qui vendent par la simplicité sur téléphone : premier écran mesuré, buybox, lots, photos et shot list, choix de la page d'arrivée, applis, vitesse, légal par pays.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Construit, corrige ou contrôle les pages d'une boutique Shopify qui vendent par la simplicité sur téléphone : fiche produit (premier écran mesuré dans la hauteur visible de 390 x 664 px, buybox, objection n°1 au bouton, lots d'OFFRE.md affichés, variantes en vignettes, peu de texte), panier, pages de la boutique (accueil, FAQ, contact, suivi, pages légales, CGV, retours, 404), choix de la page d'arrivée (fiche, collection, page éducative, listicle, advertorial), photos et shot list, thème, applis, vitesse, légal par pays. À utiliser pour « fais la page produit », « fiche produit », « refais ma page », « écris la description », « pourquoi ma page ne convertit pas », « des visites mais pas de ventes », « rends la boutique pro », « page d'accueil », « pages légales », « CGV », « landing page ou fiche ? », « quelles photos faire », « shot list », « mon panier », « quelles applis Shopify », « ma boutique est lente », « audit de ma page ». Prix, lots, promo : ecom-offre ; e-mails : ecom-retention.

## Contrat de lecture
- **Écrit** : la fiche et les pages (blocs rédigés), la shot list, le diagnostic d'une page qui ne convertit pas.
- **Lit** : `FICHE-PRODUIT`, `ETUDE-CIBLE` (0 à 11, angles PAGE, 13, 15), `OFFRE.md`, `MARQUE.md`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 21 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : aucun exemple rangé : les exemples réels sont des références analysées. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : aucun script ; une grille de 100 points et des tableaux de décision.

## Installation
Copier le dossier `ecom-page-produit/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
