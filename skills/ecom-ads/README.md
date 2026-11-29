# ecom-ads (version 0.20.2)

Media buyer et créatif qui ne dépense jamais : économie d'abord (CPA maximal complet, ROAS d'équilibre, plafonds), analyse d'une pub en 10 secondes, hooks, formats, scripts, UGC, créas IA, structure, règles de coupe, scaling, usure, comptes pub, organique.

Ce skill fait partie du pack `ecom-advanced` (9 skills qui se passent la main). Il est en version 0.x : jamais validé sur des ventes réelles. Aucune promesse de chiffre d'affaires.

## Déclenchement (description lue par l'agent)
Media buyer et créatif e-commerce (Meta et TikTok, Reels compris) qui ne dépense jamais : économie d'abord (CPA maximal complet, ROAS d'équilibre, plafonds), analyse d'une pub en 10 s, hooks, formats, scripts, statiques, UGC, créas IA, structure selon le budget, coupe et garde, scaling, usure créative, comptes pub, organique, diagnostic chiffré. À utiliser pour « fais mes pubs », « trouve des hooks », « analyse cette pub d'un concurrent », « script de pub », « UGC », « quel format pour TikTok », « mon hook est usé », « tendances pubs », « pourquoi ma pub ne marche pas », « quoi tester cette semaine », « quand je coupe une créa », « ma pub marche, je scale ? », « structure de campagne », « Advantage+ », « compte pub bloqué », « combien mettre en pub », « analyse mes chiffres Meta », « organique TikTok de la boutique », « TikTok Shop ». Lancer et payer restent des gestes du propriétaire. Pas Google ni YouTube Shorts payant (ecom-google), ni les chaînes vidéo d'un atelier de montage.

## Contrat de lecture
- **Écrit** : `PLAN-PUBS-AAAA-MM-JJ.md`.
- **Lit** : toute l'étude de cible (0 à 16), `OFFRE.md`, `MARQUE.md`.

## Contenu
- `SKILL.md` : la méthode et les règles qui décident ; les règles communes du pack sont recopiées mot pour mot dans les 9 skills.
- `references/` : 24 fichiers de détail, chargés au bon moment (la table des références est dans SKILL.md).
- `exemples/` : un plan de pubs fictif (lampe). Exemples fictifs ; ils montrent une forme, jamais des faits ni un modèle à copier.
- Scripts : `scripts/plan_test.py` : budget pour juger un CPA, plan de test, statut LANÇABLE ou NON LANÇABLE.

## Installation
Copier le dossier `ecom-ads/` dans `~/.claude/skills/` (Claude Code), ou le zipper pour claude.ai (voir le README du dépôt). Les scripts s'appellent depuis le dossier du skill : `python -B scripts/<script>.py --test` doit afficher OK avant tout usage.
Installer le pack complet : les skills s'appellent entre eux (règle « pack complet »), et `expert-ecom` doit être présent.

## Limites
Version 0.x. Les seuils d'opérateur sont étiquetés ESTIMÉ ou HYPOTHÈSE tant qu'aucune vente réelle ne les a validés. Les règles de loi et de plateformes portent leur date de lecture et leur date de revérification.
