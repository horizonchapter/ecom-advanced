# Paramètres du projet : ce qui se lit dans le dossier de la boutique, jamais dans le skill

À charger dès qu'un calcul, un plan ou un verdict dépend d'un marché, d'une devise, d'un statut, d'un fournisseur ou d'un plafond (règle commune 5). Réécrit le 2026-11-28 (choix de conception : le pack sert à TOUTE boutique, de TOUT pays, de TOUTE niche ; aucun défaut ne vient d'un projet).

## 0. Principe
- Le pack ne contient aucun défaut de projet : ni pays, ni devise, ni langue, ni statut d'entreprise, ni origine de fournisseur, ni plafond. Tout se lit CE JOUR dans le dossier de LA boutique (STATE.md, DECISIONS.md, OFFRE.md, FICHE-PRODUIT, `administratif/`), avec le nom du fichier et la date de la ligne lue.
- Paramètre absent : le skill ne choisit pas en silence. Il fait l'une de ces deux choses, dans cet ordre :
  1. **Poser la question** (une question courte à la fois, trois options A/B/C quand c'est un choix, avec ce que chacune change : taxes, délais, langue, coût). Les questions d'un lancement sont groupées dans la fiche de §3.
  2. **Présenter les options côte à côte** quand la réponse ne bloque pas le travail : le calcul ou le plan s'écrit pour chaque option plausible (par exemple deux colonnes de TVA), étiqueté « option, non décidée ».
- Seules exceptions, et elles sont des POSITIONS PRUDENTES DE CALCUL, jamais des décisions : (a) fournisseur d'origine inconnue = importé (pire cas : droits, TVA du flux, délai) ; (b) statut inconnu = non assujetti à la TVA, TVA de pub non récupérée (pire cas) ; (c) plafond de ROAS non écrit = repère du script `ROAS_PLAFOND_DEFAUT` (HYPOTHÈSE d'opérateur, dite à côté du chiffre). Chaque réponse qui s'en sert l'écrit : « position prudente du pack, non décidée par le propriétaire ».
- Une valeur écrite dans un exemple ou un contre-exemple n'est jamais un paramètre (même celle d'un projet réel).

## 1. Table des paramètres
| Paramètre | Où le lire | Rien d'écrit : ce que fait le skill | Ce qui en dépend |
|---|---|---|---|
| Boutique concernée | STATE.md (dossier nommé) | demande laquelle | tout |
| **Marché(s) de vente** (pays, un ou plusieurs) | DECISIONS.md, OFFRE.md (livraison) | question + options de `marche-pays.md` §2 ; aucun chiffre de pays tant que non écrit ; les fiches de `marches-monde.md` servent à CHOISIR, pas à décider | taxes, légal, paiements, livraison, ton, pub |
| **Devise de vente** et devise d'achat fournisseur | OFFRE.md, FOURNISSEUR.md | déduite du marché une fois celui-ci écrit, confirmée par question ; `devise` obligatoire dans les entrées de `pnl.py` pour un montant avec unité | prix, change, frais de devise (`economie-unitaire.md` §10) |
| **Langue du client** | DECISIONS.md, MARQUE.md | déduite du marché, confirmée ; pays multilingue (Belgique, Suisse, Canada, Finlande) : une décision par langue | page, pub, SAV, mentions |
| **Statut de l'entreprise** (pays, forme, assujettissement à la TVA ou équivalent) | `administratif/MON-ENTREPRISE.md` ou équivalent | question avec les options du pays (`statut-fiscal-fr.md` §9 à §12) ; calcul prudent (b) | TVA de vente, TVA de pub, cotisations ou impôt, seuils, déclarations |
| Taux de cotisations ou d'impôt retenu en % du CA (`cotisations_pct`) | MON-ENTREPRISE.md, avis de l'administration | question ; société, LLC, Ltd : `cotisations_pct` à 0 étiqueté et `impot_profit_pct` (impôt sur le bénéfice, taux donné par le comptable) ; sans l'un ni l'autre, `pnl.py` alerte « impôt sur le bénéfice NON compté » | marge nette, bénéfice après impôt |
| Taxe de vente du marché (taux de TVA, GST, sales tax) | `marches-monde.md` fiche du pays, relue sur la source officielle datée | repère du script `TVA_STANDARD` (ESTIMÉ) ou refus si le taux sert au calcul ; US et Canada : taxe en sus, calcul par État ou province | prix TTC, CM2, pire cas |
| Origine du fournisseur (même zone douanière que le client, ou importé) | FICHE-PRODUIT, FOURNISSEUR.md | position (a) | droits, TVA du flux, délai, marquage d'origine |
| Plafond de budget de pub (montant, HT ou TTC, période, devise) | DECISIONS.md de LA boutique | aucun : plan « NON LANÇABLE » jusqu'à un plafond écrit ; à côté, le budget minimal qui juge des accroches (`ecom-ads/scripts/plan_test.py`) | plan de test |
| Lecture du plafond (HT ou TTC) | même ligne | plan chiffré aux deux lectures (`mode-business.md` §3) | plan |
| Plafond de ROAS (le plus haut que le propriétaire croit tenir) | DECISIONS.md | position (c) | verdict à deux lignes : au plafond du propriétaire et au repère ; « REFUSÉ par le plafond seul » |
| Produit prioritaire | DECISIONS.md | aucun : pas d'alerte « dispersion » | dispersion |
| Stade de la boutique | STATE.md | pas ouverte, 0 vente | blocages d'ouverture en tête |
| Consigne créative (qui écrit les hooks, ton) | DECISIONS.md, retours.md | le skill propose, le propriétaire tranche | rien |
| Trésorerie disponible pour la pub | STATE.md ou réponse | INCONNU | couverture non calculée |
| Niche et type de produit | FICHE-PRODUIT | classé dans une ligne de `reglementation-par-type.md` §1 et `regard-critique-types.md` §3 ; aucune niche n'est « la » niche du pack | légal, preuve, délai, économie |

