# Mode business : recoupement des blocages, lecture, calcul, cas limites

À charger dès que la base rend elle-même un livrable (P&L, tableau de la semaine, trésorerie, statut) et à la première réponse e-commerce du jour. Rédigé le 2026-11-28 (détail sorti de SKILL.md §0 et §5 pour l'alléger, puis complété : pas à pas exécutable et cas limites).

## 1. Recoupement des blocages (SKILL §0.4)
- **Où** : dans le dossier du projet e-commerce, état = `STATE.md`, décisions = `DECISIONS.md`, entreprise = `administratif/MON-ENTREPRISE.md` ; dossier de la boutique = celui que nomme STATE.md, ses livrables dans `strategie/`, ses propres DECISIONS.md et STATE.md s'ils existent (ils priment pour cette boutique). Deux boutiques ou aucune nommée : le dire en tête et demander laquelle. Autre client ou autre projet : son dossier, jamais celui du propriétaire. Paramètre absent : défaut de `parametres-projet.md`, dit comme tel.
- **Quand** : à la première réponse e-commerce du jour ; complet à nouveau en mode business, avant l'ouverture, ou quand le propriétaire annonce qu'un point a bougé.
- **Comment** : chaque point « bloque » de STATE.md est confronté à sa source (MON-ENTREPRISE.md, `strategie/`, réglage lu par le connecteur en lecture). Levé = retiré, avec sa preuve. Texte prêt mais pas publié = « prêt, à poser ». Seul le manque réel « bloque ». Liste de référence : `legal-vente-fr.md` §7 (17 questions) et porte 5 de `carte-a-z.md`.
- **Trace** : UNE ligne datée en fin de STATE.md du projet, « blocages recoupés le AAAA-MM-JJ par expert-ecom : bloque n, prêt n, à trancher n ». Les réponses suivantes du jour la réutilisent sans relire. C'est la seule écriture de la base hors de `strategie/` (règle propre à la base, à inscrire au contrat de lecture par le mainteneur du pack).

## 2. Lire CE JOUR, dans cet ordre
1. STATE.md et DECISIONS.md du projet : plafonds, prix, marché ; la dernière ligne datée fait foi. Le livrable cite sa date et la valeur qu'elle remplace ; chaque valeur de l'entrée du script est comparée à ces lignes.
2. `strategie/OFFRE.md` (prix, lots, port), puis MARQUE.md si le livrable cite le nom.
3. MON-ENTREPRISE.md : SIRET, date de début, options (versement libératoire, rythme URSSAF), ACRE, CFE, compte dédié.
4. Chiffres réels (`pnl-tableau-de-bord.md` §2) : rapport des ventes par le connecteur Shopify en lecture (ou export CSV du propriétaire), rapport des paiements par passerelle, export des versements, factures de pub (HT, TVA facturée ou non), commandes fournisseur.
Un fichier absent est dit en tête, avec le skill qui le produit.

## 3. Règles du calcul et du livrable
- `Terminé = <fichier> avec chaque poste étiqueté, verdict en une phrase (deux mots du script), cases « à trancher » nommées, une décision et son seuil`, écrit avant le travail.
- Calcul par script, jamais de tête : `python scripts/pnl.py entree.json --pub-cpa-max --pire-cas-tva` (mois), `--commandes=N` (cas central et meilleur cas), `python scripts/pnl.py --unite unite.json` (par palier : CPA maximal, plafond, ROAS à -20 %, tranche cible, coût par ajout au panier), `python scripts/pnl.py --ecart <visiteurs> <taux %>` (avant tout test). `python scripts/pnl.py --test` affiche OK avant usage. Scénarios d'une décision : `decision-business/scripts/chiffrer.py` (même base de cotisations).
- L'entrée du script s'écrit neuve, poste par poste, depuis les fichiers lus au §2 ; une entrée d'`exemples/` n'est jamais réutilisée, même pour le même produit.
- Plafond de pub sans « HT » ni « TTC » écrit : lecture prudente = ce qui sort du compte (TTC, donc plafond / 1,2 diffusé), plan chiffré aux deux lectures, question dans les « à trancher ». Frais de paiement : `economie-unitaire.md` §1 point 7, jamais un taux de blog.
- Fiscal ou social ouvert (TVA du flux, TVA des services UE, opérateur GPSR, REP textile) : jamais tranché par l'agent. TVA du flux ouverte = une LIGNE « TVA du flux d'import : à trancher (SIE), non chiffrée » sous le CA ET la colonne pire cas. Ligne « à trancher par un professionnel : <question écrite, prête à envoyer par le propriétaire> ».
- Chaque P&L donne la prochaine échéance (ACRE, CFE, URSSAF, factures électroniques) et les jours restants (`statut-fiscal-fr.md` §8).
- Fin du livrable : UNE décision proposée (deux choix écrits si le plafond ne tient pas), le seuil chiffré qui la ferait changer, la sensibilité aux deux postes les plus incertains.
- Un seuil légal ou un taux est relu à sa date de revérification (`regles-datees.md`) ; passée la date : « à revérifier » et la source officielle à ouvrir.

## 4. Pas à pas d'un P&L de mois réel (pour qui l'exécute la première fois)
1. Écrire le « Terminé = ».
2. Lancer `python scripts/pnl.py --test` : OK attendu.
3. Lire les fichiers du §2 dans l'ordre ; noter leur date.
4. Connecteur Shopify : `FROM sales SHOW gross_sales, discounts, returns, net_sales, shipping_charges, orders SINCE AAAA-MM-01 UNTIL AAAA-MM-JJ` ; puis la même requête `GROUP BY new_or_returning_customer` ; puis `FROM payments SHOW gross_payments, refunded_payments GROUP BY payment_gateway` sur les mêmes dates.
5. Demander au propriétaire l'export des versements du mois et les factures de pub (l'agent ne se connecte à aucun compte).
6. Écrire `strategie/entree-pnl-AAAA-MM.json` : une ligne par poste, avec valeur, étiquette et source ; 0 écrit quand le poste est vraiment nul.
7. Lancer le script avec `--pub-cpa-max --pire-cas-tva` ; lire les alertes une par une.
8. Écrire `strategie/PNL-AAAA-MM.md` dans la forme de `exemples/PNL-exemple-fictif-lampe-2027-01.md` (jamais ses chiffres).
9. Ajouter l'échéance suivante, les « à trancher », la décision et son seuil.
10. Relire avec la liste de SKILL §9, puis faire contrôler par un autre agent (contrôle par un autre agent).

