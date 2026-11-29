# Google et Merchant Center selon le marché

Version 0.6.0, rédigé le 2026-11-28. À charger dès que le plan touche un pays, une devise, une taxe ou plusieurs marchés. Profil de chaque marché (taxes, droit, paiements, statut d'entreprise) : `expert-ecom/references/marches-monde.md` (écrit par un autre agent : renvoi au nom, rien n'y est recopié). Ici : ce qui change POUR GOOGLE. Marché, devise, langue, statut : lus dans les fichiers de LA boutique ; absent = question au propriétaire ou options avec leurs conséquences, jamais un défaut.

## 1. Pays, devises, langues (VÉRIFIÉ, support.google.com/merchants/answer/160637, ouverte le 28/11/2026)
- Pays cibles de Shopping et des fiches gratuites (devise ; † = onglet Shopping) : Australie† AUD, Autriche† EUR, Belgique† EUR, Brésil† BRL, Canada† CAD, Chili† CLP, Colombie† COP, Danemark† DKK, Émirats† AED, Espagne† EUR, États-Unis† USD, Finlande† EUR, France† EUR (métropole seulement, pas les territoires d'outre-mer), Allemagne† EUR, Grèce† EUR, Hong Kong† HKD, Hongrie† HUF, Inde† INR, Indonésie† IDR, Irlande† EUR, Israël† ILS, Italie† EUR, Japon† JPY, Malaisie† MYR, Mexique† MXN, Norvège† NOK, Nouvelle-Zélande† NZD, Pays-Bas† EUR, Philippines† PHP, Pologne† PLN, Portugal† EUR, Royaume-Uni† GBP, Roumanie† RON, Arabie saoudite† SAR, Singapour† SGD, Slovaquie† EUR, Afrique du Sud† ZAR, Corée du Sud† KRW (numéro d'enregistrement d'entreprise exigé sur le compte), Suède† SEK, Suisse† CHF, Taïwan† TWD, Thaïlande† THB, Tchéquie† CZK, Turquie† TRY, Vietnam† VND ; sans onglet Shopping : Bahreïn, Koweït, Oman, Égypte, Jordanie, Nigeria, Kenya et d'autres.
- Langues : arabe, portugais brésilien, chinois, tchèque, danois, néerlandais, anglais, finnois, français, allemand, hébreu, hindi, hongrois, indonésien, italien, japonais, coréen, grec, norvégien, polonais, portugais, roumain, russe, slovaque, espagnol, suédois, thaï, turc, ukrainien, vietnamien. Toute langue prise en charge peut cibler tout pays pris en charge.
- La Russie ne peut pas être ciblée (pause Google, page lue le 28/11/2026). Un pays absent de la liste : « non pris en charge, INCONNU » ; ne pas promettre de diffusion.

## 2. Vendre dans plusieurs pays (le pas à pas est dans `flux-multi-pays.md` ; VÉRIFIÉ, support.google.com/merchants/answer/15404838, ouverte le 28/11/2026)
1. Deux méthodes : (a) pays ajoutés dans Merchant Center (Informations sur l'entreprise > Pays, ou réglage « Pays » de chaque source de données) ; (b) attribut `shipping` par produit dans le flux (pays et coût) ; si le compte a déjà des services de livraison par pays, seul le code pays suffit.
2. Pays qui partagent une langue : une seule source de données (anglais pour États-Unis, Royaume-Uni, Canada anglais, Australie...) ; une langue de plus = une source de données de plus (flux traduit).
3. **Un service de livraison par pays**, dont la devise correspond à celle des offres (offres en USD : livraison en USD, pas en AUD).
4. **Prix** : dans la devise du pays cible, ou conversion automatique si on ne peut pas ; une offre convertie signale un annonceur non local et doit suivre les règles du pays de la devise choisie. Le prix du flux = le prix de la page et du paiement.
5. **Taxe** : seules les taxes de type TVA (VAT, IVA, TVA, MWST, GST) et la sales tax comptent ; suivre le mode d'affichage du pays (l'Allemagne affiche taxe comprise, le Canada hors taxe ; l'Australie affiche « +tax » quand elle n'est pas incluse). Taux d'un autre pays : le taux du pays d'origine ou celui du pays cible, pourvu que le prix égale celui du paiement sur le site.
6. **Droits et douane** : séparés de la taxe ; dans l'attribut `shipping`, ou ajoutés au prix (dans ce cas l'offre ne vaut que pour ce pays) ; un droit payé par l'acheteur doit apparaître au paiement, pas forcément dans le flux.
7. **Pages de destination** : elles ne changent ni de langue ni de devise selon la localisation du visiteur (un Shopify Markets mal réglé peut causer un refus : une URL par pays ou par langue). Chaque pays a ses règles Shopping : les lire avant de lister.
8. **Campagnes** : une source de données ne crée aucune pub ; il faut une campagne Shopping ou Performance Max dont la localisation inclut chaque pays ajouté (pays exclu = produit invisible) ; `shoppingAdsExcludedCountries` exclut un pays d'un produit pour les pubs ; les fiches gratuites ne s'excluent pas.

