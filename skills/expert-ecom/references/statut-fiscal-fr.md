# Statut et fiscal : France en détail (§1 à §8), puis tous les autres pays (§9 à §12)

Le pack ne suppose aucun statut (`parametres-projet.md`). §1 à §8 détaillent le cas d'une micro-entreprise française qui vend des marchandises ; ils ne s'appliquent que si MON-ENTREPRISE.md (ou l'équivalent du projet) le dit. Un autre statut ou un autre pays : §9 à §12 et `marches-monde.md`.

À charger pour « je dois facturer la TVA ? », « URSSAF », « plafond micro », « OSS », « IOSS », « ACRE », « CFE », « compte pro », « je passe en société ? ». Rédigé le 2026-11-28, revu le 2026-11-28 (fiches officielles ouvertes ce jour). Rien ici n'est un conseil fiscal : chaque point se relit sur la source officielle avant usage, et tout point ouvert part en question écrite au SIE, à l'URSSAF ou à un expert-comptable (envoi par le propriétaire). Revérification de tous les seuils : chaque 1er janvier (prochaine : 2027-01-01). Les faits propres à l'entreprise (dates, options, numéros) se lisent CE JOUR dans la fiche d'entreprise du dossier de la boutique (`administratif/MON-ENTREPRISE.md`), jamais de mémoire ni dans ce fichier ; un état daté (contre-exemple de lecture) est dans un cas réel non publié ici.

## 1. Micro-entreprise : ce qui change tout pour un modèle à forte pub
- Cotisations : 12,3 % du CA en vente de marchandises en 2026 ; 13,3 % avec le versement libératoire. VÉRIFIÉ (entreprendre.service-public.gouv.fr F36232, « vérifié le 01 janvier 2026 », lue le 28/11/2026). En plus, à confirmer sur le premier avis de l'URSSAF : contribution à la formation professionnelle, 0,1 % ou 0,2 % selon les sources (contradictoires, ESTIMÉ) ; taxe pour frais de chambre consulaire (CCI) des commerçants, 0,015 % du CA en vente de marchandises, peut-être non due sous 5 000 € de CA (ESTIMÉ, legisocial.fr et un portail privé, 28/11/2026 ; autoentrepreneur.urssaf.fr n'a pas répondu ce jour). Calcul : 12,3 dans le plan, 12,52 dans un pire cas.
- **Aucune charge n'est déductible** : pub, produit, outils ne réduisent ni les cotisations ni l'impôt. Un mois à 10 000 € de CA et 9 500 € de dépenses paie ses cotisations sur 10 000 €. Règle : à marge faible et pub forte, la micro coûte cher ; le dire dès que le MER descend vers l'équilibre.
- Plafond de CA en vente de marchandises : 203 100 € HT pour 2026 ; le régime reste tant que le seuil n'est pas dépassé deux années de suite. VÉRIFIÉ (entreprendre.service-public.gouv.fr F32353, « vérifié le 21 février 2026 », lue le 28/11/2026). Le chiffre de 188 700 € des anciens guides est périmé.
- Versement libératoire de l'impôt : sur option, 1 % du CA HT en vente de marchandises, ouvert seulement si le revenu fiscal de référence du foyer de l'année N-2 reste sous un plafond (29 579 € pour une personne seule). VÉRIFIÉ (F23267, « vérifié le 13 mai 2026 », lue le 28/11/2026). L'option de l'entreprise se lit dans MON-ENTREPRISE.md.
- Livre des recettes et registre des achats à tenir. ESTIMÉ (règle connue du régime, à lire sur entreprendre.service-public.gouv.fr).
- **Compte bancaire dédié** : pour une activité COMMERCIALE (vente de marchandises), obligatoire dès le début, quel que soit le CA (art. L.123-24 du Code de commerce) ; le seuil de 10 000 € deux années de suite ne vaut que pour les activités non commerciales. VÉRIFIÉ (F35991, lue le 28/11/2026). Un compte séparé au nom de l'EI suffit, pas forcément une offre « pro » payante (ESTIMÉ, même fiche résumée). Dans la checklist d'ouverture ; le compte dédié sert aussi à lire le cash sans erreur (`tresorerie.md`).
- Immatriculation d'une activité commerciale : une déclaration sur l'honneur de non-condamnation fait partie des pièces (art. A.123-51 du Code de commerce, VÉRIFIÉ sur le document lu par la recherche J le 28/11/2026 ; exigence exacte au guichet unique pour une micro : INCONNU). À revoir au passage en société.
- Mention « EI » avec le nom sur les documents et le site : `legal-vente-fr.md` §5.

