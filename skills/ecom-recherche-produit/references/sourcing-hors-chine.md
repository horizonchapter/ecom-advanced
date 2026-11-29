# Sourcer hors de Chine : UE, Turquie, Inde, Vietnam, États-Unis

Version 0.6.0, rédigé le 2026-11-29. À charger avec `sourcing.md` quand la Chine est écartée, ou quand un devis chinois ne passe pas la porte 2 (droits, délai, saison, mention « fabriqué en »). Rien n'est recommandé par pays : on compare des coûts rendus. Sources : accords commerciaux lus en extrait de recherche le 2026-11-29 (ESTIMÉ, pages officielles non rouvertes) ; tout taux de droit est INCONNU ici et se lit sur la page officielle du pays d'arrivée, le jour du devis (`expert-ecom/references/regles-datees.md`). Revérifier le 2027-05-29. Le propriétaire écrit et paie ; l'agent prépare (interdit de l'agent).

## 1. Quand sortir de Chine (4 raisons chiffrables, une suffit)
1. **Droits ou taxes d'arrivée** : le droit additionnel lié au pays d'origine fait passer le coût rendu au-dessus du seuil de la porte 2. Test : relancer `scripts/porte2.py` avec `droits_pct_valeur` du pays d'origine alternatif.
2. **Délai** : le pire délai mesuré dépasse 20 jours ouvrés en pub payante (porte 4 ROUGE) ou la saison se ferme avant l'arrivée (`saisonnalite.md`).
3. **Mention d'origine** : l'argument de vente est « fabriqué dans le pays » (États-Unis : règle FTC « Made in USA » du registre ; UE : indication d'origine) : un produit assemblé en Chine ne le porte pas, la fiche écrit « origine = pays de fabrication réelle ».
4. **Qualité ou conformité** : le produit de textile, de contact alimentaire ou d'enfant exige des essais que seul un fournisseur local ou régional rend faciles à contrôler.
Contre-règle : sortir de Chine pour un produit qui ne passe pas la porte 2 AVANT d'avoir comparé le coût rendu est une dépense de temps ; un coût rendu hors Chine est TOUJOURS comparé à la ligne chinoise, pas à un souhait.

## 2. Comparer par coût rendu (un tableau, quatre lignes, même produit)
Coût rendu par unité = achat + transport par unité + droits et taxes d'importation (non récupérables) + part de retours et de casse. Illustration FICTIVE (HYPOTHÈSE, produit : torchon en lin, vente en France, colis de moins de 150 EUR, jamais des prix à reprendre) :
| Origine | Achat | Transport | Droits | Coût rendu | Délai (ESTIMÉ) | Remarque |
|---|---|---|---|---|---|---|
| Chine | 3,20 | 4,20 | 3,00 (forfait par catégorie, `recherche-par-marche.md` §4) | 10,40 | 15 à 30 jours | quantité minimale basse, qualité variable |
| Turquie | 4,60 | 3,80 | 0 ou 3,00 : INCONNU (le forfait s'applique-t-il à un colis couvert par un certificat de libre circulation ? question au transitaire) | 8,40 à 11,40 | 5 à 10 jours | union douanière avec l'UE, voir §3 |
| Portugal | 6,90 | 2,90 | 0 | 9,80 | 3 à 6 jours | quantité minimale plus haute, paiement souvent d'avance |
| Inde | 3,90 | 4,50 | 3,00 | 11,40 | 12 à 25 jours | accord UE-Inde conclu en janvier 2026, pas en vigueur (§3) |
Lecture : le moins cher à l'achat n'est pas le moins cher rendu ; l'écart de délai (3 jours contre 30) se chiffre en jours de saison et en risque de compte publicitaire (`SKILL.md` §1 règle 5). Chaque ligne se refait avec les vrais devis ; le tableau de la fiche garde la ligne chinoise comme référence.

## 3. Pays par pays : forces, documents, pièges (ESTIMÉ, savoir d'opérateur et guides tiers)
| Pays | Forces typiques | Pour l'arrivée | Pièges |
|---|---|---|---|
| UE (Portugal, Pologne, Italie, Espagne, Allemagne) | textile, chaussures, cuir, mobilier, bougies, savonnerie, jouets en bois ; délais courts, retours possibles | aucun droit entre pays de l'UE ; TVA du pays de livraison ; fournisseur et acheteur assujettis : numéros de TVA intracommunautaires valides | quantité minimale souvent de 100 à 500 pièces (ESTIMÉ) ; paiement d'avance ; marque blanche rare ; prix d'achat 1,5 à 2,5 fois celui d'Asie (HYPOTHÈSE) |
| Turquie | textile, linge de maison, bijoux, céramique, cuir, articles de cuisine | union douanière avec l'UE : droits de douane supprimés pour les produits industriels en libre circulation, prouvée par un certificat A.TR, qui prouve la circulation et non l'origine (ESTIMÉ : guides de transitaires, 2026-11-29) ; TVA, produit et règles de sécurité s'appliquent quand même | pour l'origine : EUR.1 ou déclaration ; certaines matières ou aciers ont des règles propres (ESTIMÉ) ; inflation locale : devis valables peu de jours ; vers le Royaume-Uni et les États-Unis, règles d'accord et de tarif différentes : lues à part |
| Inde | textile et broderie, tapis, bijoux fantaisie, cuir, artisanat, bois, laiton | accord UE-Inde conclu le 27 janvier 2026 mais non entré en vigueur, probablement pas avant début 2027 (ESTIMÉ : analyse d'un cabinet, 2026-11-29) : aujourd'hui, droits habituels du pays d'arrivée ; accord Royaume-Uni-Inde signé en 2025, entrée en vigueur à lire (INCONNU) ; États-Unis : droit additionnel lié à l'Inde, INCONNU ici, à lire sur la page officielle | pays de grande diversité de qualité : échantillon obligatoire ; délais de fête locale ; paiement par virement ou lettre de crédit ; certificat d'origine non préférentiel |
| Vietnam | mobilier, vêtements, chaussures, objets en bois et bambou, café (hors pack) | accord UE-Vietnam en vigueur depuis 2020 (savoir d'opérateur, ESTIMÉ : à relire) : droits réduits ou nuls sur preuve d'origine ; États-Unis : droit additionnel lié au Vietnam, INCONNU ici | beaucoup de produits « assemblés » avec des composants chinois : l'origine préférentielle exige une règle d'origine respectée ; quantité minimale élevée |
| États-Unis (fournisseur domestique) | mobilier, vêtements, bougies, pet, outdoor ; marketplaces de gros (Faire) ; impression à la demande avec stock local | aucun droit ; sales tax de revente : certificat de revente du vendeur de gros ; livraison en 2 à 5 jours | prix d'achat 2 à 4 fois celui d'Asie (HYPOTHÈSE) ; marges plus étroites : porte 2 à relancer ; « Made in USA » exige « toutes ou presque toutes » les étapes aux États-Unis (règle FTC, registre) |
| Mexique ou Canada vers États-Unis | produits assemblés régionaux | règles d'origine de l'accord régional : preuve d'origine, pas un simple pays d'expédition | origine confondue avec expédition : le droit se paie sur l'origine |
Règle commune : le pays d'ORIGINE (où le produit est fabriqué) fixe le droit, pas le pays d'EXPÉDITION (d'où part le colis). Un colis expédié de Turquie mais fabriqué ailleurs n'a pas les droits de la Turquie.

## 4. Où chercher (gratuit d'abord, aucun compte créé par l'agent)
1. Annuaires gratuits : Europages et Kompass (Europe), IndiaMART (Inde), Thomasnet (États-Unis), les annuaires d'exportateurs de la chambre de commerce du pays ; filtrer par produit et par région.
2. Marketplaces de gros avec filtre de pays : Alibaba (champ « pays d'origine »), Faire (États-Unis), Ankorstore (Europe) : un compte gratuit se crée par le propriétaire (interdit de l'agent), jamais par l'agent.
3. Salons professionnels : listes d'exposants consultables sans inscription (Maison&Objet et Ambiente pour la maison, par exemple) : un fournisseur qui expose possède déjà un catalogue, une quantité minimale et une certification.
4. Les mêmes fiches fournisseur que dans `sourcing.md` §2, avec 3 critères en plus : certification textile ou sécurité lisible, ancienneté de la société, preuve d'exportation vers le pays visé (un client déjà livré dans le pays).
5. Outils payants (annuaires premium, abonnements d'agents) : proposés au propriétaire avec le coût, jamais pris.

## 5. Devis : cinq questions de plus qu'avec la Chine (anglais simple, message envoyé par le propriétaire)
1. « What is the MOQ per color and per size, and is a sample order possible below the MOQ? » : la quantité minimale hors Chine est la première barrière.
2. « Which Incoterm is your price (EXW, FCA, DAP, DDP), and who pays duties and taxes at destination? » : un prix sans Incoterm n'est pas comparable.
3. « Can you supply the proof of origin required for <country of delivery> (A.TR, EUR.1, origin declaration), with the HS code you used? » : sans preuve, aucun droit réduit.
4. « Are the product tests available (textile, food contact, toy, electrical) in the language of the destination market, with the test date? » : la conformité du pays visé se lit avant la commande.
5. « What are the payment terms: deposit, balance before shipping, or on delivery? » : un acompte de 30 % est courant, 100 % d'avance est un risque ; le propriétaire paie, jamais l'agent.
Réponse sans les points 2 ou 3 : le devis est INCOMPLET ; la fiche écrit « coût rendu INCONNU » et ne note pas la porte 2 VERTE.

## 6. Cas limites
- Fournisseur qui propose « hors Chine » mais dont les photos viennent d'une usine chinoise connue : demander la visite en vidéo de l'atelier et un échantillon fabriqué ; revendeur déguisé = porte 4 ROUGE.
- Un fournisseur local plus cher qui fait passer un produit de REFUSÉ à À TESTER : la fiche écrit les DEUX lignes (chinoise de référence et locale) et la décision du propriétaire sur le surcoût.
- Pays d'origine et accord commercial changent : chaque ligne du tableau §2 porte sa date et se relit avant la commande, pas seulement avant la fiche.
