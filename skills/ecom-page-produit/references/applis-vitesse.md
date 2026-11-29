# Applis Shopify et vitesse : natif d'abord, une appli = un gain mesuré

À charger pour « quelles applis Shopify », « il me faut une appli de lots ? », « ma boutique est lente », avant toute installation et avant toute capture de vitesse. Version 0.16.0, 2026-11-28 (historique : `CHANGELOG.md`). Prix : VÉRIFIÉ seulement à la date dite ; tout prix se relit sur la page de l'éditeur le jour de l'achat. Tout achat ou abonnement, même à 1 € ou en essai qui demande une carte = accord du propriétaire pour CET achat (interdit de l'agent) ; l'agent n'installe rien, il propose l'appli, son coût et le gain attendu.

## 1. Règles de décision
1. **Natif, puis code léger, puis appli.** Chaque bloc du skill a son chemin natif dans `mise-en-oeuvre-shopify.md` §2 ; une appli ne se propose que si le natif ne fait pas le bloc, écrit avec le bloc qu'elle remplace.
2. **Une appli = un objectif = un gain mesuré** avant et après (vitesse ET ajout au panier ou conversion). Sans mesure possible (trafic trop faible), l'appli attend ; exception : avis vérifiés, nécessaires dès les premières livraisons.
3. **Une seule appli par besoin** ; l'offre après paiement ne tolère d'ailleurs qu'une appli à la fois (`ecom-offre/references/apres-paiement.md` §3).
4. **Le poids vient surtout des applis et des images**, rarement du thème (ESTIMÉ, annoncé par une formation ; cohérent avec la pratique) : on mesure avant d'accuser le thème.
5. **Thème payant « tout compris » contre thème gratuit + applis** : comparer le coût réel sur 12 mois et la vitesse mesurée sur l'aperçu ; achat = accord du propriétaire. Thème depuis sa source officielle seulement (Theme Store ou site de l'auteur), jamais une copie même nettoyée ; toute règle de thème plus stricte du propriétaire (`<dossier de la boutique>/DECISIONS.md`, rang 2) s'ajoute ; le thème en place se lit dans le STATE de la boutique.
6. **Avant toute installation** : lire les autorisations demandées par l'appli (données clients, commandes), la date de la dernière mise à jour, et l'historique d'incident connu. Un incident d'accès non autorisé chez un éditeur d'offres après paiement a été signalé en octobre 2026, appli remise en ligne ensuite (ESTIMÉ, source secondaire : récap de formation citant l'éditeur).
7. **Désinstaller proprement** : à la désinstallation, vérifier qu'il ne reste ni extrait de code ni script dans le thème (copie du thème, recherche du nom de l'appli dans les fichiers).

