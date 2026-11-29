# Merchant Center et flux sur plusieurs pays : le pas à pas

Version 0.8.0, rédigé le 2026-11-29. À charger quand un deuxième pays, une deuxième devise ou une deuxième langue entre dans le plan. Les règles de Google (pays, devises, taxe, droits) sont dans `marches-google.md` §1 à §3 : ici, l'ORDRE des gestes et les contrôles. Règle Google VÉRIFIÉE le 2026-11-29 : un seul règlement de livraison peut couvrir plusieurs pays qui ont les mêmes coûts et options ; un règlement par pays est possible, jusqu'à 20 règlements par pays (support.google.com/merchants/answer/7050921) ; passer un compte d'un pays à plusieurs retire les options propres à un pays (transporteur calculé). Ce que font l'appli Shopify « Google & YouTube » et Shopify Markets change souvent : guides tiers en désaccord entre eux (anciens : une seule devise ; récents : un flux par marché), donc ESTIMÉ (annoncé par des guides tiers, 2026-11-29) : lire l'état de l'appli dans l'écran, jamais dans ce fichier. Revérifier le 2027-05-29.

## 1. Avant d'ajouter un pays (porte, tout doit être oui)
1. Le premier pays tourne : aucun refus ni avertissement ouvert depuis 30 jours, au moins une commande test et une vraie vente avec la bonne valeur (HYPOTHÈSE de méthode).
2. Le propriétaire sait gérer, pour le pays ajouté, la taxe, le statut d'entreprise, le paiement et les retours (`expert-ecom/references/marches-monde.md`, `legal-vente-fr.md` §8).
3. Livraison tenable au délai affiché et douane connue (`recherche-par-marche.md` du skill de recherche).
4. La page produit existe dans la langue et la devise du pays (une URL par pays ou par langue : Google refuse une page qui change selon la localisation du visiteur, `marches-google.md` §2 point 7).
5. Budget : un pays de plus ne divise pas un budget de test déjà trop petit (`google-ads-petit-compte.md`). Un seul pays par test payant.

## 2. Quelle architecture (arbre, une seule branche s'applique)
| Situation | Architecture | Ce qui change dans le flux |
|---|---|---|
| Même langue, même devise, deux pays (ex. France et Belgique en euros) | une source de données ; livraison par pays dans la même devise | prix TTC du pays cible : si les taux de TVA diffèrent, le prix du flux suit le prix payé dans CE pays |
| Même langue, devises différentes (États-Unis, Royaume-Uni, Canada, Australie en anglais) | une source de données par devise, ou le prix par pays géré par l'appli ; une étiquette de flux par pays (code pays) | prix dans la devise du pays ; livraison dans la même devise ; États-Unis et Canada hors taxe de vente, Royaume-Uni et Australie taxe comprise |
| Deux langues, un pays (Canada anglais et français, Suisse, Belgique) | une source de données PAR LANGUE | titres traduits avec les mots du client de la langue (pas une traduction littérale) ; une page par langue |
| Deux domaines pour deux marchés | un compte Merchant Center par domaine (un compte gère un domaine à la fois) | chaque compte a sa vérification, ses pages légales et son identité |
Si aucune ligne ne convient : question au propriétaire, jamais une architecture devinée.

## 3. Le pas à pas (les gestes du propriétaire, avec ce qu'il doit voir)
1. **Marchés dans la boutique** : pays, devise, langue et URL de chaque marché ; vérifier qu'un visiteur d'un pays ne change pas de langue ni de prix sur la même URL. Voir : la page du pays affiche le prix du pays.
2. **Informations de l'entreprise** : pays ajoutés dans l'onglet pays de Merchant Center ; l'adresse et l'identité sont celles de la fiche entreprise. Voir : le pays est listé dans les réglages.
3. **Livraison** : un règlement par pays, dans la devise du pays ; un seul règlement pour plusieurs pays seulement si coûts et options sont identiques. Voir : chaque pays a un tarif non vide, dans sa devise.
4. **Retours** : politique de retours renseignée pour chaque pays (délai, frais, coût de retour) et accessible depuis le site. Voir : plus d'alerte « retours manquants ».
5. **Taxe** : États-Unis et Canada : taxe de vente réglée dans Merchant Center ou la plateforme, prix du flux hors taxe ; UE, Royaume-Uni, Australie, Suisse : prix TTC dans le flux. Voir : le total du panier de test égale le prix du flux plus la taxe attendue.
6. **Source de données** : une source par langue ou par devise (§2), avec l'étiquette de flux du pays si nécessaire. Voir : chaque offre porte le bon pays.
7. **Lots et identifiants** : lot identique : `multipack` si le pays l'exige (aide 6324488, règle par pays à lire) ; GTIN : UPC en Amérique du Nord, EAN ailleurs (`flux-produit.md` §4).
8. **Diagnostic par pays** : l'onglet « diagnostic » filtré par pays ; chaque BLOQUANT corrigé avant la campagne (`controle_flux.py` sur l'export).
9. **Campagne** : la localisation de la campagne Shopping ou PMax inclut le pays ; un pays exclu rend le produit invisible ; budget par pays séparé (`google-ads-petit-compte.md`).
10. **Commande test par pays** : une commande test pour chaque marché ouvert avant le premier euro ; valeur, devise, taxe et livraison vues dans l'outil de mesure (`mesure-google.md`).

## 4. Le tableau de cohérence multi-pays (à remplir pour chaque pays et chaque produit)
| Pays | Langue | Devise | Prix page | Prix paiement | Prix flux | Taxe affichée | Port | Délai annoncé | Retours |
|---|---|---|---|---|---|---|---|---|---|
Une cellule différente d'une autre de la même ligne = BLOQUANT (prix, port, délai, retours), sauf la colonne « taxe » qui suit la règle du pays. Cause la plus fréquente d'écart : un module de conversion de devise qui arrondit, ou un marché qui garde l'ancienne politique de retours.

## 5. Erreurs de débutant, par ordre de gravité
1. Prix converti automatiquement par Google : l'offre se lit comme celle d'un annonceur non local et doit suivre les règles du pays de la devise ; elle est refusée si le prix ne correspond pas au paiement.
2. Devise du port différente de celle de l'offre (offres en dollars américains, port en dollars australiens).
3. Marché qui redirige selon l'adresse du visiteur : Google voit une autre page que le client.
4. Même identifiant d'offre dans plusieurs pays sans étiquette de flux : doublons ou écrasement ; les anciens guides conseillent un identifiant par pays.
5. Titre traduit mot à mot : le mot du client du pays est absent (`ecom-etude-cible/references/sources-avis-par-pays.md`).
6. Pays ajouté sans retour ni délai propres : refus de qualité du magasin (`merchant-center.md` §6).
7. Campagne qui cible un pays dont le port n'est pas réglé : le produit s'affiche, la livraison est impossible : plaintes et suspension.

## 6. Quand revenir à un pays
Un pays ajouté qui ne donne ni vente ni impression après 30 jours : retirer le pays de la campagne, garder la source de données (rien ne se perd) et écrire pourquoi dans la fiche (concurrence, prix, délai). Jamais un nouveau compte (`refus-suspensions.md` §5).
