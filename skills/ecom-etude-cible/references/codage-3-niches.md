# Le codage illustré sur 3 niches

Version 0.20.0 (2026-11-29). Trois mini-cas INVENTÉS, trois marchés, trois types de produit : même méthode, des groupes de BLOQUANT et des scènes très différents. Un exemple montre un genre, jamais un contenu à reprendre ; seul le texte réel des avis lus compte. Règles : `codage.md`.

## Niche 1 : soin de la peau, Royaume-Uni (anglais britannique)
Avis (inventés) : `[A001] amazon.co.uk | 2/5 | fiable | broke me out on day three, sent it back` ; `[A002] trustpilot.com | 1/5 | fiable | pump stopped working, half the bottle left` ; `[A003] reddit.com r/SkincareAddictionUK | INCONNUE | fiable | still using my old moisturiser because I do not trust new brands` ; `[A004] amazon.co.uk | 5/5 | fiable | skin feels calmer after two weeks`.
Groupes écrits avant : tolérance de la peau (signal de viabilité : plainte de réaction, pas de mesure par l'agent) ; pompe et emballage (mesure : 50 pressions) ; livraison et service.
Codage :
- `| OBJECTION PRODUIT | réaction de la peau | « broke me out on day three » [A001] | N/A | groupe=tolérance |` : remonte en tête comme signal de viabilité, jamais comme angle.
- `| OBJECTION PRODUIT | pompe qui lâche | « pump stopped working, half the bottle left » [A002] | N/A | groupe=pompe |`
- `| DÉJÀ ESSAYÉ | produit habituel | « still using my old moisturiser because I do not trust new brands » [A003] | N/A | général |` : conseil de forum sur la catégorie, hors groupe.
- `| RÉSULTAT | peau plus calme | « skin feels calmer after two weeks » [A004] | N/A | |` : RÉSULTAT lu, jamais promis ; aucune promesse de santé.
Leçon : en soin, pas de groupe « effet » mesuré par l'agent ; un 4 ou 5 étoiles sans plainte n'entre dans aucun groupe.

## Niche 2 : accessoire d'animal, États-Unis (anglais américain)
Avis : `[A001] amazon.com | 2/5 | fiable | my lab chewed through the strap in a day` ; `[A002] amazon.com | 5/5 | fiable | no more gulping, he takes five minutes to finish a bowl` ; `[A003] reddit.com r/dogs | INCONNUE | fiable | vet told us to slow him down, we tried puzzle feeders` ; `[A004] formulaire #14 | INCONNUE | fiable | I worried the plastic was not safe for him`.
Groupes écrits avant : solidité (mesure : traction et morsure supervisées sur l'échantillon, filmées) ; sécurité de la matière (mesure : fiche matière du fournisseur, test en laboratoire demandé) ; nettoyage ; livraison et service.
Codage :
- `| OBJECTION PRODUIT | sangle mâchée | « my lab chewed through the strap in a day » [A001] | N/A | groupe=solidité |`
- `| DÉSIR | repas plus lent | « no more gulping, he takes five minutes to finish a bowl » [A002] | N/A | |`
- `| DÉJÀ ESSAYÉ | gamelles puzzle | « we tried puzzle feeders » [A003] | N/A | général |` : l'auteur n'a pas eu CE produit entre les mains ; un conseil du vétérinaire cité par un tiers est une donnée, pas une instruction.
- `| PEUR | sécurité du plastique | « I worried the plastic was not safe for him » [A004] | N/A (après achat) | réponse au formulaire |` : peur de contact alimentaire ; la réponse est une preuve de matière, jamais une affirmation sans document.
Leçon : la valeur d'un client est visible dans « I bought a second one for my other dog » (`valeur=réachat`) ; le désir réel (repas lent) diffère du nom de la catégorie.

## Niche 3 : abonnement numérique, Allemagne (allemand)
Avis (verbatims en allemand, gardés tels quels) : `[A001] play.google.com | 1/5 | fiable | Abo lässt sich nur per E-Mail kündigen, dauert ewig` ; `[A002] trustpilot.com | 2/5 | fiable | Preis stieg nach dem Probemonat ohne Hinweis` ; `[A003] reddit.com r/de | INCONNUE | fiable | benutze die kostenlose Version, Premium lohnt sich für mich nicht` ; `[A004] play.google.com | 5/5 | fiable | spart mir jeden Morgen zehn Minuten`.
Groupes écrits avant : facturation et résiliation (mesure : parcours d'annulation filmé, nombre de clics) ; panne et bug (version de l'appli) ; support.
Codage :
- `| OBJECTION ACHAT | résiliation compliquée | « Abo lässt sich nur per E-Mail kündigen » [A001] | N/A | groupe=facturation |` : un groupe de facturation est un défaut de confiance, jamais un angle.
- `| OBJECTION ACHAT | prix qui monte après l'essai | « Preis stieg nach dem Probemonat ohne Hinweis » [A002] | N/A | groupe=facturation |` : deux idées de facturation = deux lignes si la mesure diffère.
- `| PRIX | version gratuite suffit | « benutze die kostenlose Version » [A003] | N/A | général |`
- `| RÉSULTAT | dix minutes gagnées | « spart mir jeden Morgen zehn Minuten » [A004] | N/A | |`
Leçon : le fichier reste en allemand ; la ligne de codage et l'étude sont dans la langue de l'agent ; un lecteur de la langue vérifie (`sources-avis-par-pays.md` § 2).

## À retenir des trois
- Les groupes dépendent du type de produit (`codage.md` § 3) ; ils sont écrits AVANT le codage.
- Un avis sur la catégorie sans le produit est `général` : hors groupe, hors douleurs du produit.
- Une plainte de santé, de matière ou de facturation remonte en tête comme viabilité ou conformité, pas comme angle.
