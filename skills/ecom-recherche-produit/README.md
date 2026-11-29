# ecom-recherche-produit (version 0.7.2)

Trouver, noter et valider un produit ou une niche en 5 portes avant tout stock : red flags, grille sur 32, calcul par palier, saison, sourcing, échantillon, veille gratuite.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Trouve, note et valide un produit ou une niche avant tout stock : pubs qui durent comme preuve de demande, filtre financier d'abord (marge au pire cas fiscal, droits et taxes du marché visé, régime des petits colis, vente payante ou organique), grille sur 32 et red flags, saison et plan hors saison, 5 portes (demande, véhicule financier, différenciation, échantillon, test sans stock), sourcing (agent, devis, échantillon, contrôle qualité), veille produit. Sortie : FICHE-PRODUIT datée, verdict REFUSÉ, À TESTER sous condition, À TESTER, VALIDÉ SUR PAPIER ou VALIDÉ. À utiliser pour « trouve-moi un produit gagnant », « cette niche vaut le coup ? », « note ce produit », « ce produit est déjà partout ? », « cherche un fournisseur », « agent de sourcing », « devis », « j'ai reçu l'échantillon », « veille produit », « produit saisonnier ». Pas pour étudier les clients (ecom-etude-cible), ni le prix et les lots (ecom-offre), ni lancer un projet entier (decision-business).

## Contrat de lecture
- **Écrit** : `FICHE-PRODUIT-AAAA-MM-JJ.md`, lue par tous les autres skills.
- **Lit** : rien d'obligatoire ; lit les ratios du défaut BLOQUANT de l'étude de cible si elle existe.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 16 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : deux fiches produit fictives, un tableur de veille modèle. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/porte2.py` : porte 2 (économie du produit) au plafond de l'utilisateur et au repère du pack, côte à côte.

## Installation
Copier le dossier `ecom-recherche-produit/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
