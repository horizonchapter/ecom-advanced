# 200 € testent des accroches et des clics, pas un produit : NON LANÇABLE (pub froide perdante, mesure non faite)

Exemple FICTIF d'ecom-ads 0.16.0 : boutique inventée « Lisière » (lampe de lecture à pince rechargeable), chiffres inventés pour montrer la forme. Ce n'est le plan d'aucun projet réel, et aucun cas réel n'est rangé dans le dossier du skill (les tests de qualité restent indépendants). Calcul : `python scripts/plan_test.py exemples/PLAN-PUBS-fictif-lampe-2026-11-28.md` (lit le bloc JSON du §2).

`Terminé = économie calculée par script avant tout hook, alertes du script reprises dans le verdict et le statut, premier geste daté en tête, mélange TOFU / statique d'offre écrit, règles de coupe et d'arrêt chiffrées avec leurs sources, plan organique daté, gestes du propriétaire listés, budget sous le plafond, corps sous 120 lignes.` État : tenu, sauf **NON TENU : pré-test des 15 spectateurs (aucun sous-agent ; relecture par un autre agent à demander, geste de le propriétaire)**.

## Premier écran
- **Verdict** : le Duo tient le plafond de ROAS (1,93 lu dans le gestionnaire contre 2,2 permis), mais son CPA maximal (31,07 € affichés) est SOUS le meilleur CPA attendu (36,73 €) : **pub froide perdante** à tous les cas du script. 200 € ne peuvent acheter qu'une lecture d'accroches, à perte assumée ; meilleure option : l'organique de la semaine (§3) et le Trio dans ecom-offre.
- **Statut** : NON LANÇABLE. Bloquent : 1) pub froide perdante, tant que decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) n'a pas tranché et qu'aucune décision écrite du propriétaire n'assume un test d'accroches avec une perte maximale de 200 € ; 2) mesure non faite (STATE du 26/11 : « pixel installé, commande test à faire », lu).
- **Premier geste du propriétaire, avant le 05/12/2026** : lire le verdict de decision-business (demandé ce jour) et écrire dans DECISIONS.md « test d'accroches : oui ou non, perte maximale X € ».
- Ensuite, seulement si c'est oui : 2) commande test et 5 événements vus avant le 07/01/2027 (structure-campagne.md §2) ; 3) tournage des 3 concepts avec le produit reçu ; 4) saisie de la ligne « À saisir » du §2, lancement le 11/01.
- Vérifié avant d'écrire (rien n'est déclaré absent sans recherche) : SIRET présent (`administratif/ENTREPRISE.md`, lu ce jour) ; échantillon reçu (STATE du 26/11) ; MARQUE.md du 20/11 présent.
- Gabarits non prouvés en payant : la bibliothèque de pubs Meta payantes du skill n'est pas encore relevée (`references/exemples-pubs.md` §5).

## 1. Consigne, plafonds, fichiers lus
- Consigne : le skill propose avatar et hooks (DECISIONS, 15/11). Marché : France (DECISIONS, 15/11).
- Plafonds : 200 € de test au total ; ROAS d'équilibre 2,2 maximum (DECISIONS, 15/11), écrits pour la France : même marché, ils s'appliquent sans écart.
- Statut légal : micro-entreprise en franchise de TVA (`administratif/ENTREPRISE.md`) : TVA de pub due et non récupérable, comptée 20 % ; numéro intracommunautaire non demandé (question au SIE dans les gestes, seuils-economie.md §2).
- Lus avec leur date : STATE (26/11), DECISIONS (15/11), retours (22/11), ETUDE-CIBLE (18/11), OFFRE (19/11), MARQUE (20/11), FICHE-PRODUIT (10/11). Aucune divergence de prix, de délai ou de garantie entre OFFRE et la page.