## 2. Coûts de base et applis citées (au 2026-11-28)
- **Forfait Shopify Basic** : 36 €/mois, 27 €/mois en paiement annuel ; carte en ligne 1,5 % + 0,25 € (cartes Amex et internationales 2,7 % + 0,25 €) ; passerelle de paiement externe : +2 % ; essai de 3 jours puis 1 €/mois pendant 3 mois (VÉRIFIÉ, shopify.com/fr/tarifs, lu le 28/11/2026 ; revérifier avant tout achat).
- **Lots (paliers, mélange de variantes)** : recette native gratuite d'abord (`mise-en-oeuvre-shopify.md` §4). Appli si le natif ne suffit pas : Kaching Bundles, Starter 14,99 $/mois jusqu'à 1 000 $ de revenu ajouté, Scale 29,99 $, Pro 59,99 $, essai 7 jours (VÉRIFIÉ (apps.shopify.com, fiche Kaching Bundles, ouverte par la recherche C le 28/11/2026)). Alternatives annoncées gratuites : prix et limites INCONNU.
- **Tiroir panier** : celui du thème (Horizon, Dawn) d'abord ; appli de tiroir dont le prix dépend des commandes mensuelles, environ 29,99 à 54,99 $/mois (ESTIMÉ, agrégateurs tiers).
- **Offre après paiement et page de remerciement** : bloc natif de la page de remerciement à tester d'abord (HYPOTHÈSE) ; appli spécialisée à partir de 34,99 $/mois, essai 30 jours (VÉRIFIÉ (apps.shopify.com, fiche AfterSell, ouverte par la recherche C le 28/11/2026)). Le choix de l'offre et son prix plancher : ecom-offre.
- **Avis vérifiés** : l'appli d'avis maison de Shopify (Product Reviews) a été retirée, les avis cessant d'être affichés le 06/05/2024 (VÉRIFIÉ (source secondaire : forum Shopify, réponses du personnel, et Trusted Shops), lu le 28/11/2026). Une appli tierce est donc nécessaire ; plan gratuit avec avis illimités, photos et vidéos chez Judge.me (VÉRIFIÉ (apps.shopify.com, fiche Judge.me, ouverte par la recherche C le 28/11/2026)). Réglage : publication de tous les avis sans tri, date, « achat vérifié », répartition 1 à 5 (`legal-fr.md`). Les e-mails de demande d'avis : ecom-retention.
- **Cartes de clic, enregistrements de session** : outil gratuit selon l'éditeur (HYPOTHÈSE, relire à la date), compte créé par le propriétaire, consentement cookies obligatoire.
- **Barre d'achat collante** : réglage du thème ou petit code, 0 €.
- **Test A/B** : Rollouts natif d'abord, mais son type Experiment exige le forfait Grow, 105 €/mois ou 79 €/mois en annuel (VÉRIFIÉ, aide Shopify et shopify.com/fr/tarifs, lus le 28/11/2026 ; `mise-en-oeuvre-shopify.md` §7) ; aucune appli de test payante ni changement de forfait sous le volume de `diagnostic.md` §5.
- **Optimisation d'images** : Shopify sert déjà chaque image dans le format le plus léger que le navigateur accepte (AVIF, WebP ou JPEG) et convertit les GIF en WebP animé (ESTIMÉ : changelog développeurs de Shopify de 2022 vu en résultats de recherche le 28/11/2026, page non ouverte ; des forums signalent des exceptions). Donc pas d'appli de compression proposée avant une mesure qui montre un fichier servi trop lourd ; une formation conseille de convertir en WebP avant l'envoi et d'ajouter une appli de compression (ESTIMÉ) : inutile si la mesure est bonne, on envoie le fichier propre de `shot-list.md` §3.
- **Guide des tailles** : tableau en cm dans la fiche express ou une page d'aide (natif, 0 €) ; une appli de recommandation de taille seulement si l'étude montre que la taille est l'objection n°1 ET que le tableau ne suffit pas aux tests.
- **Constructeur de pages d'arrivée** (listicle, advertorial) : outil payant, seulement quand une page dédiée est décidée (`pages-dediees.md` §1) ; achat = le propriétaire.
- **Numéros de suivi envoyés à PayPal** : si PayPal est activé, les numéros de suivi doivent arriver à PayPal pour limiter litiges et retenues de fonds (ESTIMÉ, annoncé par une formation) ; Shopify ne le ferait pas seul, une appli de synchronisation s'en charge (ESTIMÉ, forum PayPal et fiches d'applis vus en résultats de recherche le 28/11/2026 ; aucune page d'aide Shopify trouvée : à vérifier dans l'admin avant d'acheter). Choix et réglage : ecom-retention (`references/sav-retours-litiges.md`), achat = le propriétaire.
- **Chat de la boutique** : Shopify Inbox, gratuit, édité par Shopify (VÉRIFIÉ, fiche de l'App Store lue le 28/11/2026) ; règles d'usage : `confiance-et-paiement.md` §2, ligne Contact ; impact vitesse non publié par l'éditeur : mesurer avant et après (§4).
- **Aperçu de personnalisation en direct** (produit personnalisé seulement) : prix INCONNU, à relire sur la fiche de l'appli le jour du choix ; achat = le propriétaire ; vitesse mesurée.
- **Suivi de colis aux couleurs de la boutique** : accepté, avec un tableau des temps de transit pour surveiller l'agent ; le mode qui masque les étapes ou l'origine du colis est refusé (`legal-fr.md`, ligne « Suivi du colis »).
- **E-mail, SMS, fidélité** : ecom-retention (`references/outils-retention.md`), jamais choisis ici.

## 3. À ne jamais installer
Minuteur de compte à rebours (fausse urgence), notifications « X personnes regardent » ou « Y vient d'acheter » non réelles, faux compteur de stock, applis de faux avis ou d'import d'avis d'autres boutiques ou de marketplaces présentés comme les nôtres, import d'un fichier d'avis écrits par nous (conseillé dans une vidéo d'applis vue le 28/11/2026), minuteur de panier de 10 à 15 minutes, suivi qui masque les étapes du colis, roue ou fenêtre qui recouvre la fiche à l'arrivée, traducteur automatique (une traduction mot à mot se lit « vendeur étranger »). Raisons : `expert-ecom/references/pratiques-refusees.md`.

## 4. Vitesse : seuils et mesure
- **Seuils « bon »** : LCP 2,5 s ou moins, INP 200 ms ou moins, CLS 0,1 ou moins, au 75e centile des chargements, mobile séparé de l'ordinateur (VÉRIFIÉ, web.dev « Web Vitals », mis à jour le 31/10/2024, lu le 28/11/2026 ; revérifier le 2027-05-28).
- **Avant lancement (labo), jugé en relatif** : Lighthouse mobile sur l'aperçu de NOTRE copie et sur une copie de base du même thème (sans nos sections ni applis), le même jour, 3 mesures chacune, médiane ; LCP, CLS, et TBT à la place de l'INP (le labo ne mesure pas d'interaction réelle) ; étiqueter « labo ». Règle : pas plus de 10 % de recul contre la base (HYPOTHÈSE de méthode : marge choisie pour dépasser l'écart habituel entre deux mesures labo ; à recaler sur l'écart réel des 3 mesures de la base). Raison : un LCP labo sous 2,5 s est rarement atteint sur une fiche Shopify avec galerie et applis en mobile bridé (ESTIMÉ, pratique) ; un seuil absolu se perdrait toujours sans rien apprendre, alors que le recul contre la base montre ce que NOUS avons ajouté. Une boutique sous mot de passe peut bloquer PageSpeed Insights (HYPOTHÈSE) : Lighthouse dans le navigateur.
- **Après le trafic (terrain)** : rapport de performance web de Shopify (LCP, CLS, INP de vrais visiteurs) ; étiqueter « terrain ». Seul le terrain juge contre les seuils web.dev ; le labo sert à comparer deux versions.
- **Part du mobile** : à lire dans les sessions par appareil de Shopify ; les chiffres annoncés par les formations (de 80 à 99 %) se contredisent (ESTIMÉ, contradiction notée).
- Repère annoncé « PageSpeed mobile au-dessus de 70 » (ESTIMÉ, formation) : les seuils web.dev priment.

## 5. Les gestes qui pèsent le plus (HYPOTHÈSE de pratique, mesurer un par un)
1. Image 1 légère et chargée tout de suite ; les images suivantes en chargement différé (lazy).
2. Pas de vidéo lourde en image 1 sans image de couverture.
3. GIF animés remplacés par une vidéo courte ou compressés (souvent le poids caché, même converti en WebP animé par Shopify).
4. Chaque appli inutilisée retirée, son code compris.
5. Une seule appli par besoin.
6. Pas de carrousel automatique en héros.
7. Une ou deux polices, peu de graisses.
8. Pas de fenêtre à l'arrivée.
9. Suivi publicitaire par les intégrations officielles (appli Meta officielle pour le pixel et l'API de conversions ; détail : ecom-ads).
10. Essai final sur un téléphone d'entrée de gamme en 4G : l'ordinateur ment sur la vitesse ressentie.

## 6. Diagnostic de lenteur (si X alors Y)
- LCP labo plus de 10 % au-dessus de la base (ou LCP terrain au-dessus de 2,5 s) : regarder d'abord l'image 1 (poids servi, chargement différé à tort), puis les scripts d'applis chargés avant elle.
- CLS au-dessus de 0,1 (terrain) ou en hausse contre la base (labo) : un bloc d'appli qui s'insère après coup (avis, lots, bandeau), une image sans dimensions, une police qui change la taille du texte.
- INP terrain au-dessus de 200 ms : scripts lourds au clic (sélecteur de variantes, cartes de lots en appli) ; tester la recette native.
- Mobile très en dessous de l'ordinateur en conversion : vitesse et ergonomie mobile avant le texte (`diagnostic.md` §1).
