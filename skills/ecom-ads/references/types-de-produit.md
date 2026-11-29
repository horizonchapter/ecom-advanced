Version 0.17.0, 2026-11-28. À charger quand une règle de pub (angle, format, budget, coupe) risque de ne pas valoir pour le produit du jour, et pour « pourquoi ma pub ne marche pas ». Marques et pubs citées : GENRE à étudier, jamais copier ; les pubs numérotées renvoient à `exemples-pubs.md` §1 (lues le 2026-11-28) ; « non ouverte » = HYPOTHÈSE de connaissance, à ouvrir avant usage. Diagnostic commun du pack : `expert-ecom/references/regard-critique-types.md`.

# La pub selon le type de produit

## 1. Ce qui ne change jamais, ce qui change
Ne change jamais : l'économie avant la créa, un test à la fois, un compte contrôlé, rien de faux, le propriétaire seul lance et paie. Change : la demande déjà là, l'angle, le format qui prouve, le budget qui juge et la fenêtre de temps.

| Type | Angle et hook qui portent | Format qui prouve | Budget qui peut juger | Piège propre | Exemple lu (genre) |
|---|---|---|---|---|---|
| Beauté et soin | résultat crédible sur une peau réelle, routine, ingrédient et son rôle | texture au doigt, avant/après réel sans retouche (règle de retouche : `conformite-pub.md`), UGC | accroche seulement sous 300 € ; un produit se juge au rachat | allégation de santé ou de résultat, mot médical qui fait classer la pub, avant/après retouché | pubs 7 (faux cils, démonstration + réponse à un commentaire) et 8 (visière de douche) |
| Maison | pièce réelle, gain de place ou de confort, avant/après de la pièce | produit en situation, dimensions à l'écran, mise en scène | panier plus élevé, CPM comparable : le CPA maximal décide | couleur mal rendue = retours | pub 10 (défroisseur, frise des époques) |
| Animaux | l'animal qui utilise le produit, le propriétaire comme cible | l'animal seul, sans texte, humour ou attendrissement | accroche seulement sous 300 € | promesse de santé animale, photo d'un animal inventée | pub 2 (lit mural pour chat : prototype raté puis résultat) |
| Mode et accessoires | porté en mouvement, plusieurs morphologies, taille annoncée | UGC de plusieurs personnes, essayage | variantes nombreuses : peu de budget par variante | taille = retours : écrire le taux de retour par taille avant d'augmenter | pub 1 (accessoire textile imprimé, déballage) |
| Gadget tech | « ça marche vraiment ? » : démonstration du mécanisme dès 0 s | vidéo de démonstration non montée, avant/après du geste | le test d'accroche juge la vidéo ; le produit se juge au CPA | électrique : sécurité et marquage CE ; une démonstration truquée est une pratique refusée | pub 5 (bouchons de valve lumineux, « l'idée / vs / le produit final ») |
| Produit cher (plus de 100 €) | confiance, avis longs, comparaison honnête, garantie | témoignage long, démonstration complète, explicatif animé | un cycle d'achat long : un test de 150 € juge une accroche, jamais le produit ; reciblage et e-mail dès le début | attribution tardive : une vente arrive 3 à 14 jours après (lire sur 7 jours) | explicatif animé (`exemples-pubs.md` §4) |
| Consommable qu'on rachète | résultat dans le temps, routine, économie sur l'abonnement | usage répété, comparaison de coût d'usage | CPA maximal plus large seulement APRÈS mesure du rachat (90 jours, 50 clients) ; avant, première commande | planifier sur un rachat non mesuré | aucune pub de consommable lue dans `exemples-pubs.md` : INCONNU, à relever dans la bibliothèque Meta avant de scripter |
| Cadeau saisonnier | la réaction de celui qui reçoit, la date limite | vidéo de l'ouverture du cadeau, liste d'idées par budget | fenêtre courte : CPM de saison (+25 à 50 % ESTIMÉ, `seuils-economie.md` §5) | date limite de livraison dépassée, fausse urgence | genre « idées cadeaux par budget » de Cabaïa (lue, page) |

