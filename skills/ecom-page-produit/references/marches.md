Version 0.19.0, 2026-11-28. À charger dès que la boutique vend, ou va vendre, dans un pays que le projet nomme, et AVANT de dire « légal » ou « conforme » : `legal-fr.md` ne vaut que pour la France. Marché, langue, devise, statut : lus dans le projet (règle commune 5), jamais « France » par défaut ; rien d'écrit : poser la question ou présenter les marchés possibles avec leurs conséquences (§1). Atlas général (taille, panier, CPM, droits, TVA) : `expert-ecom/references/marches-monde.md` (écrit par un autre agent ; si le fichier manque, le dire). Étiquettes : VÉRIFIÉ ne s'écrit que pour une page ouverte ce jour ; le reste est ESTIMÉ (connaissance d'opérateur ou extrait de recherche non ouvert, à rouvrir avant usage) ; les règles datées ont leur ligne en §7.

# La page selon le marché : ce qui change, ce qui ne change pas

## 0. Ne change jamais, quel que soit le pays
Premier écran lisible sur téléphone, une objection n°1 traitée au bouton, preuve réelle (jamais fabriquée), prix, frais de port et délai visibles AVANT le paiement, retours et contact trouvables en deux touches, aucune fausse urgence, aucun faux avis. Ce qui change : la langue, la façon d'afficher le prix, les mentions obligatoires, les moyens de paiement montrés, le ton et la densité de texte, les unités et tailles.

## 1. Question d'entrée (à poser si le projet ne la tranche pas)
« Pour quels pays la page sera-t-elle vue ET livrée ? » Un visiteur dans un pays qu'on ne livre pas est un coût (et un risque légal si la pub le vise). Options à présenter, avec la conséquence : un seul pays (une seule langue, un jeu de pages légales, un transporteur) ; une zone (UE : une langue par pays si on veut convertir, un jeu légal par pays) ; le monde via Shopify Markets (devises, taxes et droits à régler par marché : ESTIMÉ, fonctions de Shopify à relire dans l'admin). Jamais un pays déduit de la langue de l'agent ni de l'adresse du propriétaire.

