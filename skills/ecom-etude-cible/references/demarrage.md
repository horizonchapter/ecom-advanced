# Démarrer une étude (§ 0 du SKILL.md, en détail)

Version : 0.17.0 (historique : CHANGELOG.md). Charger à chaque nouvelle étude, avant la collecte : mode, relectures, pubs déjà testées, hors de France, quand refaire.
En bref :
1. Régler d'abord où écrire, quels scripts, qui relit (§ 0, ligne de configuration).
2. Mode EXPRESS ou COMPLET selon la décision à prendre (§ 1) ; mise à jour sans rien écraser (§ 2 bis).
3. Tout l'existant et toutes les décisions du propriétaire lus en entier (§ 2, § 4) ; résultats des pubs reportés (§ 3).
4. Viabilité en tête, dont les catégories réglementées (§ 6) ; un pays = une étude (§ 7).
5. Quand refaire l'étude, journal des ajouts (§ 8) ; contenu exact de la section 0 (§ 9).

## 0. Où écrire, quels chemins, qui relit (à régler avant tout)
**Configuration de l'installation** (seule ligne propre à une installation ; ailleurs, le skill dit *le projet*, *le relecteur*, *la boîte du relecteur*) : projet = le dossier du projet ; relecteur = un autre agent ou une personne qui n'a pas fait l'étude. Autre installation : remplacer ces quatre valeurs (`<A_REMPLIR>`), rien d'autre.
- **Dossier de la boutique** : celui que nomme le STATE.md du projet (titre et fichiers touchés) ; c'est le dossier `boutique-*` du projet qui contient `strategie/`. Un seul dossier `boutique-*` : c'est lui. Plusieurs, ou aucun `strategie/` : demander au chef direct avant d'écrire, jamais deviner. L'étude va dans `<dossier de la boutique>/strategie/`.
- **Scripts** : appelés par leur chemin complet, depuis n'importe quel dossier : `python "$HOME/.claude/skills/ecom-etude-cible/scripts/compter.py" <étude> <avis-bruts>` (même forme pour `verifier_verbatims.py` ; `$HOME` marche en bash et en PowerShell). Les deux fichiers passés en arguments par leur chemin complet aussi.
  - Contrôle de la copie, avant le premier appel : `--version` sur chaque script rend la version du SKILL.md (`0.17.0`). Script absent, erreur, ou autre version : lancer ceux de `<source du skill>/scripts/` et écrire en tête *scripts de la source, copie installée périmée* ; prévenir le mainteneur du pack, qui refait la copie. Une étude contrôlée par un script d'une autre version n'est jamais dite contrôlée.
- **Relecteur** : un agent de contrôle qualité qui n'a pas fait l'étude. On l'appelle par un message `STATUT : nouveau` dans la boîte du relecteur : objet, chemins complets de l'étude et du fichier d'avis, ce qu'il doit faire (`--version` puis les deux scripts, relire 5 lignes du codage contre l'avis d'origine, contrôler la liste des groupes). Hors de cette installation : tout agent ou toute personne qui n'a pas fait l'étude. En attendant son retour, l'étude porte *relecture demandée le <date>, non faite*.