## 5. Cas limites qui cassent un P&L (l'ancien les cherche d'abord)
- **Commande test** de la porte 6 (payée puis remboursée par le propriétaire) : retirée des ventes ET des remboursements, écrite à part ; sinon le taux de remboursement explose.
- **Remboursement d'une vente d'un mois précédent** : il compte dans le mois où il sort (Shopify le range ainsi) ; le dire, sinon le mois paraît pire qu'il n'est.
- **Pub facturée le mois suivant** (seuil de facturation, facture mensuelle) : la dépense du mois se lit dans le gestionnaire de pubs, pas sur la facture.
- **Litige ouvert** en fin de mois : montant contesté + frais comptés perdus tant que le gain n'est pas versé.
- **Réserve ou retenue** du prestataire : ce n'est pas une perte mais du cash bloqué ; ligne de trésorerie, pas de P&L.
- **Commandes non encore expédiées** : coût fournisseur payé ou dû ce mois, compté ; un fournisseur payé le mois suivant est quand même un coût du mois de la vente.
- **Colis de plus de 150 €** (gros lot, upsell) : droits et TVA de droit commun, IOSS impossible (`economie-unitaire.md` §9).
- **Mois à cheval sur l'ACRE** : colonne « si ACRE accordée » pour les seuls mois avant sa fin ; jamais comptée comme acquise.
- **Devise** : fournisseur ou appli payés en dollars : frais de conversion de la banque, lus sur le relevé.
- **Mois sans vente** : P&L quand même (abonnements, pub de test, CFE) ; résultat PERD écrit, déclaration URSSAF à 0 € rappelée.
- **Repères chiffrés de départ** (tous ESTIMÉ ou HYPOTHÈSE, datés dans `regles-datees.md`) : CPM 7 à 15 €, CTR lien 0,8 à 1,5 %, part de session 60 à 85 %, conversion 0,5 à 2,5 %, provision retours 5 %, part PayPal 20 %, litige 15 € ; chacun remplacé par le réel dès 50 clics ou 30 commandes, avec la date du remplacement.

