# ecom-offre (version 0.8.2)

Construire l'offre avant la page et les pubs : lots et paliers sur les vrais coûts, marge par palier, présélection, garantie, livraison offerte, upsell, calendrier d'offres, après-paiement.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Construit l'offre d'une boutique avant la page et les pubs, et l'écrit dans strategie/OFFRE.md, seule source des prix : paliers ou packs sur le coût réel du colis commun, droits UE et TVA du flux d'import en pire cas, marge par pack, présélection et règle du trafic froid, bonus plutôt que remise, roue et codes créateurs chiffrés, garantie conforme au droit du marché, livraison offerte et son seuil, urgence vraie et précommande, après paiement, calendrier d'offres, jugement au profit par visiteur. Calculs par scripts/offre.py. À utiliser pour « fais mes lots », « mes packs », « prix des packs », « quel prix je mets sur mes packs », « quelle offre », « panier moyen », « upsell », « bundle », « complète ton lot », « garantie », « satisfait ou remboursé », « livraison offerte à partir de combien », « promo Black Friday sans casser ma marge », « promo de Noël », « mon offre ne vend pas ». Pas pour : est-ce rentable de lancer ce produit (decision-business) ; afficher l'offre sur la page (ecom-page-produit).

## Contrat de lecture
- **Écrit** : `OFFRE.md`, seule source des prix, lots, garantie et livraison pour la page, les pubs, Google et les e-mails.
- **Lit** : `FICHE-PRODUIT`, `ETUDE-CIBLE` (sections 0, 5, 12, 13, 15), `MARQUE`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 12 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : une offre fictive (consommable), ses paliers JSON, un calendrier de saison. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/offre.py` : marge et CPA maximal par palier, alertes, pire cas de taxe.

## Installation
Copier le dossier `ecom-offre/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