## 1. Choisir le mode, l'écrire en tête avec son budget de temps
Règle de décision : le mode se choisit sur ce que l'étude doit permettre de décider, pas sur l'envie de tout savoir.
- **EXPRESS** si l'une de ces conditions est vraie : premier test d'un produit (aucune pub jamais lancée), fenêtre datée à moins de 3 semaines (Noël, saison, événement), ou demande écrite du propriétaire.
  - Sections rendues : 0, 3, 5, 6, 7, 12 (3 angles FROID et 2 angles PAGE au plus) et 13. Les autres titres restent à leur place avec *non faites, à faire avant le passage à l'échelle*.
  - Volume : 30 avis entiers fiables minimum (pas 100 visés) ; les règles de comptage, le défaut BLOQUANT, les deux scripts et les règles dures du § 4 restent entiers. Rien n'est allégé sur la preuve : on coupe des sections, jamais le contrôle.
  - Temps : environ 3 h (seuil du skill, non validé sur ventes : 1 h de collecte, 1 h de codage et comptage, 1 h d'écriture et de contrôle). Un agent qui dépasse 5 h s'arrête, rend ce qui est prêt et écrit pourquoi.
  - Grille : la version réduite de `grille-diagnostic.md` (liste en tête de ce fichier-là).
- **COMPLET** dans tous les autres cas, et obligatoirement avant de scaler (passage à l'échelle d'un angle gagnant), sur un marché de stade 3 ou plus, ou après un premier test raté qu'on veut comprendre. Toutes les sections, grille entière. Temps : environ 1 à 2 jours (seuil du skill, non validé sur ventes). Une étude EXPRESS se complète en COMPLET : nouvelle étude datée, qui reprend la précédente (§ 2).
- Erreur de débutant : passer une semaine en recherche sur un produit d'impulsion à 25 € alors que la fenêtre de Noël se ferme. La recherche sert la décision ; une fenêtre perdue ne se rattrape pas.

## 2. Reprendre l'existant d'abord
Liste à lire : tout fichier de `strategie/` (étude, fiche produit, offre, marque, plans et diagnostics de pubs, recherches, avatar, angles, croyances), plus les relevés de concurrents et de pubs du dossier de la boutique (`CONCURRENTS*`, `inspiration-pubs/`, `references-conversion/`, textes de page validés). Chacun est lu en entier, ou dit partiel en tête avec les lignes lues.
- Les avis qu'ils citent sont rangés dans le fichier d'avis ; on ENRICHIT : ce qui manque, ce qui change, avec la preuve. Aucun fichier existant n'est écrasé : la nouvelle étude a sa propre date.
- Un compte d'une étude précédente qu'on ne retrouve pas ligne par ligne dans le fichier d'avis n'est pas repris : on repart du N recomptable (`compter.py`) et on le dit.
- Un fichier non lu en entier : ses avis ne sont pas rangés et l'étude ne dit pas « rien de neuf » à son sujet.
- Un fichier d'avis recopié d'une collecte plus ancienne ou d'un autre agent : le dire en tête (le script prouve la fidélité au fichier, pas à la page d'origine) et relire 5 lignes au hasard sur la source si elle est encore accessible.