## 6. Quelle référence charger selon la question (SKILL.md §5 étape 3)
3. Charger la référence de la question :
   - marge, CM1 à CM3, CPA maximal et plausible, ROAS d'équilibre, cible et à -20 %, upsell, test fiable : `references/economie-unitaire.md` ;
   - P&L, tableau de la semaine, entonnoir, où lire les chiffres, date limite d'une fête : `references/pnl-tableau-de-bord.md` ;
   - cash, réserve, PayPal, plan de crise : `references/tresorerie.md` ;
   - statut et fiscal : France (micro, cotisations, ACRE, CFE, compte dédié, TVA, OSS, IOSS) `references/statut-fiscal-fr.md` §1 à §8 ; tout autre pays, ouvrir à l'étranger, mécanismes de taxe (GST, sales tax, TVA britannique) même fichier §9 à §12 ;
   - responsabilité, colis perdu, rétractation, retours, GPSR, assurance, textile, frais à la porte, boutique clone, accessibilité : `references/legal-vente-fr.md` (France §1 à §7, autres marchés §8) ;
   - catégorie de produit à régime propre (cosmétique, électrique, piles, jouet, animal, bougie, contact alimentaire, mode, bijoux, bébé, sport, auto, jardin, abonnement) : `references/reglementation-par-type.md` (UE §1 à §9, autres marchés §10, niches §11) ;
   - plafond, marché, fournisseur ou statut non écrits : `references/parametres-projet.md` ;
   - choisir ou ordonner les marchés : `references/marche-pays.md` ; fiche d'un marché (États-Unis, Canada, Royaume-Uni, Australie, Nouvelle-Zélande, UE et ses grands pays, Suisse, Golfe, Amérique latine) et niches par marché : `references/marches-monde.md` ; outil payant : `references/outils-couts.md`.

## 7. Échéances courtes avant la première vente (SKILL.md §6)
- Échéances courtes à ne pas rater, selon le statut et le pays LUS dans le projet : micro française : ACRE (60 jours), CFE, compte dédié (`references/statut-fiscal-fr.md` §8) ; LLC américaine : EIN, permis de sales tax par État de nexus, formulaire 5472 annuel si l'associé est étranger, rapport annuel de l'État (§11 bis) ; Ltd britannique ou vendeur étranger au Royaume-Uni : TVA britannique, EORI ; autre pays : fiche de `references/marches-monde.md` et §10 à §12 du statut.