## 2. Affichage du prix, de la taxe et du port, par marché
| Marché | Prix affiché | Port, taxes, droits | Prix de référence ou « barré » | Source / étiquette |
|---|---|---|---|---|
| États-Unis | hors taxe de vente ; la taxe s'ajoute à la caisse (varie par État, ville) | affichage du coût total le plus tôt possible : plusieurs États (dont la Californie) exigent le prix tout compris pour certains frais obligatoires ; les droits de douane des produits importés d'Asie sont payés par la boutique (vendeur ou importateur déclarant), jamais laissés à la livraison sans le dire | FTC : un prix de comparaison doit être un prix réellement pratiqué ; Californie : règle des 3 mois ; aucune règle « 30 jours » fédérale | ESTIMÉ |
| Canada | hors taxes (TPS ou TVH, TVP, TVQ selon la province) ; Québec : français obligatoire sur le site pour les consommateurs québécois (Charte de la langue française, ESTIMÉ) | idem États-Unis pour les droits ; prix en dollars canadiens ou conversion dite | Loi sur la concurrence : prix « régulier » réel, 50 % du temps (ESTIMÉ) | ESTIMÉ |
| Royaume-Uni | TTC (TVA 20 % incluse) pour le consommateur | DMCC Act 2024 en vigueur depuis le 6 avril 2025 (ESTIMÉ) : prix total dès l'affichage, frais obligatoires inclus (« drip pricing » interdit) | prix de référence réellement pratiqué, pas de règle chiffrée de 30 jours : le CMA et le code de la publicité (ASA) jugent à l'usage (ESTIMÉ) | ESTIMÉ |
| UE (tous pays) | TTC, TVA du pays de livraison | frais de port visibles avant l'achat ; droits : voir le tableau douane de `marches-monde.md` (droit forfaitaire de 3 € par article distinct par code tarifaire pour un colis de 150 € ou moins, du 1er juillet 2026 jusqu'au 1er juillet 2028, déclaré et payé par le vendeur ou l'importateur ; VÉRIFIÉ, commission.europa.eu, 28/11/2026) | directive Omnibus : annonce de réduction = prix le plus bas des 30 derniers jours, dans tous les États membres (ESTIMÉ ; France : L.112-1-1, voir `legal-fr.md`) | ESTIMÉ sauf mention |
| Allemagne, Autriche | TTC ; prix de base par kilo, litre ou mètre pour les produits vendus au poids ou volume (PAngV) | « zzgl. Versand » : lien vers les frais de port près du prix | règle des 30 jours, appliquée très strictement par les concurrents (mises en demeure, Abmahnung : ESTIMÉ) | ESTIMÉ |
| Espagne, Italie, Pays-Bas, Belgique, Pologne, pays nordiques | TTC ; prix unitaire pour les produits au poids | même règle UE | même directive ; transposition à lire par pays | ESTIMÉ |
| Suisse | TTC en CHF (TVA 8,1 % : ESTIMÉ) ; prix en CHF attendu | pas de droits sur les petits envois sous le seuil de la franchise ; une boutique étrangère dont le chiffre d'affaires de petits envois atteint 100 000 CHF par an devient assujettie (VÉRIFIÉ, estv.admin.ch, 28/11/2026) | pas de règle européenne ; loi contre la concurrence déloyale (ESTIMÉ) | VÉRIFIÉ pour le seuil |
| Australie | prix TTC (GST 10 % incluse) obligatoire | GST à la caisse pour les biens de 1 000 AUD ou moins vendus à un consommateur ; seuil d'inscription du vendeur étranger 75 000 AUD sur 12 mois (extrait ATO non ouvert : ESTIMÉ) | prix unique affiché (Australian Consumer Law) ; panneau « pas de remboursement » illégal | ESTIMÉ |
| Nouvelle-Zélande | TTC (GST 15 %, ESTIMÉ) | idem Australie dans l'esprit | Fair Trading Act : prix réel | ESTIMÉ |
| Golfe (Émirats, Arabie saoudite, Qatar...) | TTC (TVA 5 % aux Émirats, 15 % en Arabie saoudite : ESTIMÉ) ; arabe et anglais ; paiement à la livraison très demandé | seuil de franchise douanière aux Émirats autour de 1 000 AED pour le B2C (extrait DHL, ESTIMÉ) ; inscription des importateurs à Abou Dabi | règles locales de protection du consommateur à lire (INCONNU) | ESTIMÉ / INCONNU |
| Amérique latine (Brésil, Mexique, Chili, Colombie) | TTC ; prix en monnaie locale et paiement en N fois sans frais attendu au Brésil (parcelamento) | impôts d'importation lourds au Brésil (INCONNU pour le détail à la date) ; livraison transfrontalière lente | Brésil : Código de Defesa do Consumidor, droit de rétractation 7 jours à distance (ESTIMÉ) | ESTIMÉ / INCONNU |

