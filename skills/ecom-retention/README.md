# ecom-retention (version 0.9.2)

De la première visite identifiée au service après-vente, préparé par l'agent et activé par le propriétaire : flows e-mail et SMS, campagnes, délivrabilité, consentement par pays, LTV, réponses aux clients et aux avis, retours, chargebacks.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
De la première visite identifiée au service après-vente d'une boutique, préparé par l'agent et activé par le propriétaire : flows e-mail (bienvenue, abandons, confirmation, après achat, avis, cross-sell, saison suivante, VIP, winback), campagnes, Black Friday, segments, délivrabilité, consentement par pays (CNIL, CAN-SPAM, CASL, PECR), cookies et pixels, SMS, LTV, réponses aux clients et aux avis, retours, rétractation, chargebacks. À utiliser pour « e-mails de relance », « panier abandonné », « flow Klaviyo », « demande d'avis », « newsletter », « SMS », « Klaviyo ou Shopify Email », « mes e-mails tombent en spam », « fidéliser », « où est mon colis », « un client veut être remboursé », « réponds à ce client », « réponds à cet avis », « retour produit », « chargeback », « litige PayPal ». Pas pour les pubs de reciblage (ecom-ads), la page de remerciement (ecom-page-produit) ni l'offre ou le prix de réachat (ecom-offre). Remboursement : le propriétaire seul.

## Contrat de lecture
- **Écrit** : `RETENTION-AAAA-MM-JJ.md`.
- **Lit** : `ETUDE-CIBLE` (4, 5, 6, 13), `OFFRE.md`, `MARQUE.md`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 19 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : un plan fictif (bougie) avec ses flows JSON. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/retention.py` : contrôle des flows (objets, délais, promesses interdites, longueur).

## Installation
Copier le dossier `ecom-retention/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