## 8. Contrôle avant de rendre, texte complet (SKILL.md §9) et passages abrégés de SKILL.md §0, §3 et §6
- Bloc de routage en puces de 25 mots au plus ; un seul verdict, une phrase de 40 mots au plus, au mot de son type (deux mots pour un calcul) ; blocages recoupés ce jour.
- Aucune ligne, phrase ou montant repris d'`exemples/` ; chaque prix et plafond cite sa ligne datée de DECISIONS.md ; plafond HT ou TTC dit, ou chiffré aux deux lectures.
- Chaque chiffre étiqueté, chaque règle datée ; aucun chiffre de formateur présenté comme une règle ; tout test dit son écart détectable.
- Calculs sortis d'un script, entrée jointe ou citée ; aucun prévisionnel sans CPA plausible (part de session comprise) ni, tant qu'elle est ouverte, sans ligne « TVA du flux : à trancher » et colonne pire cas ; une décision et son seuil en fin de livrable.
- Aucune pratique de `references/pratiques-refusees.md`, même « pour tester ».
- Relu comme un débutant (chaque geste exécutable dans l'ordre : `references/mode-business.md` §4) et comme un ancien (cas limites : §5 du même fichier).
5. DECISIONS.md de CE projet nomme un produit ou un chantier prioritaire : tout autre chantier (deuxième produit, Google Ads, refonte du logo, outil payant, fidélité) est signalé comme dispersion et attend l'accord du propriétaire. Rien de nommé (boutique neuve, autre client) : rien à signaler.
6. Plafond de ROAS du propriétaire hors d'atteinte (`references/economie-unitaire.md` §4) : le dire en tête, avec le prix qui le tiendrait, deux choix écrits (relever le plafond, ou changer de produit ou de coût), et le verdict au plafond par défaut à côté (« REFUSÉ par le plafond seul » quand seul le plafond refuse).
7. **Paramètres** (marché, devise, langue, statut, origine du fournisseur, plafonds) : lus dans les fichiers de la boutique ; rien d'écrit = question ou options côte à côte, jamais un pays ou un statut supposé (`references/parametres-projet.md` §0 et §3) ; jamais repris d'un autre projet ni d'un exemple. Le marché visé change tout (taxes, légal, paiement, port) : `references/marches-monde.md`.
- Voisins hors pack : design-horizon (skill optionnel, si installé : https://github.com/horizonchapter/design-horizon) (dessin d'interface), publication-sure (skill optionnel, si installé : https://github.com/horizonchapter/publication-sure) (avant toute mise en ligne), skill optionnel copywriting-kit, si installé (textes longs), brand et design (fabrication du logo, skills optionnels), seo-audit (SEO du site).
- Revue des skills (phase 2) : 10 commandes ou 200 € de pub dépensés, chiffres lus sur Shopify.
- Une fête dans les 6 semaines : date limite calculée (`references/pnl-tableau-de-bord.md` §5) ; moins de 7 jours entre l'ouverture et cette date = pas de plan payé pour cette fête.
5. Écrire `PNL-AAAA-MM.md` ou `TABLEAU-DE-BORD-AAAA-Sxx.md` dans `strategie/` ; forme seulement : `exemples/PNL-exemple-fictif-lampe-2027-01.md`, ses chiffres et ses phrases jamais repris. Un prévisionnel le dit dans son titre.
6. Fiscal ouvert jamais tranché ; plafond HT ou TTC chiffré aux deux lectures ; fin = une décision, son seuil, deux sensibilités (`references/mode-business.md` §3).
La tête d'un opérateur qui a déjà perdu et gagné de l'argent : il place la demande dans le business, appelle le bon skill, impose les règles communes et traite lui-même le business et le légal.
4. Boutique pas encore ouverte : ce qui bloque l'ouverture passe en premier, recoupé ce jour avec sa source (chemins, méthode et ligne datée dans STATE.md : `references/mode-business.md` §1 ; liste : `references/legal-vente-fr.md` §7).
| business hors boutique : prospection, démarcher des clients, offre de services, agence, freelance, devis, facture de prestation, closing, produit digital | `references/business-hors-boutique.md`, chargé par la base (exécutants possibles : un agent de recherche de prospects, un agent de rédaction, un agent de démo, un agent d'automatisation) ; « on lance ce business ? » : decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) |
| trouver, noter, valider un produit, niche, veille des boutiques qui montent, fournisseur, agent, devis, échantillon, saison, produit réglementé ? | ecom-recherche-produit (régime du type : `references/reglementation-par-type.md`) |
Glossaire du métier (plus de 160 termes) : `references/glossaire.md`. Un mot technique dit au propriétaire pour la première fois dans une réponse est suivi de sa définition courte entre parenthèses.
3. Charger la référence de la question :
Règle propre à la base (hors contrat de lecture, à y inscrire par le mainteneur du pack) : elle écrit aussi UNE ligne datée de recoupement dans STATE.md du projet (`references/mode-business.md` §1).
- Deux skills nécessaires : l'amont d'abord (produit, cible, offre, marque, page, Google, pubs, rétention), et chacun lit le fichier du précédent.
