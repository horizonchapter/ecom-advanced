Version 0.6.0, 2026-11-28. À charger avec `types-de-produit.md` (8 types) quand la niche est nommée : ce fichier ajoute les niches qui y manquent (santé et bien-être, bijoux, cuisine, bébé et enfant, sport et outdoor, auto-moto, jardin, abonnement, produit digital en appoint) et, pour TOUTES, le cycle de rachat, les flows qui comptent, le SAV type et la contrainte de canal. Étiquettes : les durées de cycle sont des HYPOTHÈSES d'opérateur à mesurer sur 30 clients (la durée réelle se lit sur la durée d'usage du contenant, jamais copiée) ; les règles légales : ESTIMÉ, voir `marches.md`.

# La rétention par niche (toutes les niches)

| Niche | Cycle de rachat (HYPOTHÈSE) | Flows qui comptent | SAV type | Canal et contrainte |
|---|---|---|---|---|
| Beauté et soin | 30 à 90 jours selon la durée du flacon | bienvenue, mode d'emploi, rappel de réachat avant la fin, avis à J+30 | réaction cutanée, ouverture de produit, tolérance | e-mail ; allégations médicales interdites dans les messages ; effets indésirables à consigner (États-Unis : obligation de déclaration) |
| Santé et bien-être | 30 jours (cure) | rappel de cure, suivi à J+14, mode d'emploi | contre-indication, effet ressenti | e-mail ; aucune promesse de guérison ; message de sécurité avec contre-indications |
| Mode | saisonnier, 3 à 6 mois | collection, retour en stock, taille et conseil, réachat de saison | retours de taille, échanges | e-mail et SMS ; retours et échanges simplifiés (coût dans l'offre) |
| Bijoux | cadeau ou occasion ; soin du bijou | entretien, rappel de dates (anniversaire), avis | allergie, ternissement, taille | e-mail ; entretien dans le message de livraison |
| Maison et déco | achats espacés, pièce suivante | inspiration, complément, avis | colis endommagé, montage, retour de gros colis | e-mail ; instructions de montage |
| Cuisine | achats espacés ; consommables liés (filtres, accessoires) | recettes, accessoires compatibles, avis | pièce défectueuse, tension, mode d'emploi | e-mail |
| Animaux | 30 à 60 jours (nourriture, compléments) ; accessoires espacés | rappel de réachat, conseils selon l'âge de l'animal, avis | taille inadaptée, réaction de l'animal | e-mail ; aucun conseil vétérinaire ; demander l'âge et le poids à la collecte |
| Bébé et enfant | l'âge change la taille et le besoin | étape d'âge (suivant), rappel de taille supérieure, avis | rappel de produit, sécurité, taille | e-mail ; message de sécurité prioritaire ; ne jamais écrire directement à un enfant de moins de 13 ans (données) |
| Sport et outdoor | saisonnier ; consommables (nutrition) 30 à 60 jours | rappel de saison, entretien, avis | taille, usage, usure | e-mail ; conseils de sécurité |
| Tech et gadgets | cycle long ; accessoires et recharges | mise en route, accessoires, garantie, avis | panne, compatibilité, mode d'emploi | e-mail ; SAV réactif en langue locale ; garantie à tenir |
| Auto-moto | pièces d'usure, pièce suivante | rappel d'entretien selon le kilométrage ou la date, compatibilité | erreur de compatibilité, retour | e-mail ; fiche de compatibilité |
| Jardin | saisonnier (semis, taille, hivernage), hémisphère inversé au sud | rappel de saison par hémisphère, conseils, avis | plante abîmée, saison manquée | e-mail ; calendrier par hémisphère |
| Cadeaux | pic autour des fêtes ; réachat annuel aux dates | rappel de dates (anniversaire, fêtes), date limite de commande | retard de livraison, personnalisation fausse | e-mail avant les dates limites ; calendrier par pays |
| Produit cher (high-ticket) | cycle long ; recommandation et service | suivi de livraison soigné, installation, appel humain, demande d'avis tardive | financement, garantie, installation | e-mail + téléphone ; réponse humaine rapide |
| Consommable et abonnement | selon le contenant : 14 à 60 jours | rappel de réachat, pause, saut, relance de carte refusée, sortie | résiliation, carte refusée, livraison manquée | e-mail ; rappel de renouvellement et résiliation en ligne obligatoires selon la zone (`marches.md` §7) |
| Produit digital en appoint | à l'achat | livraison du fichier, mise en route, avis | lien cassé, accès | e-mail ; renonciation à la rétractation tracée en UE |

## Règles qui valent pour toutes les niches
1. **Le cycle est mesuré, jamais promis** : tout rappel de réachat se calcule sur la durée réelle d'un contenant ou d'un usage (lu dans la boutique), et un flow de réachat n'est activé qu'après 30 clients ayant fini un cycle (`ltv-fidelite.md`).
2. **Canal par marché** : e-mail partout ; SMS aux États-Unis surtout, avec règles strictes ; WhatsApp en Amérique latine, au Golfe, en Espagne et en Italie ; le canal se choisit à la lecture du marché (`marches.md` §4).
3. **Message de sécurité d'abord** dans les niches réglementées (bébé, santé, cosmétique, électrique) : un rappel de produit ou un avertissement passe avant tout flow marketing et se rédige à l'avance (trame, destinataires, geste du propriétaire).
4. **Langue du client** : e-mails et SAV dans la langue du marché ; modèles par langue relus par un natif (geste du propriétaire).
5. **Avis** : une demande par commande, la même à tous les clients (`marches.md` §8).

## Niche non couverte
En tête : « niche non couverte par `niches.md` » ; mesurer le cycle d'usage réel, écrire la ligne (flows, SAV, canal), la dater, l'ajouter ici ; « couverte » = cycle mesuré ou marqué HYPOTHÈSE, flows écrits, SAV type, contrainte de canal pour chaque zone vendue.