## 2. ACRE
- Délai : demande dans les 60 jours qui suivent la date d'ouverture de l'activité indiquée sur le justificatif de création. Taux minoré : 75 % du taux normal (25 % de réduction). VÉRIFIÉ (entreprendre.service-public.gouv.fr F11677, « vérifié le 01 juillet 2026 », lue le 28/11/2026).
- Calcul de la date limite : date de début d'activité lue dans MON-ENTREPRISE.md + 60 jours (ESTIMÉ, calcul ; la date du justificatif fait foi).
- Durée : jusqu'à la fin du 3e trimestre civil qui suit le début d'activité, donc 10 à 12 mois selon le mois de départ. VÉRIFIÉ (même fiche F11677, même lecture). Calcul : trimestre du début d'activité, puis 3 trimestres pleins (un début en octobre, novembre ou décembre finit le 30/09 de l'année suivante). Dans un P&L, la colonne « si ACRE accordée » ne vaut que pour les mois avant cette date ; après, 12,3 % pour tous.
- Effet : 12,3 % devient environ 9,2 % sur la période aidée (ESTIMÉ, calcul). Dans un P&L, ligne « si ACRE accordée » (`cotisations_acre_pct`), jamais comptée comme acquise tant que l'URSSAF n'a pas répondu.
- Règle : tant que la demande n'est pas déposée, la base l'écrit en tête de chaque réponse business avec le nombre de jours restants ; l'agent ne dépose rien (formulaire, compte et pièce d'identité : Le propriétaire).

## 3. Franchise en base de TVA
- Marchandises, 2026 : 85 000 € de CA l'année précédente (seuil de base), 93 500 € l'année en cours (seuil majoré). Dépasser le seuil majoré = TVA due dès le premier jour du dépassement ; dépasser seulement le seuil de base = fin de la franchise au 1er janvier suivant. Mention sur chaque facture en France : « TVA non applicable - article 293 B du CGI ». VÉRIFIÉ (entreprendre.service-public.gouv.fr F21746, « vérifié le 01 janvier 2026 », lue le 28/11/2026). Le chiffre de 91 900 € des formations est périmé ; la baisse à 25 000 € un temps prévue n'a pas eu lieu.
- La même fiche cite un seuil de 100 000 € de CA dans l'UE pour la franchise transfrontalière (VÉRIFIÉ, même lecture) : hors cas d'une boutique qui vend depuis la France seulement.
- En franchise : pas de TVA facturée, aucune TVA déductible sur les achats (art. 293 E du CGI ; ESTIMÉ, BOFiP BOI-TVA-DECLA-40-10-20 lu en extrait le 28/11/2026).