## 2. Économie (avant tout hook)
```json
{"budget_ttc": 200, "plafond_ttc": 200, "tva_pub_pct": 20, "frais_pays_pct": 3, "cpa_max_ht": 32, "pubs": 3, "jours": 5,
 "debut": "2027-01-11",
 "cpm": {"meilleur": 9, "central": 12, "pire": 16},
 "ctr": {"meilleur": 1.4, "central": 1.0, "pire": 0.7},
 "cvr": {"meilleur": 2.5, "central": 1.3, "pire": 0.6},
 "achats_min": 5, "passage_clic_vue_pct": 70, "passage_ic_achat_pct": 40, "passage_atc_achat_pct": 25,
 "hook_rate_pct": 25, "statiques": 1, "roas_equilibre": 1.87, "roas_plafond": 2.2,
 "_source": "exemple fictif : cpa_max_ht et roas_equilibre du Duo lus dans l OFFRE §3 inventée ; plages cpm, ctr, cvr (achats par vue de page) et passage clic-vue : HYPOTHÈSES de l exemple ; frais de pays France 3 % (source secondaire, seuils-economie.md §3 ter)"}
```
Sortie du script (extrait, le 28/11/2026, ESTIMÉ) :
```
Dépense de diffusion affichée (HT, hors frais de pays) : 161.81 € (53.94 € par pub, 3 pubs, 5 jours)
Base de lecture : CPA maximal 31.07 € et ROAS d'équilibre 1.93, sur la dépense affichée (frais de pays 3 %, TVA de pub 20 %)
Coefficient de saison des CPM : 1.00
Échelle de ROAS (base du gestionnaire, marge nette en part de la valeur d'achat) : -20 % de perte 1.47 ; équilibre 1.93 ; 15 % 2.51 ; 20 % 2.80 (formule : seuils-economie.md §3 bis ; seuils de lecture d'un auteur, ESTIMÉ)
- meilleur : CPA attendu 36.73 € HT ; par pub 5993 impressions, 83.9 clics, 58.7 vues de page, 1.47 achats
- central : CPA attendu 131.87 € HT ; par pub 4495 impressions, 44.9 clics (CTR mesuré attendu dans 0.75 à 1.34 %), 31.5 vues de page, 0.41 achats
Hook rate attendu 25 % (HYPOTHÈSE), 2 vidéo(s) seulement ; statiques jugées au CTR lien et au CPC
Budget pour juger le CPA (central, 5 achats par pub) : 2444.84 € TTC, soit 12.2 fois le plafond
Budget minimal pour juger les accroches (30 clics par concept) : 133.49 € TTC au central, 254.26 € au pire
Seuils écrits avant le test (HT) : coût max par vue de page 0.40 € ; CPC lien max 0.28 € ; coût max par ajout au panier 7.77 € ; seuil STOP par paiement commencé 12.43 € ; coupe à 0 vente après 62.14 € (hors de portée)
Gagnante au sens du skill (5 achats et 2 CPA par concept) : hors de portée, au mieux « candidate »
À saisir : budget TOTAL 53.94 € par ensemble (10.79 € par jour), du 11/01 00:00 au 15/01 23:59 ; limite du compte 161.81 € ; limite de campagne 161.81 €
ALERTE : pub froide perdante ; CTR non jugeable au cas pire (24 clics) ; « 0 vente après 2 CPA » hors de portée ; aucune gagnante possible ; reciblage = 0 € (94 vues de page)
```
Comment lire :
- Le gestionnaire divise la valeur des achats par la dépense qu'il affiche, hors TVA et hors frais de pays. Le ROAS d'équilibre qui s'y compare est donc 1,87 (prix x 1,2 / CM2) x 1,03 = **1,93**. La colonne « sans TVA de pub » d'un calcul ne sert que si la TVA de pub se récupère : pas ici.
- Le CPA attendu compte les 30 % de clics perdus avant la page (HYPOTHÈSE de 70 % de passage) : sans cette perte, le central serait de 92 € ; le verdict ne change pas.
- 200 € couvrent le central des accroches (133 €) mais pas le pire (254 €) ; si le CTR sort bas, 3 concepts ne se départageront pas : on le sait avant de dépenser.
- Coefficient de saison à 1 : test du 11 au 15 janvier, hors novembre et décembre (règle d'expert-ecom). Lancé en décembre, le même plan prendrait x 1,3 sur les CPM.
- Échelle de ROAS : à 1,93 la vente rembourse la pub ; 2,51 et 2,80 sont les ROAS qui laisseraient 15 % et 20 % de marge nette. Aucun profit voulu n'est écrit dans DECISIONS.md : la cible reste N/A, l'équilibre sert de seuil.
- CPA maximal sur la 1re commande seulement : le réachat est INCONNU (boutique sans 90 jours de clients).
- La valeur d'achat envoyée par l'appli Shopify (port compris ou non) se contrôle sur la commande test : HYPOTHÈSE jusque-là.

## 3. Organique de la semaine (en parallèle, comptes de la boutique)
- Du 30/11 au 06/12 : 3 vidéos (les 3 concepts du §5 en version organique), lecture à J+2 (diagnostic.md). Son de la bibliothèque commerciale seulement.
- Une vidéo au-dessus de 2 fois la médiane des 3 prend la place du concept le plus faible du test payant, si le test est décidé.

## 4. Avatar et angles (propositions, le propriétaire tranche)
- Avatar principal : la lectrice du soir qui partage la chambre (étude §4 fictive, 14/40 avis). Réserves : le parent qui lit à l'enfant (6/40) ; l'étudiant en colocation (5/40).
- Angles classés : 1) « lire sans réveiller l'autre » (preuve : démonstration filmée, lumière qui ne déborde pas) ; 2) « sans fil, pince partout » (démonstration) ; 3) « offrir à une lectrice » (HYPOTHÈSE, aucune preuve).