## 3. Ce qui change pays par pays pour une boutique
| Marché | Prix et taxe dans le flux | À prévoir côté Google |
|---|---|---|
| États-Unis | prix hors taxe de vente ; taxe réglée dans Merchant Center ou la plateforme (ESTIMÉ) | identifiants : UPC (GTIN-12) ; livraison par État ; politique de retour en ligne obligatoire pour les offres (ESTIMÉ, à vérifier dans l'aide) ; Prop 65 (avertissement sur la page) |
| Canada | prix hors taxe ; taxes par province | anglais et français : deux sources de données si les deux langues ; livraison en CAD |
| Royaume-Uni | prix TTC (TVA UK incluse) | surcharge Google de 2 % (§4) ; UKCA ; livraison GBP ; règle de rétractation propre |
| Union européenne (zone euro) | prix TTC du pays cible ; TVA : taux du pays de livraison pour un vendeur sous guichet OSS | une source de données par langue ; surcharge Google : France, Italie, Espagne, Autriche (§4) ; GPSR ; mentions légales par pays |
| Allemagne | prix TTC ; prix de base (par kilo, litre, mètre) exigé pour certaines catégories (ESTIMÉ) | pages légales complètes (mentions, rétractation) en allemand ; emballage et recyclage (registre) ; concurrence déloyale : titres prudents |
| Suisse | prix TTC en CHF | livraison en CHF ; droits et TVA à l'import à la charge du destinataire (ESTIMÉ) |
| Australie, Nouvelle-Zélande | prix GST comprise (affichage « +tax » sinon) | flux en AUD ou NZD ; livraison en devise ; produits thérapeutiques : refus fréquent |
| Pays nordiques, Pologne, Pays-Bas, Belgique | prix TTC dans la devise (DKK, SEK, NOK, PLN : devises locales) | langue locale conseillée ; paiement local sur la page (BLIK, iDEAL, Bancontact) |
| Golfe (Émirats, Arabie saoudite) | prix TTC, devise locale (AED, SAR) | arabe et anglais ; paiement à la livraison courant ; restrictions de produits ; Koweït, Bahreïn, Oman sans onglet Shopping |
| Amérique latine (Brésil, Mexique, Chili, Colombie) | taxes complexes (Brésil) ; devise locale | portugais ou espagnol ; livraison transfrontalière lente, droits lourds ; paiement local |
| Asie (Japon, Corée, Singapour, Hong Kong, Taïwan, Inde...) | devise locale | Corée : numéro d'enregistrement exigé ; japonais : flux entièrement en japonais |
Tout ESTIMÉ de ce tableau se vérifie dans l'aide Merchant Center du pays avant d'être appliqué ; un point non vérifié est dit « à lire dans l'aide du pays ».

## 4. Surcharges de Google selon le pays (VÉRIFIÉ, support.google.com/google-ads/answer/9750227, ouverte le 28/11/2026)
- France 2 % puis 3 % au 01/01/2027 ; Italie 2,5 % puis 3 % au 01/01/2027 ; Espagne 3 % ; Autriche 5 % ; Royaume-Uni 2 % ; Turquie 4,5 % puis 2,25 % au 01/01/2027 ; Canada : supprimée (depuis le 01/07/2025) ; Inde : supprimée (01/09/2024).
- Facturées selon les impressions ou clics servis dans le pays, quel que soit le pays du vendeur ; ajoutées en fin de mois ; la TVA ou la taxe s'ajoute en plus ; non remboursées si l'impression correspond au ciblage ; pour l'éviter, exclure le pays dans la localisation. À saisir dans le CPA maximal du plan (surcharge = coût de plus par clic).

## 5. Performance Max, Shopping et recherche par pays
- Un budget de test jugé par pays : un petit budget réparti sur 4 pays ne juge rien (`google-ads-petit-compte.md`). Premier pays = celui où le propriétaire a vérifié paiement, livraison et taxes.
- Mots de recherche dans la langue du pays, tirés des avis et de l'étude de cible du pays (`ecom-etude-cible/references/sources-avis-par-pays.md`) ; une traduction littérale d'un titre ne reprend pas le mot du client.
- Coûts : CPC et CPA réels par pays inconnus avant tout compte (INCONNU) ; les pays à fort pouvoir d'achat ont des enchères plus hautes (HYPOTHÈSE d'opérateur) ; saisir une plage et la dater.
- Enchère et mesure : la valeur de conversion est en devise du compte ; un compte multi-devises se lit par pays.
- Exclusions : exclure les pays où les livraisons ne sont pas assurées (sinon le produit se promet sans possibilité de livraison : refus et plaintes).

## 6. Flux : attributs qui changent selon le pays
- Vêtements : `age_group`, `gender`, `color`, `size` obligatoires dans la plupart des pays cibles (États-Unis, Royaume-Uni, France, Allemagne, Brésil, Japon et d'autres, ESTIMÉ) ; `controle_flux.py` les contrôle.
- Identifiants : GTIN (UPC en Amérique du Nord, EAN en Europe) ; `identifier_exists` seulement pour un produit sans GTIN réel ; marque obligatoire ; MPN.
- Titre et description dans la langue de la page ; langue du flux = langue de la page.
- Énergie, taille, matière, prix de base par unité : exigés dans certains pays et catégories (ESTIMÉ ; UE : étiquette énergétique selon le produit).
- Retours et livraison : renseignés dans Merchant Center pour chaque pays ; fiche légale accessible depuis le site (contact, retours, remboursements).

## 7. Refus et suspensions : ce qui varie
Politique de produits restreints par pays (alcool, tabac, santé, produits d'adulte, armes, contrefaçons, produits dangereux), pages légales du pays, conformité du paiement et du prix : voir `refus-suspensions.md`. Un produit accepté dans un pays peut être refusé dans un autre : exclure ce pays pour ce produit plutôt que le retirer du flux. Jamais de nouveau compte pour contourner une suspension.

## 8. Reste INCONNU (au 2026-11-28)
CPC et CPA réels par pays ; politique de retour obligatoire par pays (à lire dans l'aide) ; conditions Shopping de chaque pays hors liste ouverte ; règle exacte de TVA sur la dépense Google Ads selon le pays de facturation du compte (comptable ou `marches-monde.md`) ; revérifier la liste des pays chaque trimestre et les surcharges chaque 1er janvier (à enregistrer dans `expert-ecom/references/regles-datees.md` par son propriétaire).
