# P&L mensuel et tableau de bord hebdomadaire

À charger pour « fais le P&L », « combien j'ai vraiment gagné », « fais le point de la semaine ». Rédigé le 2026-11-28, revu le 2026-11-28. Chiffres lus sur Shopify, sur les versements et sur les factures, jamais sur le tableau de bord d'une plateforme pub seul.

## 1. Le fichier `PNL-AAAA-MM.md` (un par mois, dans `strategie/`)
En tête : « réel » ou « prévisionnel » dans le titre, bloc de routage en puces de 25 mots au plus (SKILL.md §0.1 : étape, lu ce jour, manque, bloque l'ouverture, prêt à poser, à trancher), verdict en une phrase de 40 mots au plus avec DEUX mots du script : l'état des données (IRRÉALISTE, FRAGILE ou LISIBLE) ET le résultat (GAGNE, À L'ÉQUILIBRE ou PERD, bénéfice net de la colonne plan, équilibre = à 2 % près du CA net), suivi du montant : « LISIBLE, PERD 512 € ». Un mois qui perd ne s'écrit jamais seulement « LISIBLE ». Modèle de forme : `exemples/PNL-exemple-fictif-lampe-2027-01.md` (chiffres jamais repris).
Lignes, dans cet ordre (chaque montant avec son étiquette et sa source, les noms entre parenthèses sont les clés de `pnl.py`) :
1. Ventes brutes (`ventes_brutes`), moins remises (`remises` : codes, roue, remise automatique des lots), plus port facturé au client (`port_facture`) = CA encaissé.
2. Moins remboursements (`remboursements`) = CA net. **Définition unique du pack, celle de `pnl.py`** : CA net = ventes brutes - remises + port facturé - remboursements ; un litige perdu n'est pas retiré du CA, il est un coût (`litiges`, point 3). **Base des cotisations = CA net**, la même dans `pnl.py` et `decision-business/scripts/chiffrer.py` (ESTIMÉ : l'URSSAF retient les recettes encaissées, rabais et remboursements déduits ; à confirmer sur autoentrepreneur.urssaf.fr avant la première déclaration).
3. Moins coûts variables : coût produit, TVA facturée par le fournisseur, transport, droits et frais d'import, paiement, devise, emballage, provision retours, litiges.
4. Moins cotisations (taux x CA net) = marge avant marketing (CM2, `economie-unitaire.md` §2).
5. Moins pub HT x (1 + TVA de pub) (`tva_pub_pct`, 20 par défaut, `economie-unitaire.md` §1 point 12) et contenu (échantillons, UGC, envois à des créateurs) = CM3.
6. Moins frais fixes, au montant TTC de la facture : abonnement Shopify, applis, outils, CFE = bénéfice net réel.
7. Indicateurs : MER, MER d'équilibre, CPA maximal TTC et HT, CPA réel HT, panier moyen, part des nouveaux clients, taux de remboursement. Dès qu'un client revient, trois de plus (glossaire) : **nCAC** = pub TTC du mois / nouveaux clients du mois (comparé au CPA maximal : c'est lui qui dit si l'acquisition paie) ; **MER des nouveaux clients** = CA net des nouveaux clients / pub TTC ; **profit de la première commande** = CM2 de la première commande - nCAC, à côté du CM2 moyen des réachats sur 90 jours. Règle : on ne paie un nCAC au-dessus du CPA maximal que si le réachat MESURÉ (cohortes Shopify, 90 jours au moins) couvre l'écart ; un réachat espéré ne compte pas.
8. Colonnes obligatoires d'un prévisionnel (produites par le script) : plan ; au CPA maximal (`--pub-cpa-max`, le mois à l'équilibre) ; pire cas TVA de 20 % sur la vente tant que `statut-fiscal-fr.md` §4 est ouvert (`--pire-cas-tva`) ; « si ACRE accordée » quand elle est demandée (ligne `cotisations_acre_pct`, jamais comptée comme acquise). Le nombre de commandes vient du CPA plausible (`economie-unitaire.md` §5), pas d'un souhait : `--commandes=N` pour jouer le cas central et le meilleur cas.
9. Trésorerie : disponible, bloqué chez le prestataire de paiement, engagements des 14 prochains jours (`tresorerie.md`).
10. Cases « à trancher » (TVA du flux, TVA des services UE, GPSR, qui paie les droits, plafond HT ou TTC) : nommées, jamais remplacées par un chiffre inventé. La TVA du flux ouverte est aussi une LIGNE du tableau, juste sous le CA : « TVA du flux d'import : à trancher (SIE), non chiffrée » dans les colonnes plan et CPA maximal, le montant dans la colonne pire cas.
11. Date limite de commande pour la prochaine fête (bloc `date_limite`, §5).
12. Une décision pour le mois suivant (une seule), avec le seuil chiffré qui la ferait changer, et une ligne de sensibilités : effet en euros des deux postes les plus incertains (qui paie les droits, taux de cartes hors EEE, provision), recalculé par le script.

