# Critères par niche : ce qu'on mesure, ce qu'on teste, ce qui tue

Version 0.6.0, rédigé le 2026-11-29. À charger avec `niches-etendues.md` (règle d'entrée, drapeaux, saison) dès que la niche est connue. Ici, ce que `niches-etendues.md` ne dit pas : la question qui tranche la niche, le test de l'échantillon propre à la niche (porte 4), ce qu'on compte dans les avis 1 à 3 étoiles, et le signe de saturation. Tout est ESTIMÉ (règle d'opérateur) : un résultat réel de la fiche prime. Aucun marché ni statut ici : `recherche-par-marche.md`. Une niche absente de la liste : prendre la ligne la plus proche et le dire.

## 1. Le seuil de prix de départ, valable partout
Prix rendu minimal d'un test payant = (coût rendu du colis + paiement + provision de retours) / (1 - part de marge visée) ; en pratique, lancer `scripts/porte2.py` et lire le ROAS d'équilibre : au-dessus de 2 sur le palier mené, la pub froide a peu de chance (HYPOTHÈSE d'opérateur, `validation-5-portes.md` §2). Règle de pouce pour écarter vite : prix client inférieur à 3 fois le coût rendu (achat + port + droits, avant paiement et pub) = presque toujours ROUGE en payant ; entre 3 et 4 = à calculer ; au-dessus de 4 = marge de manoeuvre (HYPOTHÈSE d'opérateur, à recalibrer après 3 produits). Un produit qui ne passe pas ce seuil passe parfois en lot (`ecom-offre`) : le dire, ne pas fixer le prix.

## 2. Table par niche
| Niche | Question qui tranche | Test d'échantillon (porte 4) | À compter dans les avis 1 à 3 étoiles | Signe de saturation |
|---|---|---|---|---|
| Bijoux et accessoires | la finition tient-elle un gros plan et 2 semaines de port ? | porter 7 jours dont une douche ; couleur après sueur ; test nickel avec kit ; poids pesé contre la fiche | « ternit », « allergie », « taille » | 30 annonces à la photo identique sur la place de marché |
| Cuisine et art de la table | gain de temps ou de place démontrable en 5 secondes ? | cycle lave-vaisselle 10 fois ; odeur à chaud ; contact alimentaire : document du fournisseur lu | « odeur », « déforme », « rouille » | le produit est dans les promotions fixes des grandes surfaces |
| Santé et bien-être non médical | une promesse sans allégation de santé est-elle encore vendable ? | usage 5 jours ; lire l'étiquette : aucune promesse non prouvée | « sans effet », « douleur augmentée » | pub dont tout le texte est une allégation |
| Sport et outdoor | l'usage est-il précis (mécanisme visible) ? | usage en conditions réelles (froid, pluie) ; couture et fermeture sous charge ; taille mesurée | « taille », « se décolle », « casse en 2 sorties » | catégorie dominée par 3 marques établies |
| Auto et moto | la compatibilité exacte tient-elle en une liste lisible ? | essai sur le modèle cité ; fixation après 100 km | « ne va pas sur mon modèle » | compatibilité floue chez tous les annonceurs |
| Jardin et plein air | le colis reste-t-il petit et solide ? | pesée et dimension emballée ; test pluie 48 h ; UV si extérieur | « casse au transport », « rouille » | saison finie : volume de recherche à moins de la moitié du pic |
| Bébé et enfant | les documents de conformité existent-ils AVANT la commande ? | rapport d'essai lu et daté ; petites pièces ; odeur ; test de traction | « petite pièce », « odeur chimique » | tout le marché est dans une marque ancienne et rassurante |
| Électronique et accessoires | une norme de radio, de batterie ou de charge est-elle écrite ? | chargement complet ; température après 30 min ; capacité mesurée contre l'annonce | « ne charge pas », « chauffe », « batterie faible » | copie à moitié prix trouvée en moins de 6 semaines |
| Mode et chaussures | la taille se règle-t-elle sans retour (guide mesuré, 2 tailles de fiche) ? | 3 lavages ; mesures au mètre ; essayage par 3 personnes de tailles différentes | « taille trop petite », « tissu fin », « couleur différente » | retours annoncés au-dessus de 25 % chez les annonceurs |
| Animaux | matière en contact avec l'animal et l'aliment prouvée ? | odeur ; solidité sous mâchage ; test de renversement ; substances demandées au devis | « le chien l'a cassé », « odeur » | le produit est copié par des marques de la grande distribution |
| Beauté et soin | personne responsable, rapport de sécurité et notification avant la vente ? | essai sur la peau d'au moins 3 personnes ; liste d'ingrédients lue | « irritation », « effet nul » | allégations identiques chez 10 annonceurs |
| Cadeaux, personnalisés | le délai de fabrication tient-il la date limite ? | épreuve de personnalisation ; délai réel de bout en bout | « arrivé trop tard », « faute d'orthographe » | décembre sans date limite affichée chez les concurrents |
| Produits chers (plus de 300 €) | la confiance se prouve-t-elle (garantie, financement, avis vérifiés) ? | usage de 14 jours ; contact au support fournisseur | « support absent », « panne » | un seul annonceur d'envergure, qui s'en sort par sa marque |
| Consommables et abonnements | un 2e achat est-il mesurable avant l'ouverture ? | usage jusqu'à épuisement ; durée du contenant mesurée | « ne dure pas », « goût », « intolérance » | prix du réachat sous le coût de l'acquisition chez tous |
| Produits digitaux en appoint | la valeur est-elle livrée sans service après-vente humain ? | parcours d'achat à partir de zéro, test de remboursement | « ne marche pas sur mon appareil » | gratuit équivalent trouvé en 10 secondes |
| Maison et déco | l'objet change-t-il une pièce en une photo ? | couleur sous 2 lumières ; mesure ; stabilité ; odeur | « couleur différente », « plus petit » | rayon couvert par des photos d'ambiance identiques |

## 3. Comment s'en servir
1. Geste 1 du skill : lire la ligne de la niche, noter la question qui tranche dans la fiche (section 0) avec sa réponse du jour ou « non réponse ».
2. Porte 4 : le test de la ligne s'ajoute au protocole de `sourcing.md` §4 ; un résultat négatif sur ce test est un BLOQUANT présumé (même règle que le défaut BLOQUANT du SKILL).
3. Étude des avis : les mots de la colonne « À compter » se comptent en n/N (`ecom-etude-cible`) ; plus de 25 % d'un même défaut = BLOQUANT.
4. Saturation : un signe de la colonne dernière ligne = porte 3 ORANGE au mieux, mécanisme ou lot écrit exigé.
5. Une niche où la question qui tranche reste sans réponse après la porte 1 : verdict « À TESTER sous condition », condition = la preuve qui la tranche.

## 4. Cas limites
- Produit qui couvre deux niches (objet de maison pour animal) : les deux lignes, la plus stricte gagne pour le test et la conformité.
- Niche absente des 16 : prendre la ligne de l'objet le plus proche et ajouter une ligne « test propre à ce produit » dans la fiche ; la proposer au mainteneur du pack comme ajout.
- Produit à régime propre (cosmétique, électrique, jouet, contact alimentaire) : `expert-ecom/references/reglementation-par-type.md` avant tout test.