## 4. Cas BLOQUANT : vendeur en franchise qui fait expédier de Chine, et qui achète sa pub en Irlande
- Une marchandise venue d'un pays tiers supporte la TVA à l'importation. Pour un envoi de 150 € ou moins, le guichet IOSS permet au vendeur de collecter cette TVA à la vente ; sans IOSS, le transporteur la réclame au client à la livraison. VÉRIFIÉ (source secondaire : guide Indy « Dropshipping et TVA », 31/07/2025, ouvert par la recherche A le 28/11/2026). Au-dessus de 150 €, pas d'IOSS : un gros lot ou un upsell qui fait passer le colis au-dessus crée des frais à la porte (`economie-unitaire.md` §9).
- Plusieurs sources affirment qu'un dropshipper doit la TVA française sur ces ventes même en franchise, ou verser une différence depuis la loi de finances 2024. ESTIMÉ (Indy, cabinet d'expertise comptable en extrait ; texte de loi non lu).
- Conséquence : « TVA non applicable » et un calcul sans TVA peuvent être faux pour ce modèle. Règle : AVANT la première vente, la case « TVA du flux d'import : tranchée le <date> par <qui> » est remplie. Tant qu'elle est vide, chaque P&L porte la ligne « à trancher » et la colonne pire cas TVA 20 % (`pnl.py --pire-cas-tva`).
- **Services achetés à des sociétés de l'UE** (Meta, Google, TikTok, Shopify, la plupart des applis) : coût x 1,2 par défaut (`economie-unitaire.md` §1 point 12). Point déclaratif ouvert : un assujetti en franchise qui reçoit un service d'un prestataire d'un autre pays de l'UE peut devoir s'identifier à la TVA (numéro intracommunautaire) et autoliquider, sans déduction. ESTIMÉ (savoir d'opérateur, BOFiP BOI-TVA-DECLA-10-10-20 sur l'autoliquidation lu en extrait le 28/11/2026). À faire trancher.
- Question écrite pour le SIE (Le propriétaire l'envoie) : « EI au régime micro, en franchise de TVA, début d'activité le <date>. 1) Un fournisseur hors UE expédie directement à mes clients particuliers en France des colis de moins de 150 €. La TVA est-elle due, par qui, sur quelle base ; dois-je utiliser l'IOSS ; quelle mention porter sur la facture ? 2) J'achète de la publicité à Meta Platforms Ireland et un abonnement à Shopify International (Irlande). Dois-je demander un numéro de TVA intracommunautaire et autoliquider la TVA sur ces factures, et sur quelle déclaration ? »
- Vente à un professionnel : autre régime, hors périmètre.

## 5. Ventes vers d'autres pays de l'UE
- Ventes à des particuliers d'autres pays de l'UE : tant que leur total annuel, tous pays additionnés, reste sous 10 000 € HT, la règle française s'applique ; au-dessus, on facture la TVA du pays de chaque client et on la déclare par le guichet OSS (règle en place depuis le 01/07/2021). ESTIMÉ (impots.gouv.fr « Suis-je concerné ? » et Commission européenne, lus en extrait le 28/11/2026 ; page à ouvrir pour passer en VÉRIFIÉ). Les « seuils par pays » des formations datent d'avant 2021.
- Un bien expédié depuis la Chine relève de l'import (IOSS), pas de l'OSS. HYPOTHÈSE de lecture, liée au §4.

## 6. Passer en société : quand y penser (décision du propriétaire, avec un professionnel)
- Le plafond micro approche (à 80 % en cours d'année, HYPOTHÈSE de prudence).
- Les dépenses (pub, produit) dépassent durablement la moitié du CA : en société, elles se déduisent, et une société assujettie récupère la TVA de la pub (le plancher de ROAS de `economie-unitaire.md` §4 baisse).
- Un prestataire de paiement, une place de marché ou un pays de vente exige une structure (`marche-pays.md`, `marches-monde.md` §12).
- La base chiffre les deux options côte à côte avec decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) ; elle ne choisit pas le statut.