## 5. Test, si décidé : 3 concepts, 2 TOFU + 1 statique d'offre en froid (règle sous 5 concepts)
- TOFU 1 : la chambre noire, une seule page éclairée, le partenaire qui dort à côté.
- TOFU 2 : la lampe pincée sur 4 supports en 6 s (tête de lit, livre, bureau, poussette).
- Statique d'offre en froid (reciblage à 0 € : aucun « déjà convaincu » à récolter) : Duo, « 9,90 € de moins qu'à l'unité » (OFFRE §3 fictive, 19/11), livraison datée, prix TTC. Jugée au CTR lien et au coût par vue de page, jamais au hook rate.
- Hooks : 10 sur l'angle 1 et 3 par réserve, avec leurs 3 éléments, en annexe B (non reproduits dans cet exemple).

## 6. Règles de coupe, de garde et d'arrêt (écrites avant ; couper = geste du propriétaire)
- Rien avant 1 000 impressions par concept ; aucun avis sur le CTR avant 30 clics ; concepts comparés entre eux dans leurs bandes, jamais à un seuil fixe ; passage clic-vue relevé dès 100 clics (sous 60 % : la page est en cause, pas la créa).
- Une créa : « 0 vente à 2 CPA » (62 €) hors de portée à 54 € par concept : non utilisée, on juge sur les signaux avancés. Aucune décision sur 1 achat ; rien ne change pendant les 5 jours.
- Arrêt de la pub payante (seuils-economie.md §6) : après 2 tests « Trouver », si aucun concept n'a un coût par paiement commencé inférieur ou égal à 12,43 € HT (CPA maximal x 40 % de passage, HYPOTHÈSE remplacée par le taux de la boutique dès 10 paiements commencés), ou si un concept à 5 achats reste au-dessus du CPA maximal sur Shopify, ou si le score de retours clients passe en pénalité. Alors : organique seul, retour à l'offre.
- Bases de lecture : achats Meta et commandes Shopify par UTM côte à côte ; aucune TOFU coupée sur la seule base UTM.
- Repères d'opérateurs (recettes-operateurs.md) : à 50 ou 100 €/jour, au-dessus du plafond : présentés, non retenus.

## 7. Gestes du propriétaire (l'agent prépare, il ne fait rien de ceux-ci)
1. Avant le 05/12 : décision écrite sur le test d'accroches (oui ou non, perte maximale).
2. Question au SIE : numéro de TVA intracommunautaire et déclaration en micro (seuils-economie.md §2).
3. Si oui : avant le 07/01, commande test, 5 événements vus, valeur d'achat relevée ; appli de question après achat installée (palier gratuit lu avant).
4. Tournage des 3 concepts avec le vrai produit.
5. Saisie : limite du compte 161,81 €, limite de campagne 161,81 €, budget TOTAL et date de fin sur chaque ensemble, améliorations automatiques de la créa coupées une par une ; lancement le 11/01, lecture le 16/01 avec l'agent.

Annexes (non reproduites ici) : A. liste de tournage ; B. hooks classés ; C. scripts de 15 s.
