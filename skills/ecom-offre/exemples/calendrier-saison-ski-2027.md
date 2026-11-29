# Exemple : saison propre à un produit (départ au ski, hiver 2026-2027)

Exemple de forme pour OFFRE.md §7, déplacé de `references/calendrier-offres.md` §5 le 2026-11-28 (ecom-offre 0.5.0) : une saison qui ne vaut que pour un produit de montagne n'a pas sa place dans la référence générique. **Pas une source de faits** : dates périssables, à revérifier avant toute date limite. Le calendrier commercial français commun est dans `references/calendrier-offres.md` §5.

- **Q5**, du 26/12 à la mi-janvier : enchères publicitaires réputées plus basses après Noël (ESTIMÉ, annoncé par une formation) ; offre « départ au ski » prête avant le 26/12 (bannière, page, accroches).
- **Vacances d'hiver 2027**, pic des départs au ski (ESTIMÉ, sites secondaires concordants le 28/11/2026, education.gouv.fr non ouvert ; revérifier avant toute date limite) : zone C du 06/02 au 22/02/2027, zone A du 13/02 au 01/03/2027, zone B du 20/02 au 08/03/2027. Le Nouvel An chinois (06/02/2027) tombe le premier jour de la zone C : `calendrier-offres.md` §5 bis avant toute date limite.
- Date limite « reçu avant le départ » par zone = premier samedi de la zone - (traitement + pire délai + marge), calculée par `expert-ecom/scripts/pnl.py` (bloc `date_limite`, `jour_j` = veille du premier samedi). Une pub par zone n'a de sens qu'avec une offre datée par zone (HYPOTHÈSE à tester).
- Aucune offre « reçu avant ton départ » sans stock parti de Chine avant le 20/01/2027 (HYPOTHÈSE d'opérateur, §5 bis) ; à défaut, précommande honnête datée (`calendrier-offres.md` §5 ter) ou bonus numérique daté.
- Hors saison : l'offre ne crée pas une demande qui n'existe pas ; le plan d'été du produit relève d'ecom-recherche-produit.