Marques à regarder dans la bibliothèque Meta (genre, jamais copier) : soin, Typology, Glossier (non ouvertes) ; maison, Brooklinen (non ouverte) ; animaux, Sundays for Dogs (lue, récap), Wild One (non ouverte) ; mode, Skims (lue, récap), Gymshark (non ouverte) ; gadget, Ekster (lue), Pit Viper (non ouverte, ton humoristique assumé) ; cadeau, Cabaïa ; consommable, Waterdrop (K). Une pub active depuis longtemps dit « elle gagne de l'argent » (HYPOTHÈSE) ; une pub récente ne dit rien.

**Produit à régime propre** (régime et documents : `expert-ecom/references/reglementation-par-type.md`). Ce que ça change dans la pub : cosmétique, avant / après réel seulement, aucune promesse de soin, résultat chiffré seulement avec son étude ; lampe ou source lumineuse, classe énergétique et gamme des classes dans toute pub en ligne qui montre un modèle précis (VÉRIFIÉ source secondaire, règlement délégué (UE) 2019/2015, art. 4, lu le 28/11/2026) ; accessoire d'animal porté, traction réelle filmée et mesure du chien, jamais « sans douleur » ; produit de plus de 100 € dont le CPA central dépasse le prix (alerte de `ecom-recherche-produit/scripts/porte2.py`), la pub froide seule ne le vend pas : reciblage, organique et e-mail d'abord, ou un lot.

## 2. Regard d'ancien : pourquoi une pub ne convertit pas
Dans cet ordre, une cause à la fois, un chiffre qui la prouve :
1. **Pas de demande** : personne ne cherche ni ne parle de ce problème dans ce pays. Aucun hook n'invente un besoin ; on revoit le produit.
2. **Économie** : CPA attendu au-dessus du CPA maximal HT. La pub perd même parfaite : on bouge le prix, le lot ou le produit, jamais la vidéo.
3. **Hook** : peu de vues de 3 s (hook rate bas) = ouverture sans arrêt ni mouvement, ou promesse vague.
4. **Corps et offre** : bonne rétention mais clics faibles ou aucun ajout au panier = pas de preuve, offre floue.
5. **Page** : clics sans ajout au panier = la page ne reprend pas la promesse (pub et premier écran côte à côte).
6. **Produit** : ventes puis retours et avis à une étoile qui répètent la même chose.
Règles de lecture : jamais un seul chiffre ; sous 50 clics par variante, aucune conclusion ; une pub imitée d'un concurrent n'est valable que si la sienne tourne depuis longtemps. Une pub qui ne convertit pas avec 1 vrai : on l'arrête et on le dit.

## 3. Contre-exemple daté : une boutique réelle qui n'a pas converti (détail dans `exemples/`), jamais un modèle
Une boutique qui n'a pas converti : produit d'humour à achat unique, prix bas qui laisse un CPA maximal sous le meilleur CPA plausible (offre non viable en pub froide), livraison de 5 à 15 jours ouvrables face à une demande de saison, page proche d'un concurrent, aucune preuve de vente. Les angles et hooks pensés pour ce produit ne servent à aucun autre. Le bon réflexe, lui, vaut pour tous : calculer avant de créer et dire STOP quand le calcul perd.

## 4. Pratiques de pub vues dans les ressources K, à refuser (rappel, liste unique : `expert-ecom/references/pratiques-refusees.md`)
Fausse urgence (compte à rebours, « plus que 3 », fin d'offre permanente), faux docteur ou faux média dans un advertorial, fausse section de commentaires, allégation minceur chiffrée, promesse de soin pour un public vulnérable, comparaison de produits sans même usage, prix barré fictif. Un advertorial dit qu'il est une publicité (`conformite-pub.md`).
