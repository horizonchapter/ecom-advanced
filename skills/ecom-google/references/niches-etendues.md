# Google dans les niches non couvertes par `types-de-produit.md`

Version 0.6.0, 2026-11-28. Complète les 8 types (beauté, maison, animaux, mode, gadget, produit cher, consommable, cadeau). Règles de métier ESTIMÉES (opérateur) ; chaque risque Merchant Center se confirme dans l'aide du pays. Marchés : `marches-google.md`.

| Niche | Demande dans la recherche | Risque Merchant Center | Ce qui rend le payant tenable | Test d'ancien |
|---|---|---|---|---|
| Santé et bien-être non médical | requêtes par problème (« mal de dos », « sommeil ») : forte mais très encadrée | allégations de santé = refus ; dispositif médical : règles par pays | produit simple, sans promesse ; titre au mot du client sans maladie | la fiche promet-elle un effet médical ? alors la reformuler ou ne pas lister |
| Compléments | forte, marques en tête | restreints dans la plupart des pays ; ingrédients interdits par pays | rachat à 90 jours ; trésorerie lourde | jamais en premier projet |
| Bijoux et montres | requêtes par matière, style, occasion ; marques de luxe dominantes | métal précieux sans titre ; marque de luxe imitée ; nickel | cadeau, saison de fêtes ; lot ou coffret | matière, poids et poinçon écrits ; le titre ne cite aucune marque tierce |
| Cuisine | requêtes par usage et dimension | contact alimentaire, électrique : norme et prise du pays | accessoires à faible prix : lots | prise et tension du pays dans le titre ou la description |
| Bébé et enfant | requêtes par âge et usage, fortement comparatives | normes de sécurité, alerte produit dangereux ; mention d'âge | produit conforme et documenté | documents de conformité en main avant le premier euro |
| Sport et outdoor | requêtes par discipline, marque en tête | vêtements : attributs de taille ; équipements réglementés | saison : budget concentré | taille, genre, âge et couleur dans le flux |
| Auto et moto | requêtes par modèle de véhicule ou référence | compatibilité fausse = retours et plaintes ; pièces homologuées | titre avec la référence et le modèle | la compatibilité est-elle vérifiée par véhicule ? |
| Électronique, maison connectée | requêtes par fonction ; marques fortes | norme du pays (CE, UKCA, FCC, ISED), batterie, prise | vidéo en fiche ; garantie claire | norme du pays visé écrite |
| Jardin | requêtes par usage, saisonnières ; hémisphères inversés | produits phytosanitaires interdits ; colis volumineux | saison locale | frais de port et de retour calculés pour le volume |
| Produit cher (plus de 300 €) | recherche comparative, sessions longues | prix cohérent partout, retours lisibles, financement affiché selon le pays | reciblage, e-mail, avis longs | un visiteur revient-il avant d'acheter ? |
| Abonnements, consommables | requêtes par marque et usage | abonnement : informations et résiliation visibles | rachat mesuré | part de rachat à 90 jours |
| Digital en appoint | rare en Shopping | produits numériques : règles Shopping propres (ESTIMÉ, à lire) | mieux par recherche | TVA des services numériques par pays |
| Cadeaux personnalisés | pic court avant fêtes | délai plus long que la date limite | date limite calculée | date limite tenable avec le pire délai |

Règles transversales :
1. Un produit restreint dans UN des pays ciblés est exclu pour ce pays (`shoppingAdsExcludedCountries`), pas retiré partout.
2. La demande de recherche change d'un pays à l'autre : un mot du client en français n'a pas d'équivalent exact en allemand ou en espagnol ; le titre se réécrit à partir des avis du pays.
3. Aucune marque de référence n'est citée ici : à relever dans les résultats Google du pays (INCONNU tant qu'on ne les a pas lus).