## 7. Ce que la base refuse
- Désactiver le calcul de taxes de Shopify « pour économiser une taxe cachée » : Shopify Tax ne fait que calculer. Prix pour une boutique de l'UE : gratuit jusqu'à 100 000 € de ventes cumulées (toutes ventes, tous pays ; pour une boutique créée après le 13/05/2026 le seuil est à vie, avant cette date il se remet à zéro chaque année jusqu'au 31/12/2026), puis 0,25 % par commande taxée sur Basic, Grow ou Advanced, plafonné à 0,99 € par commande, seulement dans les pays où la collecte est activée. VÉRIFIÉ (help.shopify.com/manual/taxes/shopify-tax/pricing, ouverte le 28/11/2026). La date de création de la boutique se lit dans l'admin Shopify. Le couper ne change pas la TVA due ; une aide Shopify dit aussi que le guichet OSS ne s'utilise qu'avec son service de taxes (ESTIMÉ, résumé de la recherche H). Revérifier chaque 1er janvier.
- Annoncer un seuil, un taux ou une exonération sans source officielle ouverte : « à trancher par un professionnel ».

## 8. Calendrier des obligations (à recalculer depuis MON-ENTREPRISE.md à chaque P&L)
| Obligation | Date ou rythme | Étiquette | Si on la rate |
|---|---|---|---|
| Demande d'ACRE | début d'activité + 60 jours | VÉRIFIÉ (F11677) ; date ESTIMÉ (calcul) | environ 3 points de cotisations perdus sur la période aidée |
| **CFE : déclaration initiale 1447-C-SD** (cerfa 14187), par la POSTE au SIE | au plus tard le 31/12 de l'année de création | VÉRIFIÉ (F23999, « vérifié le 26 mars 2026 », lue le 28/11/2026) | perte de l'exonération de l'année de création ; préparée par la base, signée et postée par le propriétaire |
| CFE : ensuite | rien l'année de création ; base réduite de moitié l'année suivante ; exonération si le CA HT de l'année N-2 n'a pas dépassé 5 000 € (première année recalculée au prorata) | VÉRIFIÉ (F23999, même lecture) | majoration ; ligne `autres_impots` du P&L dès l'avis reçu |
| Déclaration du CA à l'URSSAF | rythme choisi à la création (lu dans MON-ENTREPRISE.md) ; première échéance donnée par l'espace URSSAF ; chaque période, même à 0 € | VÉRIFIÉ (fiche de l'entreprise) ; échéance INCONNU tant que l'espace n'est pas ouvert | pénalité de retard (montant à lire sur autoentrepreneur.urssaf.fr, INCONNU) |
| Revérification des seuils micro et TVA | chaque 1er janvier | règle du pack | seuil périmé utilisé |
| Fin de l'ACRE (si accordée) | fin du 3e trimestre civil après le début d'activité | VÉRIFIÉ (F11677) ; date ESTIMÉ (calcul) | cotisations sous-estimées dans le P&L si la colonne ACRE est gardée après cette date |
| Factures électroniques : réception | depuis le 01/09/2026, toutes les entreprises, micro comprise : pouvoir recevoir les factures de ses fournisseurs français par une plateforme agréée (PA, ex-PDP) | VÉRIFIÉ (impots.gouv.fr « À partir de quand suis-je concerné », mise à jour du 16/01/2026, ouverte le 28/11/2026) ; inclusion de la franchise en base : ESTIMÉ (le critère est l'assujettissement, pas le paiement de la TVA) | factures de fournisseurs français non reçues ; amende possible (montant INCONNU) |
| Factures électroniques : émission et e-reporting | 01/09/2027 pour les micro et les PME ; ventes à des particuliers : transmission des données de vente et de paiement (e-reporting), pas de facture électronique au client | date VÉRIFIÉ (même page) ; régime B2C et rythme d'une micro : ESTIMÉ | données de vente non transmises ; sanction INCONNU |
| Compte bancaire dédié | dès le début (activité commerciale) | VÉRIFIÉ (F35991) | irrégularité ; cash mal lu |
| Kbis de moins de 3 mois | à redemander pour les prestataires qui l'exigent | VÉRIFIÉ (MON-ENTREPRISE.md) | dossier de paiement refusé |
La base écrit dans chaque P&L la prochaine échéance et le nombre de jours restants ; le propriétaire déclare et paie. Plateforme de facturation : l'agent compare les offres (liste des plateformes agréées sur impots.gouv.fr), le propriétaire choisit et crée le compte ; un choix payant suit `outils-couts.md` §1.

## 9. Quel statut quand rien n'est écrit : les questions et les options par pays
La base ne choisit jamais un statut. Elle pose ces questions dans l'ordre (réponses datées dans DECISIONS.md) :
1. Dans quel pays vit le propriétaire et où est (sera) immatriculée l'entreprise ?
2. Entreprise individuelle ou société ? Assujettie à la TVA ou non (franchise, seuil) ?
3. Où est la clientèle (un ou plusieurs pays) et où est le stock ?
Conséquence à chiffrer pour chaque option : cotisations ou impôt (`cotisations_pct`), TVA de vente (retirée du prix ou non), TVA de pub (récupérée ou perdue), seuils de dépassement, formalités par pays. Le calcul se fait avec `pnl.py` (`statut_tva`, `pays`) ; un professionnel local tranche.

## 10. Statuts courants par pays (repères, ESTIMÉ, savoir d'opérateur ; chaque point se relit sur la source officielle du pays)
| Pays | Formes courantes | Ce qui change pour une boutique en ligne |
|---|---|---|
| France | micro-entreprise, EURL, SASU, SAS, SARL | §1 à §8 ; en société la dépense de pub est déductible et la TVA se récupère |
| Allemagne | entreprise individuelle (Gewerbe), UG, GmbH | petit seuil de TVA pour « Kleinunternehmer » (nom et seuil à relire) ; Impressum et enregistrement au registre des emballages avant la vente |
| Espagne, Italie, Pays-Bas, Belgique | indépendant (autónomo, ditta individuale, eenmanszaak), société | régimes forfaitaires de TVA et de cotisations propres à chaque pays, INCONNUS ici |
| Royaume-Uni | sole trader, Ltd | seuil d'inscription à la TVA pour un vendeur établi : 90 000 GBP (ESTIMÉ, résultat de recherche) ; vendeur étranger : pas de seuil s'il détient les biens au Royaume-Uni (VÉRIFIÉ gov.uk, `marches-monde.md` §5) |
| États-Unis | LLC (imposition transparente par défaut), C-corp | pas de TVA : sales tax par État ; numéro EIN ; compte bancaire américain ; un non-résident peut posséder une LLC ; LLC à associé unique étranger : formulaire 5472 joint à une déclaration 1120 « pro forma », chaque année, même sans vente, pénalité de 25 000 USD par formulaire manquant ou très incomplet (ESTIMÉ, cabinets fiscaux cités par la recherche du 28/11/2026 ; instructions IRS non ouvertes) ; impôt sur le bénéfice : clé `impot_profit_pct` de `pnl.py`, jamais un % du CA (§11 bis) |
| Canada | entreprise individuelle, société | inscription à la TPS à partir de 30 000 CAD (ESTIMÉ) ; taxes provinciales |
| Australie, Nouvelle-Zélande | ABN et société, inscription GST | seuils 75 000 AUD, 60 000 NZD pour un vendeur étranger (`marches-monde.md` §6 et §7) |
| Suisse | entreprise individuelle, Sàrl, SA | assujettissement dès 100 000 CHF pour la vente à distance de petits envois (VÉRIFIÉ, `marches-monde.md` §9) |
| Estonie, Irlande, autres | société locale, résidence électronique (e-residency) | une société étrangère peut vendre dans toute l'UE ; le lieu de gestion et la résidence fiscale du dirigeant restent soumis aux règles de son pays (ESTIMÉ, risque de double imposition ; avis d'un professionnel) |

## 11. Ouvrir une entreprise à l'étranger (quand un pays ou un prestataire l'exige)
- **Quand y penser** : le prestataire de paiement ou la marketplace exige une structure locale ; le pays exige une inscription fiscale (TVA, GST, sales tax) ; la clientèle attend un SAV et un retour locaux ; le propriétaire déménage.
- **Ce que la base prépare** (le propriétaire ou un professionnel agit) : liste des pièces, comparaison des options (coût de création, coût annuel, comptabilité, domiciliation, compte bancaire, TVA, risque de double imposition), calendrier des déclarations, chiffrage dans `pnl.py`.
- **Ce que la base refuse** : choisir seule, ouvrir un compte, payer des frais de création, utiliser un prête-nom ou une adresse fictive, installer une société « boîte aux lettres » sans substance. Tout paiement ou création de compte est un geste du propriétaire (règle commune 4).
- **Déménagement du propriétaire** : la résidence fiscale change ; l'entreprise existante peut devoir fermer, se transformer ou continuer sous conditions ; avis d'un professionnel des deux pays avant la date de départ ; `statut-fiscal` du projet à jour dans MON-ENTREPRISE.md.
- **Marque et nom** : vérification dans le registre du pays (INPI, EUIPO, USPTO, UKIPO) avant tout investissement (ecom-marque).

## 11 bis. LLC américaine détenue depuis l'étranger : pièces, calendrier, pièges (ESTIMÉ sauf mention ; à faire valider par un comptable américain ET un conseil du pays de résidence avant la création)
- **Pièces et étapes** (geste du propriétaire, la base prépare) : choix de l'État de création (Delaware, Wyoming, Nouveau-Mexique, ou l'État du stock) ; statuts (articles of organization) et contrat d'exploitation (operating agreement) ; agent enregistré dans l'État ; numéro EIN auprès de l'IRS (formulaire SS-4 ; sans numéro de sécurité sociale, demande par fax ou courrier, délai de plusieurs semaines) ; compte bancaire américain au nom de la LLC ; adresse et téléphone américains pour Shopify Payments, Stripe et la marque ; inscription à la sales tax dans chaque État où existe un nexus (`marches-monde.md` §3).
- **Calendrier annuel** : formulaire 5472 + 1120 pro forma (échéance d'avril, prorogation de 6 mois possible par le formulaire 7004 déposé à temps, ESTIMÉ, source secondaire unique) ; rapport annuel et taxe annuelle de l'État (montant par État, INCONNU ici ; exemple d'ordre de grandeur Delaware : taxe annuelle des LLC de quelques centaines de dollars, ESTIMÉ) ; déclarations de sales tax aux fréquences fixées par chaque État ; déclaration des bénéficiaires effectifs à FinCEN : supprimée pour une LLC créée aux États-Unis depuis le 14/08/2026 (ESTIMÉ, KPMG, BDO, Davis Polk) ; la banque continue de demander l'identité des bénéficiaires.
- **Impôt** : une LLC à associé unique est par défaut « transparente » (disregarded) : pas d'impôt fédéral au niveau de la LLC ; le bénéfice est imposé chez le propriétaire, dans son pays de résidence selon la convention fiscale entre les deux pays, et aux États-Unis seulement s'il y a une activité « effectivement liée » (stock, employé, bureau aux États-Unis : à trancher par un conseil) (ESTIMÉ). Un propriétaire résident en France doit en général déclarer les revenus de la LLC en France et le compte bancaire étranger (formulaire de compte à l'étranger) ; traitement exact : INCONNU ici, avis d'un avocat fiscaliste franco-américain obligatoire avant la création.
- **Pièges** : formulaire 5472 oublié (25 000 USD) ; LLC dans un État et stock dans un autre (deux États à suivre) ; compte bancaire refusé faute d'adresse ; conversion de devise à chaque versement ; prête-nom ou adresse fictive : refusé (§11).

## 12. Mécanismes de taxe de vente, tous marchés (détail et seuils : `marches-monde.md`)
| Mécanisme | Où | Ce que fait le vendeur | Étiquette de la source |
|---|---|---|---|
| OSS (guichet unique UE) | UE | déclare dans son pays la TVA de tous les clients de l'UE au-delà de 10 000 EUR | VÉRIFIÉ (impots.gouv.fr) |
| IOSS | UE, biens importés de 150 EUR ou moins | facture la TVA du pays du client à la vente, déclare mensuellement | ESTIMÉ (savoir d'opérateur) |
| Droits de douane de 3 EUR et frais de 2 EUR | UE, petits colis | intègre ces coûts à `droits_colis` | VÉRIFIÉ (douane.gouv.fr) |
| TVA britannique à la vente | Royaume-Uni, colis de 135 GBP ou moins | s'inscrit, facture et déclare | VÉRIFIÉ (gov.uk) |
| Sales tax et nexus | États-Unis | s'inscrit par État dès le seuil, collecte en sus du prix | ESTIMÉ (recherche, Wolters Kluwer) |
| TPS, TVH, TVP, TVQ | Canada | s'inscrit à partir du seuil, taxe selon la province | ESTIMÉ |
| GST | Australie, Nouvelle-Zélande | s'inscrit au-dessus du seuil, facture sur les biens de 1 000 AUD ou NZD ou moins | seuil NZ VÉRIFIÉ (ird.govt.nz) ; reste ESTIMÉ |
| TVA suisse de vente à distance | Suisse | s'inscrit à 100 000 CHF | VÉRIFIÉ (estv.admin.ch) |
| TVA du Golfe | Émirats, Arabie | INCONNU | INCONNU |
| Taxes brésiliennes | Brésil | régime de la plateforme ou société locale | ESTIMÉ |
Règle d'usage : le skill ne tranche pas l'assujettissement ni le seuil ; il pose la question écrite au service fiscal compétent (envoyée par le propriétaire) et chiffre les deux options.
