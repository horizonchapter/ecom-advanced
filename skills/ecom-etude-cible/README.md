# ecom-etude-cible (version 0.21.2)

Étude de cible à partir d'avis clients réels, codés et comptés (n/N) : désir, avatars, peurs, objections avec preuve, défaut bloquant, conscience et sophistication, angles, concurrents, mécanisme.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Étude de cible e-commerce à partir d'avis clients réels : verbatims codés et comptés (n/N), désir, avatars en scènes de vie, douleurs, peurs et objections avec leur preuve, défaut BLOQUANT, nom du produit et mots de recherche du client, conscience et sophistication datées, coupable, mécanisme unique, angles FROID ou PAGE avec hooks proposés, concurrents, prix du marché, angle neuf quand le marché sature. À utiliser pour « étude de cible », « avatar client », « analyse ces avis », « trouve mes angles », « analyse mes concurrents », « qui est mon client », « pourquoi ils n'achètent pas », « peurs et objections », « mécanisme unique », « marché saturé », « mes angles s'usent », « formulaire après achat », « mets à jour l'étude », avant toute offre, page ou pub, et à chaque nouveau produit. Pas pour choisir le produit (ecom-recherche-produit), fixer prix et lots (ecom-offre), une page qui ne convertit pas (ecom-page-produit), décortiquer une pub (ecom-ads) ni les e-mails (ecom-retention).

## Contrat de lecture
- **Écrit** : `ETUDE-CIBLE-AAAA-MM-JJ.md` (sections 0 à 16).
- **Lit** : `FICHE-PRODUIT`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 23 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : deux études fictives (FR et US) avec leurs avis bruts inventés. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/compter.py` : recompte les n/N et les ratios ; `scripts/verifier_verbatims.py` : vérifie que chaque citation existe dans le fichier d'avis.

## Installation
Copier le dossier `ecom-etude-cible/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
