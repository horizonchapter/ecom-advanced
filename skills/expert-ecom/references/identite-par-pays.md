# Identité légale du vendeur, pays par pays (mentions du site, Merchant Center, MARQUE.md, pied d'e-mail)

Version 0.x, rédigé le 2026-11-29. Une seule table pour tout le pack : ecom-google (grille Merchant Center, point 8), ecom-marque (section 10 de MARQUE.md), ecom-retention (pied légal des e-mails) et ecom-page-produit (pages légales) la lisent au lieu de la réécrire. Les valeurs viennent de la fiche entreprise de LA boutique (`administratif/MON-ENTREPRISE.md` ou équivalent), jamais inventées. Revérifier le 2027-05-29.

## 1. Ce qui doit se lire sur le site, selon le pays d'immatriculation du vendeur
| Pays et forme | Mentions minimales sur le site | Source et statut |
|---|---|---|
| France, entreprise individuelle (micro) | nom avec « EI », SIRET, RCS ou RNE selon l'activité, adresse, e-mail, téléphone, mention de TVA (« TVA non applicable, art. 293 B du CGI » en franchise) | `legal-vente-fr.md` (détail daté) |
| France, société (SAS, SARL) | dénomination, forme, capital, siège, RCS et numéro, numéro de TVA intracommunautaire, directeur de la publication, contact | `legal-vente-fr.md` : ESTIMÉ pour la liste société, à relire |
| Royaume-Uni, Ltd | nom complet avec « Limited » ou « Ltd », numéro d'immatriculation (Companies House), adresse du siège, partie du Royaume-Uni où elle est immatriculée (England and Wales, Scotland, Northern Ireland) ; tous les directeurs si l'un est cité | gov.uk, « Running a limited company : signs, stationery and promotional material », ouverte le 29/11/2026 : VÉRIFIÉ |
| Royaume-Uni, en plus pour toute vente en ligne | adresse géographique, e-mail, numéro de TVA britannique si immatriculé | Electronic Commerce Regulations 2002, savoir d'opérateur, legislation.gov.uk non rouverte : ESTIMÉ |
| Allemagne, GmbH (Impressum, § 5 DDG) | nom, adresse du siège, forme juridique, gérants (Geschäftsführer), capital si un chiffre de capital est cité, e-mail et un moyen de contact rapide, registre du commerce et numéro (HRB), numéro de TVA (USt-IdNr.) ou Wirtschafts-IdNr. s'il existe ; facile à trouver, accessible directement, toujours disponible | gesetze-im-internet.de, § 5 DDG, ouverte le 29/11/2026 : VÉRIFIÉ |
| Allemagne, entreprise individuelle | nom et prénom, adresse, contact, numéro de TVA s'il existe | même texte : VÉRIFIÉ pour le principe, liste exacte selon la forme |
| Autriche, GmbH | nom, siège, forme, numéro et tribunal du registre (Firmenbuch), numéro de TVA (UID), contact, autorité de surveillance si activité réglementée (§ 5 ECG, § 14 UGB) ; déclaration de propriété du site (§ 25 MedienG) | savoir d'opérateur, ris.bka.gv.at non rouverte : ESTIMÉ |
| États-Unis, LLC ou corporation | pas d'Impressum fédéral ; nom de l'entreprise, adresse postale et contact attendus sur la page Contact et les conditions ; adresse postale valide obligatoire dans chaque e-mail commercial (CAN-SPAM) ; règles d'État en plus (Californie : informations sur les données) | savoir d'opérateur, ftc.gov non rouverte : ESTIMÉ |
| Autre pays | fiche du pays dans `marches-monde.md`, puis texte officiel du pays | INCONNU tant que la fiche n'est pas lue |

## 2. Règles communes à tous les pays
- Une seule identité, la même au site, au flux, dans Merchant Center, sur le descripteur bancaire et dans les e-mails ; un écart se corrige à la source (fiche entreprise), jamais page par page.
- Adresse réelle (siège, domicile ou domiciliation légale) ; jamais une adresse inventée ni celle d'un entrepôt de tiers présentée comme la sienne (pratique refusée). Vendeur hors UE qui vend dans l'UE : opérateur responsable GPSR établi dans l'UE, en plus de sa propre identité (`reglementation-par-type.md`). Vendeur hors Royaume-Uni : personne responsable britannique pour les cosmétiques (SCPN) et les produits qui l'exigent (`marches-monde.md` § 5).
- E-mail au domaine de la boutique ; un contact Gmail ou Outlook personnel affaiblit la confiance et Merchant Center le relève.
- Pays de vente différent du pays d'immatriculation : les mentions du pays d'immatriculation, plus les informations exigées par le pays du client (rétractation, prix, langue).