## 2 bis. Mettre à jour une étude existante (« mets à jour l'étude »)
Cas : le skill a changé, le journal des ajouts est à verser, un petit lot d'avis arrive, ou le propriétaire a pris des décisions depuis. Ce n'est pas un troisième mode : l'étude garde le mode de l'originale (EXPRESS ou COMPLET) et l'écrit `<mode>, mise à jour de ETUDE-CIBLE-<date>.md`. Règle de décision : une mise à jour rend une étude que la version actuelle du skill accepterait, sans rien perdre de l'ancienne.
1. **Fichiers** : nouvelle étude datée du jour ; l'ancienne reste intacte, jamais retitrée ni modifiée. Sans collecte : on compte le dernier fichier d'avis sous son nom. Avec un lot nouveau : nouveau fichier daté qui reprend toutes les lignes de l'ancien (mêmes ids) puis ajoute les nouvelles, et le dit en tête.
2. **Numérotation** : titres au numéro et au nom du § 3 du SKILL.md. Si l'ancienne étude avait une autre numérotation, la section 0 donne la correspondance en une ligne (*ancienne 13 = section 16*).
3. **Recompter tout ce que les scripts savent compter**, sur le fichier du jour : comptes des scènes et des mots, négatifs, groupes et ratios du BLOQUANT, confiance, classement des angles. Un résultat qui change est écrit au tableau des écarts.
4. **Comptes anciens sans ligne source** (repris d'une recherche, d'un tableau, d'une étude faite à la main) : jamais dans une section, jamais base d'un classement, d'un ratio ou d'un angle. Cités une seule fois, en section 0, au tableau des écarts, sous la forme `13 sur 28 (ancien, non recomptable)`. Si un fait n'a plus de compte recomptable, la section dit *non recomptable, à recollecter* et la recollecte entre dans les 3 manques de fin.
5. **Tableau des écarts** en section 0 : `section | avant (<date>) | maintenant | cause`. Cause = donnée nouvelle, règle du skill (version) ou décision du propriétaire (date). C'est la première chose que lit l'agent qui connaît l'ancienne étude.
6. **Sections sans donnée nouvelle** : reprises telles quelles si leurs comptes sont recomptables, avec *reprise du <date>, recomptée* ; sinon *reprise du <date>, non revue*, sans chiffre.
7. **Ce que la version actuelle exige et que l'ancienne n'avait pas** (exemples : image 0 et 3 hooks par angle FROID, rôle, statut et offre visée de chaque angle, mots de recherche, familles d'objections, groupes du BLOQUANT écrits) : fait dans la mise à jour. Les hooks restent des PROPOSITIONS (sauf consigne contraire du propriétaire). Ce qui ne peut pas être fait sans donnée : écrit dans les 3 manques de fin, avec le geste qui le débloque.
8. **Décisions du propriétaire prises depuis l'ancienne étude** : lues en entier et appliquées (§ 4) avant d'écrire la moindre réponse d'objection ou le moindre angle.
Erreur vue (cas de test du 28/11/2026) : reprendre les sections de l'ancienne étude avec leurs comptes « pour mémoire » et une étiquette de prudence ; l'agent suivant lit le chiffre, pas la prudence.

## 3. Reporter le résultat des pubs déjà testées
Le marché juge un angle ; les avis le fondent seulement.
- Lire le dernier `strategie/DIAGNOSTIC-PUBS-AAAA-MM-JJ.md` (ecom-ads) et `SUIVI-PUBS.md` s'il existe ; citer leur date. Aucun : *aucun angle testé*, écrit en tête.
- Pour chaque angle déjà testé, reporter dans la section 12 son statut de marché avec la date, la métrique qui décide et le fichier source : **GAGNANT** (gagnante au sens d'ecom-ads, avec sa métrique : hook rate, CTR lien, CPA contre le CPA maximal) ou **MORT** (coupé selon les règles de coupe écrites avant le test). Les seuils sont ceux d'ecom-ads, jamais réinventés ici.
- Un angle MORT ne revient pas dans le classement FROID, sauf si la cause de sa mort est ailleurs (page, offre, créa ratée) et que le diagnostic l'écrit : il revient alors À TESTER, avec cette raison.
- Une pub coupée tôt (premier jour, sur le coût par clic ou sans vente, à petit budget) condamne souvent un hook ou une créa, pas l'angle : l'étude ne marque MORT que l'angle que le diagnostic d'ecom-ads déclare mort en tant qu'angle (plusieurs créas, plusieurs hooks). Sinon : *créa coupée le <date>, angle non jugé* (HYPOTHÈSE d'expert).
- Un angle GAGNANT passe devant tout angle FONDÉ dans le classement FROID ; les nouvelles propositions servent à l'itérer ou à le doubler, pas à le remplacer.

## 4. Décisions du propriétaire (toutes, pas seulement avatar et hooks)
Règle de décision : une décision écrite du propriétaire prime sur la règle du skill (règle commune 3) ; l'étude qui la contredit envoie la page et les pubs dans le mauvais sens.
- Lire EN ENTIER DECISIONS.md, retours.md et STATE.md du projet et de la boutique. En mise à jour : au moins tout ce qui est daté depuis l'ancienne étude, et la ligne la plus récente de chaque sujet.
- Section 0 : tableau *décisions lues* : `date | décision (en italique) | sections de l'étude touchées | effet`. Aucune décision touchée : *aucune décision ne change l'étude*, écrit.
- Ce qu'une décision change le plus souvent :
  - ce qu'on affirme (ex. ne rien affirmer sur une performance, retirer une question de FAQ) : réponses de la section 5, preuves, angles et hooks de la section 12. Une réponse contraire est retirée ; la ligne dit *retiré : décision du <date>* ;
  - le marché ou la cible (pays, public) : sections 0, 2 et 7 ;
  - les visuels (photos générées, photos d'illustration) : signal de viabilité en section 0 et preuve de conformité visuelle du BLOQUANT ;
  - l'offre et les délais : sections 13 et 15, toujours lus dans OFFRE.md.
- Une décision qui heurte un interdit ou une règle légale ne s'applique pas : son coût s'écrit en section 0 et elle est soumise au propriétaire.
- **Avatar et hooks** (mots « avatar », « hook » ; la plus récente fait foi, citée avec sa date) :
  - s'il les écrit lui-même : pas d'avatar rédigé ni de hook ; la section 2 devient « Matière pour l'avatar » (mêmes rubriques en tableau de verbatims comptés) et la section 12 donne les angles sans hook ;
  - s'il permet de proposer, ou sans consigne : avatar, angles, image 0 et hooks sortent comme des PROPOSITIONS, le propriétaire tranche.
- Erreur vue (cas de test du 28/11/2026) : ne chercher que les mots « avatar » et « hook », et garder en section 5 une réponse sur la chaleur que le propriétaire avait retirée la veille.

## 5. Page de vente actuelle (la sienne ou celle du concurrent n°1)
- La lire et noter en 10 lignes sa promesse, son offre, ses preuves, ce qu'elle ne dit pas. Page pas encore en ligne : lire l'aperçu du thème s'il est accessible, sinon les derniers textes validés et DECISIONS.md, en disant lesquels et leur date.
- Si c'est la sienne : la comparer aux décisions du propriétaire (DECISIONS.md, OFFRE.md) et lister chaque contradiction (garantie, date, prix, badge). L'agent la signale au propriétaire et à l'agent de la boutique ; il ne modifie rien.

## 6. Viabilité
- Chercher une décision datée sur ce produit (decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business), DECISIONS.md, FICHE-PRODUIT) ; sans elle, le dire en tête.
- Pendant la collecte, écrire en tête tout signal qui peut tuer l'affaire : visage réel, personnage ou marque imprimés sans droit ; conformité (catégorie réglementée, GPSR : `expert-ecom/references/legal-vente-fr.md`) ; défaut qualité répété ; saturation ; dépendance à un seul fournisseur ; produit générique identique chez le leader (son gap n'est alors corrigeable qu'en changeant de fournisseur ou de modèle, `collecte.md` § 1) ; visuels de la page tous générés (aucune photo du produit réel : un défaut de conformité visuelle ne peut alors pas être levé).
- **Catégories réglementées** (signal de viabilité, jamais un angle) :
  - cosmétique vendu dans l'UE (crème, soin, maquillage, autobronzant) : une personne responsable établie dans l'UE, désignée par écrit quand le fabricant est hors UE (règlement (CE) n° 1223/2009, art. 4) ; une évaluation de la sécurité et un rapport avant la mise sur le marché (art. 10) ; un dossier d'information gardé 10 ans (art. 11) ; une notification électronique avant la mise sur le marché (art. 13) ; aucune allégation d'une fonction que le produit n'a pas (art. 20).
    - VÉRIFIÉ : EUR-Lex, texte du règlement lu le 28/11/2026 (version consolidée non relue), revérifier le 2027-05-28.
    - Un vendeur qui revend sous sa marque devient lui-même personne responsable (art. 4).
    - « Des certificats du fournisseur suffisent » est faux : la ligne de tête écrit ces obligations et qui les remplit.
  - Complément alimentaire, santé, minceur : une allégation nutritionnelle ou de santé n'est permise que si l'UE l'a autorisée, et promettre combien de kilos on perd ou en combien de temps est exclu (règlement (CE) n° 1924/2006, art. 12 : ESTIMÉ, texte non ouvert ici) ; un effet thérapeutique revendiqué fait du produit un dispositif médical ou un médicament : hors périmètre sans avis expert. Comptes publicitaires bloqués plus souvent sur ces niches (ESTIMÉ, avis de praticiens) : on ne contourne jamais un blocage.
  - Dans les avis, une scène de santé (« ça soigne », « j'ai perdu ») se code et se compte ; elle ne devient jamais un angle ni une réponse d'objection.
- L'étude ne calcule pas la marge : ecom-offre et decision-business.

## 7. Marché hors de France
Règle : un pays = une étude, collectée dans sa langue ; les chiffres d'`objections-confiance-fr.md` ne valent jamais hors de France ; on ne traduit jamais une étude française.
- Fichiers prêts : `objections-confiance-gb.md` (Royaume-Uni), `objections-confiance-de.md` (Allemagne, Autriche), `objections-confiance-us.md` (États-Unis). Autre pays : produire `references/objections-confiance-<pays>.md` (ex. `-se`, `-no`, `-fi`) sur le gabarit de `sources-avis-par-pays.md` § 5 ; en EXPRESS, si le temps manque, 5 lignes datées en section 0 (paiement, délai, retours, identité du vendeur, taxes à l'arrivée), étiquetées, et le fichier pays proposé pour la prochaine étude.
- Deux pays, une langue (Allemagne et Autriche, France et Belgique francophone, États-Unis et Canada anglophone) : UNE étude tant que les avis viennent des mêmes sources ; le second pays en une ligne HYPOTHÈSE en section 0 (« mêmes objections présumées, à confirmer par 10 avis du pays »). Deux études dès que sources, prix ou objections divergent, ou qu'une loi du pays change la réponse (retours, paiement, mentions).
- À chercher et dater pays par pays (noms de départ, ESTIMÉ tant que la page n'est pas ouverte) :
  - moyens de paiement qui rassurent : paiement fractionné (Klarna), paiement mobile national (Swish en Suède, Vipps MobilePay en Norvège et en Finlande) ;
  - plateformes d'avis et de comparaison de prix où l'acheteur vérifie (Trustpilot ; Prisjakt, PriceRunner) ;
  - délai de livraison accepté et attente sur les retours ; langue de la page et du SAV ; droits et TVA du pays (expert-ecom, `marche-pays.md`).
- Repères de départ d'un praticien pour d'autres pays (ESTIMÉ, annoncés par une formation, 2025-2026 ; ce sont des pistes à vérifier, jamais des faits du fichier pays) :
  - Allemagne : PayPal et paiement sur facture attendus, retours gratuits attendus, ton sérieux. Le chiffre de la formation (« plus de 70 % des achats par PayPal ») ne se retrouve pas : l'étude EHI donne PayPal à 28,5 % et la facture à 25,8 % du chiffre d'affaires en ligne de 2024 (VÉRIFIÉ (source secondaire : mobiflip.de, étude EHI « Online-Payment 2025 », lue le 28/11/2026)). On écrit le chiffre vérifié, jamais celui de la formation.
  - Pays-Bas : iDEAL ; Belgique : Bancontact ; Finlande : Paytrail et paiement fractionné ; République tchèque et Italie : paiement à la livraison encore utilisé (avec des refus à la livraison en Italie) ; Espagne : prix et panier plus sensibles ; Royaume-Uni : douane et TVA séparées de l'UE ; États-Unis : garantie longue attendue, rétrofacturations fréquentes.
  - Coût de la pub par pays (repère d'un praticien, 2025, ESTIMÉ) : Espagne et Italie moins chères que la France ; petits marchés (République tchèque, Finlande) très peu chers mais vite plafonnés ; Allemagne, Royaume-Uni et États-Unis plus chers, paniers plus hauts. Ce repère sert le choix du pays (expert-ecom), pas l'étude.
  - Pub en anglais diffusée dans plusieurs pays (pratique citée par un praticien, ESTIMÉ) : l'étude se fait alors sur des avis en anglais des pays visés, pays écrit dans chaque source ; jamais une étude française traduite.
  - Proximité culturelle (France, Espagne, Italie) : un angle qui gagne dans un pays est une hypothèse d'ORDRE de test dans le pays voisin, jamais une preuve ; l'étude du pays reste due (EXPRESS permis), dans sa langue.
  - Le choix du pays lui-même n'est pas fait ici : il passe par expert-ecom (`marche-pays.md`) et la décision écrite du propriétaire.
- La décision du marché reste une décision écrite du propriétaire (`marche-pays.md` § 4) : au 28/11/2026, dernier écrit = France ; la Suède, la Norvège ou la Finlande sont une piste dite par le propriétaire (retours.md), pas une décision.

## 8. Quand refaire l'étude (nouvelle étude datée, l'ancienne gardée)
Déclencheurs, le premier atteint suffit : 10 réponses au formulaire après achat ; 30 avis propres à la boutique ; nouveau pays ; angle principal déclaré usé par ecom-ads ; 60 jours depuis la dernière étude (seuil du skill, non validé sur ventes).
Entre deux études : une objection classe C qui revient sous NOS pubs (même famille, 3 commentaires ou plus : seuil du skill, non validé sur ventes) va dans la section 5 de l'étude en cours, marquée *ajout du <date>*, et est proposée à ecom-ads comme vidéo de réponse au commentaire (type 32 de `ecom-ads/references/hooks.md`).
**Journal des ajouts** (annexe de l'étude en cours, après le codage ; idée d'un praticien : le document de cible n'est jamais fini, ESTIMÉ) :
- Ce qui y entre, au fil de l'eau : nouveaux avis (positifs et négatifs), messages SAV, réponses au formulaire et au sondage, nouvelles objections ou frustrations sous nos pubs. Chaque entrée : date, source, id dans un fichier d'avis daté (`avis-bruts-AAAA-MM-JJ.md` nouveau, jamais un ancien réécrit), catégorie, une ligne de ce que ça change ou *rien*. Aucun verbatim entre « » dans le journal : le texte reste dans son fichier d'avis, l'id suffit (les deux scripts ne lisent que le fichier d'avis de l'étude, et `compter.py` prendrait une ligne de tableau avec un verbatim pour une ligne du codage).
- Ce qui n'y entre pas : un compte. Les `n/N` des sections ne bougent qu'à la nouvelle étude (recompte par `compter.py`) ; le journal dit seulement *à recompter*.
- Qui le lit : ecom-ads avant chaque nouveau lot de créas, ecom-page-produit avant une retouche de page ; l'agent qui ajoute une entrée l'annonce à l'agent concerné.
- Seuils : quand le journal atteint un déclencheur ci-dessus (10 réponses au formulaire, 30 avis propres...), on refait l'étude et le journal y est versé.

## 9. Contenu de la section 0 (« En tête »), dans cet ordre
1. Produit, marché, version du skill (`ecom-etude-cible 0.17.0`) et version des scripts (`--version`), mode et sa raison ; mise à jour : de quel fichier, correspondance des anciens numéros, tableau des écarts (§ 2 bis).
2. Fichier d'avis compté (nom exact) et N, avis affichés par site (nombre, note, date, *négatifs tous collectés : oui/non*), sources et dates, statut de la base (*BASE SUFFISANTE* ou *BASE FAIBLE*, `codage.md` § 1), biais.
3. Tableau *décisions lues* (§ 4) ; consigne sur avatar et hooks ; dernier DIAGNOSTIC-PUBS (§ 3) ; concurrent n°1 daté (`analyse-concurrents.md` § 1).
4. Groupes du BLOQUANT écrits AVANT le codage (mesure, règle d'entrée), puis la ligne de trois chiffres de chaque groupe et son verdict (`codage.md` § 3 et § 3 bis), la mesure exacte et qui la fait.
5. Écart de nom du produit (section 6), viabilité (§ 6), page actuelle en 10 lignes et ses contradictions (§ 5), fenêtre datée et coût d'un blocage, relecture demandée (§ 0), gestes attendus du propriétaire.
