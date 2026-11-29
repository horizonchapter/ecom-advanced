# Décisions rapides : si X alors Y

À charger pour une situation chiffrée à trancher vite. Rédigé le 2026-11-28. Seuils de chiffres : ESTIMÉ (repères annoncés par des formations, `SOURCES.md`) sauf mention ; ils situent, la décision écrite du propriétaire et le calcul réel décident. Les seuils de coupe des pubs sont ceux d'ecom-ads, pas ceux-ci.

## 1. Avant l'échantillon
| Si | Alors |
|---|---|
| Moins de 3 annonceurs durables dans le pays visé (HYPOTHÈSE de seuil) | porte 1 ORANGE au mieux : chercher la raison, ou test organique seul, ou autre produit |
| Pubs nombreuses dans un autre pays, presque rien dans le pays visé | ne pas conclure « place à prendre » : chercher pourquoi (TVA, saison, habitudes) et l'écrire avant tout test |
| Le ROAS qu'il faut pour ne rien perdre dépasse le plafond de DECISIONS.md | pas de pub payante telle quelle : levier de coût, lot, prix, ou autre produit ; jamais « on verra en testant » |
| Plafond sous 1,15 fois le plancher de la colonne de décision (micro avec TVA de pub, frais pondérés de la base : sous 2,09 tant que la TVA du flux n'est pas tranchée, sous 1,71 si elle est tranchée non due ; à relire dans la sortie du script) | ROUGE structurelle de fait, dite une fois en tête : deux choix écrits au propriétaire (`expert-ecom/references/economie-unitaire.md` §4) ; en mode (a), on classe quand même les candidats (`validation-5-portes.md` §2) |
| Le même produit sort sur Google Lens à un prix rendu au plus égal à 50 % du nôtre (même quantité ; Solo à 89 € : 44,50 € ou moins) | porte 3 : mécanisme ou lot qui le contre ; sinon ROUGE en payant, ORANGE en organique déclaré (`validation-5-portes.md` §3) |
| Une seule vieille pub chez l'annonceur, aucune créa neuve depuis des semaines | elle ne compte pas pour les 30 jours : pub « zombie » possible |
| L'annonceur laisse actives presque toutes les pubs qu'il lance | il ne coupe rien : la durée ne prouve rien, on compte ses créas relancées et dupliquées (`veille-produit.md` §2 point 4 bis) |
| Pire délai annoncé ou mesuré de plus de 20 jours ouvrés | red flag « délai long » en payant : ligne plus rapide ou entrepôt UE devisés, sinon organique seul (`validation-5-portes.md` §4) |
| Produit sur la liste interdite du prestataire de paiement | REFUSÉ ; restreint : accord écrit préalable du prestataire, geste du propriétaire (`grille-produit.md` §3) |
| Aucun lot ne fait passer le panier au-dessus de 30 € | réservé à l'organique, ou vendu comme produit d'entrée à côté d'un autre |
| Fenêtre déjà ouverte pour un produit à saison courte | on apprend sans acheter de stock, et le titre du test le dit |
| Red flag santé ou copie de marque | REFUSÉ, sans note |
| Fournisseur qui ne répond pas sur les droits, le DDP ou l'IOSS, ou sur l'opérateur GPSR | le calcul garde le pire cas ; la porte 5 attend la réponse écrite (aucun frais à la porte, responsable UE nommé) |
| Fiche fournisseur sous 20 avis | pas de classement par la note ; deux échantillons |
| Le seul vendeur sérieux est une marque géante | chercher un concurrent récent et moyen qui vend aussi ; sinon mécanisme ou sous-public, sinon on passe (`grille-produit.md` §3) |
| Le produit ne prend qu'aux États-Unis | risque « trop tôt » : porte 1 ORANGE, rien de payé avant une preuve dans le pays visé |
| Aucune des deux fenêtres de temps (récente, même période) | porte 1 ORANGE au mieux ; on garde la ligne et on revoit au mois qui revient (`veille-produit.md` §2 bis) |
| Case « TVA du flux tranchée » vide | décision sur la colonne pire cas de `scripts/porte2.py` (plancher 1,82 aux frais pondérés) ; la question au SIE ou à un expert-comptable est un geste du propriétaire, levier 4 de `validation-5-portes.md` §7 |
| Un palier dépasse 150 € par colis | devis DDP écrit avant toute vente ; sans lui, pire cas du script ; proposer à ecom-offre un palier sous 150 € si le calcul le montre |
| ROAS d'équilibre entre 0,9 et 1 fois le plafond | ORANGE « au bord », jamais VERTE : un écart de port ou de CPM retourne la décision |
| Décision « organique seul » | portes 2 et 5 en organique (`validation-5-portes.md` §2 bis et §5 bis) ; heures par semaine demandées au propriétaire |

## 2. Après l'échantillon
| Si | Alors |
|---|---|
| Échantillon non conforme aux photos | REFUSÉ pour ce fournisseur, échantillon du fournisseur de secours |
| Défaut BLOQUANT confirmé par la mesure | porte 4 ROUGE ; autre fournisseur ou autre produit |
| Délai réel plus long que l'annonce du fournisseur | le délai affiché devient le délai mesuré ; la date limite de la fenêtre est recalculée |
| Échantillon arrivé en express | qualité jugée ; délai encore ESTIMÉ jusqu'à un envoi à la ligne standard |
| Taille unique qui ne va pas à tous | taille mesurée affichée en cm et public restreint écrit, ou REFUSÉ si la mesure contredit la promesse |

## 3. Pendant le test sans stock (lecture des chiffres Shopify, les seuils de pub sont dans ecom-ads)
| Si | Alors |
|---|---|
| Clics mais pas d'ajout au panier | page ou confiance : ecom-page-produit |
| Des paniers créés, aucun paiement | le blocage est au paiement (prix total, frais découverts tard, offre) : ecom-offre et ecom-page-produit |
| Des ventes, mais un peu sous le point d'équilibre | on retouche d'abord l'offre ou le prix ; le produit ne s'arrête qu'après |
| Plus de 8 % de remboursements, ou une note moyenne sous 3,5 | budget gelé à son niveau ; on cherche la cause dans le lot, la promesse ou le délai |
| Litiges qui approchent 1 % | arrêter de monter, SAV proactif, suivi de colis |
| Colis plus lents que le délai affiché | les clients en attente sont prévenus avant qu'ils écrivent (Le propriétaire envoie) ; on cesse de vendre avec ce délai affiché |
| Cash à sec | toute la pub coupée, e-mails et SAV gardés (`expert-ecom/references/tresorerie.md`) |
| Un concurrent reprend le produit | répondre par ce qu'il ne peut pas reprendre vite (nouvelles créas, preuve réelle, lot mieux pensé), jamais par une baisse de prix seule |
| Chaque semaine du test | contrôle de valeur perçue, prix du marché et stock de la variante menée refaits (`veille-produit.md` §6 point 6) ; le verdict se relit dans la fiche suivante si l'un bouge |
| Un vendeur du même produit apparaît au plus à 50 % de notre prix (même quantité, port compris) | porte 3 repasse ORANGE ; la pub froide ne monte plus tant que le mécanisme ou le lot qui le contre n'est pas écrit |
| La variante menée est en rupture chez le fournisseur | pub de cette variante coupée (Le propriétaire), fournisseur de secours sollicité ; jamais vendue sans stock confirmé |

## 4. Budgets des formations contre le plafond du propriétaire
- Les formations annoncent 5 000 € de départ, 100 € par jour de test, 50 € par jour en campagne à budget partagé : ESTIMÉ (annoncés par des formations et des lives). Le guide d'opérateur lu le 28/11/2026 ajoute 2 000 € de trésorerie minimum (« loterie » en dessous) et dit qu'on ne lance rien sur Meta avec 300 € ; le même auteur donne 50 € par jour dans son texte et 100 € par jour dans sa vidéo ; sa procédure par créa coupe une créa à 50 € dépensés sans vente et à 100 € sous un ROAS de 1,2 (ESTIMÉ, annoncé). Le plafond se lit dans DECISIONS.md de chaque boutique, jamais recopié d'une autre (exemple : 150 € au total) ; sans plafond écrit, défaut de `expert-ecom/references/parametres-projet.md`.
- Mise à jour lue le 28/11/2026 (vidéo du même auteur, décembre 2025, plus récente que la vidéo de 100 € par jour) : il dit préférer 50 € par jour après de nombreux lancements, et sa procédure ne rend son premier verdict de montée qu'au jour 4, à 200 € cumulés (ESTIMÉ, annoncé ; seuils jour par jour et nouveaux indicateurs : ecom-ads, `references/recettes-operateurs.md`). CALCUL : 150 € arrêtent ce test au jour 3, avant ce verdict.
- Ce que 150 € achètent dans ces recettes (CALCUL du 28/11/2026) : 3 créas menées jusqu'au premier seuil de coupe de la procédure par créa, ou un jour et demi du test à 100 € par jour. Aucune de ces recettes n'est applicable : la fiche l'écrit en tête, l'écart est présenté au propriétaire, jamais imposé dans un sens ni dans l'autre (règle commune 5 : le plafond de DECISIONS.md fait foi). Le détail des recettes de test reste à ecom-ads.
- Règle : avec 150 €, on apprend une accroche et un clic ; on ne valide ni ne condamne un produit. La fiche le dit avant tout plan, et la porte 5 ne peut pas être VERTE sur ce seul budget.
- Un plan qui demande plus que le plafond : ramené dessous, ou marqué « dépasse le plafond, accord du propriétaire requis ».

## 5. Arrêter un produit
Le chiffre d'arrêt est posé par écrit avant la première dépense, et il est respecté le jour où il tombe ; s'attacher au produit et continuer de payer sans signal est l'erreur la plus chère après la trésorerie (`expert-ecom/references/erreurs-debutant.md`). Un arrêt est une décision du propriétaire, préparée par une fiche datée : ce qui a été appris, ce que ça a coûté, ce que la prochaine fiche change. Une journée sans vente ne fait pas un arrêt : le chiffre d'arrêt porte sur une durée ou un montant écrit d'avance (ecom-ads).