## 3. Pages et mentions par pays (jeu minimal ; un avocat ou le propriétaire valide, l'agent ne rend jamais un avis juridique)
| Marché | Pages et mentions attendues | Piège fréquent |
|---|---|---|
| États-Unis | Politique de confidentialité (CalOPPA et lois d'État : CCPA/CPRA selon seuils, bandeau d'opposition à la vente ou au partage de données quand l'État l'exige), conditions de vente, politique de retour, d'expédition ; accessibilité du site (ADA : plaintes fréquentes contre les boutiques, norme de référence WCAG 2.1 AA, ESTIMÉ) | politique de retour absente (obligatoire dans plusieurs États) ; garantie écrite = loi Magnuson-Moss ; règle FTC « Mail, Internet or Telephone Order » : expédier dans le délai annoncé ou, à défaut, 30 jours, sinon avertir et offrir le remboursement (ESTIMÉ) |
| Canada | idem + loi fédérale PIPEDA et, au Québec, loi 25 ; site en français pour le Québec | page uniquement en anglais pour une pub ciblant le Québec |
| Royaume-Uni | identité de la société (nom, numéro d'enregistrement, siège) sur le site, politique d'annulation 14 jours (Consumer Contracts Regulations), UK GDPR, bandeau de cookies (PECR) | croire que l'UE couvre le Royaume-Uni : lois séparées depuis le Brexit |
| UE générique | mentions légales, CGV, droit de rétractation 14 jours avec formulaire type, garantie légale de conformité 2 ans (ne peut pas être remplacée par une garantie de 30 jours), RGPD, cookies, médiateur ou plateforme de règlement des litiges selon le pays, accessibilité (European Accessibility Act, applicable depuis le 28 juin 2025 à la vente en ligne, micro-entreprises de services exemptées : ESTIMÉ) | bouton de rétractation en ligne obligatoire depuis le 19 juin 2026 pour les contrats en ligne avec droit de rétractation : libellé du type « retirer le contrat ici » puis « confirmer la rétractation » (VÉRIFIÉ, source secondaire : hlc.com, 28/11/2026) |
| Allemagne | Impressum (identité, contact, numéro de TVA), CGV (AGB), Widerrufsbelehrung et formulaire de rétractation, Datenschutzerklärung, information sur le règlement des litiges, prix de base, REP emballages (VerpackG, numéro LUCID) ; mention de la garantie légale de 2 ans | Impressum incomplet ou absent = mise en demeure par un concurrent (ESTIMÉ) ; emballages sans enregistrement LUCID : vente interdite (ESTIMÉ) |
| Autriche | proche de l'Allemagne | -- |
| Espagne | aviso legal (LSSI), CGV, rétractation 14 jours, politique de cookies (AEPD stricte) | cookies mal consentis |
| Italie | numéro de TVA (P.IVA) affiché, condizioni di vendita, informativa privacy, garanzia légale 24 mois (ESTIMÉ) | ADR : lien vers la plateforme de médiation selon le cas |
| Pays-Bas, Belgique | numéro d'entreprise (KvK aux Pays-Bas, BCE/KBO en Belgique) affiché ; conditions générales ; néerlandais attendu ; Belgique : néerlandais et français | pages en anglais seul : conversion plus faible (HYPOTHÈSE d'opérateur) |
| Pays nordiques | conditions en langue locale ; droit de retour 14 jours (UE) ; Norvège : EEE mais pas UE, TVA à 25 % et seuils propres (ESTIMÉ) | Norvège et Suisse : hors UE, pas d'OSS |
| Pologne | regulamin (règlement de la boutique) obligatoire, rétractation 14 jours, polonais | paiement BLIK absent = abandon (voir §4) |
| Suisse | mentions légales (Impressum), CGV, nouvelle loi sur la protection des données (nLPD), langues selon la région (allemand, français, italien) | pas de droit de rétractation légal pour la vente en ligne de biens (ESTIMÉ) : la politique de retour est une promesse commerciale à tenir |
| Australie, Nouvelle-Zélande | numéro d'entreprise (ABN en Australie), garanties du consommateur non excluables (Australian Consumer Law ; Consumer Guarantees Act en NZ) à ne pas contredire dans la page de retours | « aucun retour ni remboursement » : illégal |
| Golfe | langue arabe (écriture de droite à gauche) et anglais, licence commerciale locale demandée par certains prestataires de paiement, protection des données (lois récentes, ESTIMÉ) | INCONNU : exigences exactes d'une boutique étrangère qui livre sans entité locale |
| Amérique latine | langue locale (portugais au Brésil), numéro fiscal du client demandé à la caisse au Brésil (CPF : ESTIMÉ) | INCONNU : coût réel des droits à la livraison |