## 2. Effet de l'origine, du statut et du marché sur le calcul (`pnl.py`, `offre.py`, `porte2.py`)
Les clés se posent à la racine de l'entrée (liste complète : docstring de `scripts/pnl.py`) : `pays`, `devise`, `statut_tva` (`franchise` | `assujetti` | `taxe_en_sus`), `taux_tva_vente_pct`, `tva_pub_pct`, `origine` (`importe` | `local` ; anciens noms `hors_UE` et `UE` acceptés), `feries`, et pour l'unité `droits_pct_valeur`, `taux_change_achat`.
- **Importé** (position prudente) : droits (montant par colis, et pourcentage de la valeur si le marché en prélève : `marches-monde.md`), frais de dossier éventuels, TVA ou taxe du flux à trancher avec sa colonne pire cas, délai long.
- **Local** (même zone douanière que le client) : ni droits ni TVA d'import ; la taxe facturée par le fournisseur est un coût si le vendeur ne la récupère pas.
- **Non assujetti** (franchise, ou seuil non atteint) : la taxe de vente n'est pas dans le prix ; la taxe de pub et d'achat est un coût ; le pire cas est que le seuil soit dépassé.
- **Assujetti** : la taxe de vente est retirée du prix TTC (taux du pays), la taxe de pub et d'achat se récupère (`tva_pub_pct` 0). Un repère de ROAS venu d'une formation tenue en société se compare à cette colonne, jamais à celle d'un non assujetti.
- **Taxe en sus** (États-Unis, Canada : sales tax ajoutée au prix affiché, collectée pour l'État) : le CA du vendeur est hors taxe, la taxe n'entre ni dans la marge ni dans les cotisations ; ce qui compte est de savoir où elle est due (nexus : `marches-monde.md` fiche US).
- Pays, statut ou origine inconnus : le script le dit dans les entrées fragiles et refuse ce qui exige le taux (assujetti sans taux).

## 3. Fiche de lancement : les questions à poser quand rien n'est écrit
À poser dans cet ordre, une à la fois, chacune avec ses options et leurs conséquences (la base écrit les réponses datées dans DECISIONS.md de la boutique, le propriétaire valide) :
1. Où vit le propriétaire et où est (sera) immatriculée l'entreprise ? (`statut-fiscal-fr.md` §9 : ouvrir à l'étranger)
2. Quel marché ou quels marchés de vente, dans quel ordre ? (`marche-pays.md` §2, `marches-monde.md`)
3. Quel statut : personne physique, micro, société, LLC, Ltd ? Assujetti ou non à la TVA ?
4. D'où vient le produit : fabricant local, même zone douanière, hors zone, stock en pays tiers ?
5. Quelle devise de vente et d'achat ? Compte de paiement, passerelle et pays de la passerelle ?
6. Quelle niche ou quel type de produit, et quel prix visé ?
7. Quel plafond de test, HT ou TTC, dans quelle devise ? Quelle trésorerie ?
8. Quelle langue, quel ton, qui écrit les textes en natif ?
Une réponse « je ne sais pas » est écrite telle quelle (INCONNU) et la fiche indique le coût de ne pas savoir.

## 4. Règles de lecture
- Deux fichiers qui divergent : la ligne datée la plus récente gagne, l'écart est écrit en tête.
- Un paramètre écrit pour un autre marché ou un autre produit s'applique tel quel et la question « ce plafond vaut-il pour <produit, marché> ? » entre dans les gestes du propriétaire.
- Une position prudente n'est jamais présentée comme une décision ; la réponse dit « position prudente du pack (parametres-projet.md) » à côté du chiffre.
- Plusieurs marchés : une entrée de calcul PAR marché (taxe, port, frais, change différents) ; jamais une moyenne.
- Un chiffre de marché lu dans `marches-monde.md` porte son étiquette et sa date de revérification ; passée la date, il se rouvre à la source avant usage.
