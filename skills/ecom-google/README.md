# ecom-google (version 0.9.2)

Google pour une boutique, sans dépense : Merchant Center propre, flux (contrôle par script), refus et suspensions, Shopping, Search marque, Performance Max pour petit budget, mesure.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Google pour une boutique e-commerce, sans dépense prématurée : Merchant Center (GMC) propre avant le lancement (mêmes prix, port, délais, retours et identité partout), flux produit (titre Shopping, GTIN, code-barres, MPN, catégorie, prix barré, script de contrôle), produit désapprouvé, refus et suspensions Merchant Center ou Google Ads (jamais un nouveau compte), avis et étoiles Google, montée Google Ads (fiches gratuites, Search marque, Shopping, PMax, CSS), CPC et ROAS d'un petit compte, Consent Mode. À utiliser pour « configure Merchant Center », « Google Merchant », « mettre mes produits sur Google », « Google Shopping », « mon produit est refusé sur Google », « compte Merchant suspendu », « Google Ads pour la boutique », « ouvrir un compte Google Ads », « campagne Search sur ma marque », « Performance Max », « mes ventes ne remontent pas dans Google Ads », « pourquoi Google ne vend pas ». Pas pour Meta ou TikTok (ecom-ads), le SEO du site (skill optionnel seo-audit, si installé), une fiche Google Business Profile ni GA4.

## Contrat de lecture
- **Écrit** : `GOOGLE-AAAA-MM-JJ.md`.
- **Lit** : `ETUDE-CIBLE` (section 6), `FICHE-PRODUIT`, `OFFRE.md`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 13 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : deux plans fictifs (FR, US) avec leurs exports CSV de démonstration. Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/controle_flux.py` : contrôle d'un export de flux (identifiants, titres, prix, allégations).

## Installation
Copier le dossier `ecom-google/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