## 4. Paiements montrés à la caisse et près du bouton (rappel de ce qui convertit)
Règle : la page montre les moyens que l'acheteur du pays utilise ; un moyen absent est une raison d'abandon, un moyen non branché est une fausse promesse (jamais de logo d'un moyen non actif). À lire dans la boutique, par marché.
| Marché | Moyens courants (ESTIMÉ ; parts à rouvrir avant d'en citer une) |
|---|---|
| États-Unis, Canada | cartes, Apple Pay, Google Pay, PayPal, Shop Pay ; paiement fractionné (Affirm, Klarna, Afterpay) |
| Royaume-Uni | cartes, PayPal, Apple Pay ; Klarna, Clearpay |
| France | carte (CB), PayPal, Apple Pay ; paiement en plusieurs fois |
| Allemagne, Autriche | PayPal, achat sur facture (Klarna ou équivalent), prélèvement SEPA, cartes ; la facture à payer plus tard est une attente forte |
| Pays-Bas | iDEAL (part dominante des paiements en ligne : 73 %, extrait Nuvei 2026 non ouvert, ESTIMÉ) |
| Belgique | Bancontact, cartes |
| Pologne | BLIK (premier moyen d'après un extrait 2026 non ouvert, ESTIMÉ), virement rapide, cartes ; livraison en consigne InPost |
| Espagne, Italie | cartes, PayPal, Bizum (Espagne), Satispay ou PostePay (Italie) |
| Pays nordiques | Klarna, Swish (Suède), MobilePay/Vipps ; cartes |
| Suisse | TWINT, PostFinance, cartes, facture |
| Australie, Nouvelle-Zélande | cartes, PayPal, Afterpay, Zip |
| Golfe | paiement à la livraison, cartes locales (mada en Arabie saoudite), Tabby, Tamara (paiement fractionné) |
| Brésil | Pix (extrait Gr4vy 2026 non ouvert), cartes en plusieurs fois, boleto |
| Mexique | OXXO (paiement en espèces), cartes, Mercado Pago |
Le paiement à la livraison (COD) : taux de refus élevé (HYPOTHÈSE d'opérateur, 15 à 30 % selon le marché, aucune source ouverte) ; il se chiffre dans l'offre (ecom-offre `marches.md`), pas sur la page.

## 5. Langue, ton et densité de texte
| Marché | Langue et ton | Densité |
|---|---|---|
| États-Unis | direct, bénéfice d'abord, preuve sociale forte (avis, garantie de remboursement très visible), pages longues tolérées | moyenne à élevée ; garantie en gros |
| Royaume-Uni | plus sobre, ironie légère, orthographe britannique (colour, grey), prix en livres | moyenne |
| Allemagne, Autriche, Suisse alémanique | factuel, chiffré, technique, vouvoiement (« Sie »), certificats et normes appréciés | élevée : fiche technique complète attendue |
| France | voir `peu-de-texte.md` | basse à moyenne |
| Espagne, Italie | chaleureux, tutoiement fréquent en mode et beauté ; langue du pays, pas un espagnol d'Amérique latine | moyenne |
| Pays-Bas, Belgique néerlandophone | direct, sobre, prix et délai d'abord ; néerlandais, pas anglais seul | moyenne |
| Pays nordiques | minimaliste, honnête, durabilité attendue (et surveillée : aucune allégation écologique sans preuve) | basse |
| Pologne | polonais ; prix et livraison en consigne en vue | moyenne |
| Australie, NZ | familier, anglais australien, saisons inversées (hiver en juin) | moyenne |
| Golfe | arabe (écriture de droite à gauche : tout le gabarit s'inverse) et anglais, images respectueuses des normes locales, pic de ventes autour du Ramadan | à tester |
| Brésil, Amérique latine | portugais du Brésil ou espagnol local (jamais l'espagnol d'Espagne tel quel), paiement en N fois en gros | moyenne |
Traduction : jamais une traduction automatique brute sur une fiche qui vend ; relecture par un natif (geste du propriétaire, ou prestataire sur devis : jamais dépensé par l'agent). Unités : centimètres, kilos, litres sauf États-Unis (pouces, livres, onces) ; tailles de vêtements et de chaussures converties dans un tableau, pas supposées (mode : voir `niches.md`).

## 6. Sécurité produit et étiquetage : ce que la page doit afficher selon la zone
| Zone | Règle | Ce que la page porte |
|---|---|---|
| UE | règlement sur la sécurité générale des produits (GPSR), applicable depuis le 13 décembre 2024 (ESTIMÉ) : nom et adresse du fabricant, personne responsable dans l'UE, identification du produit (lot ou modèle), avertissements et notice dans la langue du pays | une zone « informations produit et sécurité » sur la fiche ou un lien ; sans elle, retrait possible sur les plateformes |
| Royaume-Uni | règlement sur la sécurité générale des produits (GPSR britannique : ESTIMÉ), marquage UKCA ou CE accepté selon les familles (à relire) | idem, avec personne responsable au Royaume-Uni |
| États-Unis | CPSC : certificat de produit pour les articles pour enfants (CPC), tests par un laboratoire accrédité, étiquettes de traçabilité, Proposition 65 de Californie : avertissement avant l'achat si une substance de la liste est présente (ESTIMÉ) ; FDA pour cosmétiques, aliments, compléments | avertissement Prop 65 visible sur la page quand il s'applique ; âge minimal pour les produits restreints |
| Canada | Loi sur la sécurité des produits de consommation (LCSPC), étiquettes bilingues pour les produits préemballés | étiquette bilingue |
| Australie | normes de sécurité obligatoires de l'ACCC (ex. piles boutons, jouets aimantés : ESTIMÉ), marquage RCM pour les appareils électriques | conformité à citer |
| Golfe, Amérique latine | certificats de conformité à l'importation (SASO en Arabie saoudite, Anatel au Brésil pour les radios : ESTIMÉ) | INCONNU pour le détail |
Aucune mention de conformité (« CE », « testé », « conforme FDA ») n'est affichée sans le document correspondant dans le dossier du produit (règle de `legal-fr.md`, valable pour tous les pays).

## 7. Règles datées de ce fichier (à reporter dans `expert-ecom/references/regles-datees.md`, revérification)
| Règle | Lue le | Revérifier le | Source |
|---|---|---|---|
| Droit forfaitaire de 3 € par article (code tarifaire) pour colis de 150 € ou moins, jusqu'au 1er juillet 2028 | 2026-11-28 | 2027-01-15 | commission.europa.eu (VÉRIFIÉ) |
| Bouton de rétractation en ligne, UE, depuis le 19 juin 2026 ; transposition par pays | 2026-11-28 | 2027-02-01 | hlc.com (VÉRIFIÉ, source secondaire) |
| Seuil suisse de 100 000 CHF pour les envois à bas prix | 2026-11-28 | 2027-03-01 | estv.admin.ch (VÉRIFIÉ) |
| Suppression de l'exonération de 135 £ au Royaume-Uni : annoncée, date d'effet non lue sur la page | 2026-11-28 | 2027-01-15 | gov.uk (VÉRIFIÉ pour l'annonce, INCONNU pour la date) |
| GPSR (13/12/2024), EAA (28/06/2025), DMCC Act (06/04/2025), prix de référence UE à 30 jours, Prop 65 | 2026-11-28 | 2027-03-01 | connaissance d'opérateur (ESTIMÉ) |
| Taxes de vente américaines, politique de retour obligatoire par État | 2026-11-28 | 2027-03-01 | ESTIMÉ |

## 8. Ce qui reste INCONNU (à ne jamais combler au jugé)
Exigences d'une boutique étrangère sans entité locale dans le Golfe et en Amérique latine ; coût réel des droits à la livraison au Brésil et au Mexique ; transposition nationale du bouton de rétractation dans chaque pays ; date d'effet de la fin de l'exonération britannique ; texte exact des lois de prix de référence par pays hors France. Une page à ouvrir dans l'un de ces cas : « marché à instruire » en tête de la réponse, et le propriétaire décide d'ouvrir ou non.