## 2. Où lire chaque chiffre réel (lecture seule, l'agent ne modifie rien)
| Chiffre | Où | Comment |
|---|---|---|
| ventes brutes, remises, retours, ventes nettes, port facturé, commandes | admin Shopify, Analyses, rapport des ventes du mois | connecteur Shopify (outil d'analyse en lecture, `run-analytics-query`) : `FROM sales SHOW gross_sales, discounts, returns, net_sales, shipping_charges, orders DURING last_month` ; requête exécutée telle quelle le 28/11/2026, acceptée, les 6 colonnes rendues (VÉRIFIÉ) ; un mois précis : `SINCE 2026-12-01 UNTIL 2026-12-31` à la place de `DURING last_month` ; nouveaux clients : même requête `GROUP BY new_or_returning_customer` (ces deux variantes acceptées le même jour) ; 0 ligne ou des zéros = aucune vente sur la période, pas une erreur. Repli si le connecteur manque ou refuse : Le propriétaire exporte Analyses > Rapports > « Ventes au fil du temps » en CSV sur le mois ; colonnes lues : ventes brutes, réductions, retours, ventes nettes, frais d'expédition, commandes (noms affichés de l'admin, à relire sur l'export) |
| part de chaque moyen de paiement | même connecteur | `FROM payments SHOW gross_payments, refunded_payments GROUP BY payment_gateway DURING last_month` (exécutée le 28/11/2026, acceptée, VÉRIFIÉ) ; sert à pondérer les frais (`economie-unitaire.md` §1 point 7) |
| frais de paiement, litiges, réserves, dates de versement | Shopify Payments, versements | export des versements (une ligne par transaction, frais compris) |
| pub HT et TVA facturée | factures Meta, TikTok, Google (centre de facturation) | montant HT, TVA facturée ou non (sert à trancher `tva_pub_pct`) |
| coût produit, port, TVA fournisseur | commandes passées chez le fournisseur ou dans DSers | une ligne par commande client ; écart de prix = alerte |
| droits et frais d'import | facture du transporteur ou du fournisseur | INCONNU tant qu'aucun colis n'est passé : pire cas |
| abonnements | facture Shopify et applis | montant TTC payé |
Règles : le réel remplace l'HYPOTHÈSE ligne par ligne, avec la date du remplacement ; la provision retours d'un mois passe à 0 dès que ses remboursements réels sont saisis (jamais les deux) ; un écart de plus de 5 % entre le CA Shopify et la somme des versements se cherche avant de conclure (réserve, litige, remboursement en cours).

## 2 bis. Contrôle quotidien, dès la première pub en ligne (3 lignes, chaque matin, dans le tableau de la semaine)
1. Pub TTC d'hier (toutes plateformes) contre CM2 d'hier (commandes Shopify d'hier x CM2 par commande du palier vendu).
2. Écart cumulé depuis le début de la semaine : somme des CM2 - somme des pubs TTC.
3. Décision du jour, écrite : si la pub TTC d'hier dépasse 2 fois le CM2 d'hier ET que l'écart cumulé est négatif depuis 3 jours, alors proposer au propriétaire de couper ou baisser (seuil HYPOTHÈSE de prudence, à recalibrer après 2 semaines ; ecom-ads applique ses règles de coupe). Sous 3 jours de données, on n'agit pas sur un seul jour.
Lecture : `FROM sales SHOW net_sales, orders SINCE -1d UNTIL today` par le connecteur (acceptée le 28/11/2026, VÉRIFIÉ ; la fenêtre inclut le jour en cours, donc lire avant les premières ventes du matin ou passer les dates exactes `SINCE AAAA-MM-JJ UNTIL AAAA-MM-JJ`), dépense lue dans le gestionnaire de pubs (HT, x 1,2). L'agent ne coupe rien lui-même.

## 3. Le fichier `TABLEAU-DE-BORD-AAAA-Sxx.md` (chaque semaine)
| Indicateur | Où le lire | Seuil d'alerte | Si le seuil est franchi |
|---|---|---|---|
| Sessions | rapport des sessions Shopify | à suivre | le trafic payé baisse : usure des créas (ecom-ads) |
| Taux d'ajout au panier | Shopify, entonnoir de conversion | sous environ 5 % (HYPOTHÈSE, à recalibrer sur 2 semaines réelles) | maillon page ou prix : ecom-page-produit, ecom-offre |
| Taux de paiement commencé | même rapport | moins de la moitié des paniers (HYPOTHÈSE) | frais ou délai découverts tard : port, délai, frais à la porte (`legal-vente-fr.md` §4) |
| Part des clics qui deviennent une session | gestionnaire de pubs : vues de la page de destination / clics sur le lien | sous 70 % (HYPOTHÈSE) | page lente ou placement qui clique par accident : vitesse de la page (ecom-page-produit), placements (ecom-ads) ; la valeur réelle remplace `clic_session_pct` |
| Conversion (commandes / sessions) | même rapport | à comparer au cas central de `economie-unitaire.md` §5 | sous le cas central sur plus de 1 000 sessions : la page, pas la pub |
| Coût par ajout au panier | gestionnaire de pubs (HT) | au-dessus de 20 % du panier moyen (repère de formateur, ESTIMÉ) | l'offre ou la page ne retient pas : ecom-ads décide, la base le signale |
| Portée et CPM de chaque test | gestionnaire de pubs | à écrire à côté de la dépense | un test à CPM élevé a touché peu de monde : il prouve moins pour le même argent |
| MER de la semaine | CA net Shopify / pub TTC de toutes les plateformes | sous le MER d'équilibre (calculé) | aucune hausse de budget ; chercher le maillon (ecom-ads diagnostic) |
| CM3 par commande | P&L de la semaine | négatif | couper ce qui le rend négatif (palier, pub, port) |
| Taux de remboursement | Shopify, remboursements / CA | au-dessus de 8 % (ESTIMÉ, repère de formation) | stop montée de budget, corriger qualité, promesse ou délai |
| Taux de litiges | prestataire de paiement | qui approche 1 % (ESTIMÉ) ; viser moins de 0,5 % (HYPOTHÈSE prudente) | stop scaling, SAV proactif, suivi de colis (ecom-retention) |
| Tickets SAV par commande | boîte de la boutique | au-dessus de 5 %, alarme à 10 % (ESTIMÉ) | lire les tickets, corriger la cause sur la page |
| Délai réel moyen | dates commande et livraison | au-dessus du délai affiché | e-mail proactif aux clients en attente, délai affiché corrigé le jour même |
| Note des avis | appli d'avis | sous 3,5 à 3,7 étoiles (ESTIMÉ) | arrêter de monter le budget |
| Part de nouveaux clients | Shopify | à suivre | un MER qui tient grâce aux anciens clients ne prouve pas l'acquisition |
| Délai pub payée, argent disponible | dates des débits pub et des versements | plus de 7 jours (ESTIMÉ, repère de formation) | couverture de trésorerie recalculée avant toute hausse (`tresorerie.md` §2) |
| Ensembles de pubs coupés récemment | gestionnaire de pubs, fenêtre d'attribution | des ventes attribuées en retard les remettent au-dessus de l'équilibre | ecom-ads décide de les rallumer ; le jugement final reste les ventes Shopify |
Seuils fixes des formations (« MER sous 2 = pas rentable », « marge de contribution sous 15 % = danger », ESTIMÉ, annoncés) : affichés comme repères, jamais à la place du MER d'équilibre et du CM3 calculés pour CE produit et CE statut ; un tableau de bord de formation sans cotisations URSSAF ni TVA réelle surestime le profit.
L'entonnoir dit OÙ ça casse : beaucoup de sessions et peu de paniers = page ou prix ; des paniers mais peu de paiements commencés = surprise au panier (port, délai) ; des paiements commencés mais peu de commandes = paiement ou confiance. Sous 30 commandes, une seule commande fait bouger un taux de plusieurs points : on lit les cas un par un, pas les pourcentages.

## 4. Entrée de `scripts/pnl.py`
```
{"mois": "AAAA-MM", "commandes": n, "tva_pub_pct": 20,
 "a_trancher": ["question écrite"],
 "lignes": {"ventes_brutes", "remises", "port_facture", "remboursements",
            "cotisations_pct", "cotisations_acre_pct (facultatif)", "impot_profit_pct (facultatif : société, LLC, Ltd ; impôt sur le bénéfice positif, colonne « Bénéfice après impôt »)",
            "cout_produit", "tva_fournisseur", "transport", "droits_import", "frais_paiement",
            "frais_devise", "emballage", "provision_retours", "litiges",
            "pub", "contenu", "abonnements", "autres_impots"},
 "plausible": {"cpm": [min, max], "ctr_lien_pct": [min, max], "cvr_pct": [min, max],
               "clic_session_pct (facultatif, défaut [60, 85])": [min, max], "coef_saison (facultatif)",
               "central": {"cpm", "ctr_lien_pct", "cvr_pct", "clic_session_pct (défaut 75)"}},
 "date_limite": {"jour_j": "AAAA-MM-JJ", "traitement_max_ouvres", "transport_max_ouvres", "marge_ouvres"},
 "tresorerie": {"disponible", "pub_par_jour", "fournisseur_par_jour"}}
```
- Chaque ligne : `{"valeur", "etiquette", "source", "par_commande": true}` (multipliée par `commandes`) ou `0`. Un nombre nu non nul passe mais rend le verdict FRAGILE (« non étiqueté »).
- Refus net (le script s'arrête et donne la liste des clés valides) : clé inconnue ou mal tapée, `ventes_brutes` absent, `cotisations_pct` absent, étiquette absente ou hors échelle.
- Poste attendu absent (remises, port, remboursements, chaque coût variable, pub) : compté 0, signalé « absent », verdict FRAGILE. On écrit 0 explicitement quand le poste est vraiment nul.
- Verdicts, deux axes calculés par le script : données = LISIBLE (tout étiqueté VÉRIFIÉ ou ESTIMÉ, aucune case ouverte), FRAGILE (une HYPOTHÈSE, un INCONNU, un poste absent, un nombre nu ou une case à trancher) ou IRRÉALISTE (CPA du plan sous le meilleur cas plausible) ; résultat = GAGNE, À L'ÉQUILIBRE (bénéfice net à 2 % près du CA net) ou PERD, avec la phrase « le mois gagne / perd X € » (`resultat`, `phrase_resultat`). Alerte en plus quand le CM3 par commande est négatif.
- `python scripts/pnl.py --test` doit afficher OK avant usage. Exemple de FORME : `exemples/entree-pnl-fictif-lampe-2027-01.json` ; chaque entrée réelle s'écrit neuve depuis les fichiers du jour (SKILL.md §5 étape 4), jamais en recopiant une entrée d'`exemples/`.

## 5. Date limite de commande pour une fête
- Formule : jour J (dernier jour de livraison utile, le 24/12 pour Noël) moins (traitement fournisseur maximal + transport maximal + 2 jours de marge), en jours ouvrés du lundi au vendredi, fériés de France métropolitaine exclus (fixes, plus lundi de Pâques, Ascension et lundi de Pentecôte, calculés depuis la date de Pâques). Calcul par le bloc `date_limite` de `pnl.py`. Les fériés chinois (Nouvel An, Fête nationale d'octobre) ne sont pas comptés : ils arrêtent les usines et les entrepôts une à deux semaines, donc une fête dont la fenêtre les croise (Saint-Valentin, rentrée) prend le délai de traitement écrit par le fournisseur pour cette période (HYPOTHÈSE d'opérateur, à demander par écrit).
- Le transport pris est le pire délai MESURÉ (échantillon, premières commandes). Sans mesure, le délai maximal annoncé par le fournisseur, marqué ESTIMÉ, et le délai affiché sur le site s'il est plus long.
- Règles : la date affichée sur la boutique est celle du calcul, jamais plus tard ; si la boutique ne peut pas ouvrir au moins 7 jours avant la date limite, la fête est perdue pour la pub froide : on ne monte pas un plan « spécial fête », on garde la date pour l'organique et la carte cadeau.

## 6. Règles d'opérateur
- Un ROAS de campagne n'est pas un ROAS d'entreprise : le mois se juge au MER et au bénéfice net.
- Un CA qui monte avec une pub qui monte plus vite, c'est payer pour travailler.
- Un prévisionnel ne part jamais d'un nombre de ventes voulu : il part du budget et du CPA plausible ; le nombre voulu devient une ligne « plafond haut » avec le CPA qu'il suppose.
- Les prélèvements récurrents (abonnement, si un jour) sortent du suivi des pubs, sinon le CPA est faux.
- Chiffres réels remplacent les HYPOTHÈSES dès qu'ils existent ; la date du remplacement est écrite.
