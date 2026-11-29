# expert-ecom (version 0.12.2)

Base du pack, chargée avec chaque autre skill. Routeur, carte A à Z, règles communes, glossaire, économie unitaire, P&L, trésorerie, statut et fiscal, légal de la vente par marché, pratiques refusées, bibliothèque de copywriting. Traite seule le business, les marchés et le légal.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Base de l'opérateur e-commerce ET business en ligne, chargée pour toute demande e-commerce (tout pays, toute niche) en plus du skill spécialisé : carte A à Z, routeur, glossaire, règles communes (CPA maximal complet, légal par marché, étiquettes, verdict honnête, pratiques refusées). Traite seule le business, les marchés et le légal : P&L, MER, trésorerie, statut (micro, société, LLC, Ltd), TVA, sales tax, douane, GPSR, choix d'un marché. Couvre aussi le business en ligne hors boutique : prospection, démarcher des clients, offre de services, agence, freelance, devis, relances, closing, produit digital, légal par canal (CNIL, RGPD). À utiliser pour « par où je commence », « lance ma boutique », « je vends où ? », « fais le P&L », « je dois facturer la TVA ? », « comment démarcher des clients », « fais mon devis », et dès qu'on parle de boutique, Shopify, dropshipping ou business en ligne. Pas pour « on lance ? » (decision-business), ni les chaînes vidéo ou les outils internes d'un studio.

## Contrat de lecture
- **Écrit** : `PNL-AAAA-MM.md` ou `TABLEAU-DE-BORD-AAAA-Sxx.md` (dans `strategie/`) ; une ligne datée de recoupement dans le STATE.md du projet.
- **Lit** : tous les fichiers des autres skills.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 29 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : un P&L fictif (lampe), l'entrée JSON correspondante. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/pnl.py` : P&L mensuel, économie par palier (CPA maximal, ROAS d'équilibre, pire cas de taxe), écart détectable d'un test.

## Installation
Copier le dossier `expert-ecom/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
