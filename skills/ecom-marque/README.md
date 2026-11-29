# ecom-marque (version 0.9.2)

Identité de la boutique : nom, vérification de disponibilité et dépôt, logo lisible en petit, couleurs, polices, ton, pack de profil, descripteur bancaire, marque pour les États-Unis, copies.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Crée l'identité d'une boutique e-commerce sans dépense inutile et l'écrit dans strategie/MARQUE.md : nom de marque distinct du nom du produit, disponibilité (INPI, EUIPO, USPTO, sociétés, domaine, pseudos), conflits, classes de Nice, dépôt (coûts, aides, opposition, ® et ™), logo lisible en 32 px, favicon, couleurs, polices, ton, pack de profil, descripteur bancaire, emballage, mentions EI et GPSR, marque pour les US, veille des clones. À utiliser pour « trouve un nom de marque », « nom de la boutique », « ce nom est libre ? », « dépose la marque », « INPI », « vraie marque », « identité de la boutique », « fais le logo », « favicon », « couleurs de la boutique », « police », « photo de profil », « bannière », « pseudo du compte », « descripteur bancaire », « ton de la marque », « tu ou vous », « logo certifié », « sticker », « packaging », « un site copie ma boutique ». Pas pour une chaîne vidéo (hors pack) ni l'interface (skill optionnel design-horizon, si installé : https://github.com/horizonchapter/design-horizon).

## Contrat de lecture
- **Écrit** : `MARQUE.md` (nom, ton, couleurs, descripteur bancaire).
- **Lit** : `ETUDE-CIBLE` (sections 0, 2, 6, 7, 11, 15), `OFFRE.md`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 19 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : une marque fictive (bougie). Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/controle_marque.py` : forme du nom, descripteur bancaire, pièges de sens, cohérence du fichier MARQUE.

## Installation
Copier le dossier `ecom-marque/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
