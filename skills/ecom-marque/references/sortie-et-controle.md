# Refusé, sortie, références et contrôle (détail des §5, §7, §8, §10)

Lu depuis SKILL.md §5, §7, §8 et §10, avant de rendre MARQUE.md ou de chercher la bonne référence.

## §5 Refusé, et pourquoi (liste complète)
® avant l'enregistrement ; badge, label ou logo « certifié » non obtenu (à la place : paiements actifs, garantie de OFFRE.md) ; modèle Canva ou logo d'IA déposé en figuratif ; logo d'un tiers sans cession écrite ; nom, police ou couleur calqués sur une marque connue ; origine ou adresse sans réalité ; faux fondateur, histoire ou presse ; domaine « pour l'anonymat » ; abonnés, J'aime ou commentaires achetés, pub « appât à J'aime » ; avis de page masqués par réflexe ; retrait demandé sur un contenu qui n'est pas à soi ; bloc « boutique officielle » sans clone daté ; nom du projet tapé dehors sans accord. Cette liste fait foi pour la marque tant qu'elle n'est pas reportée dans la liste commune d'expert-ecom (README §1) ; le reste (nombre de clients ou d'avis non prouvé, suivi qui masque l'origine du colis, option pré-cochée) y est déjà : `expert-ecom/references/pratiques-refusees.md`.

## Vocabulaire
Vocabulaire : `expert-ecom/references/glossaire.md` §7 (descripteur bancaire) et §8 (marque verbale ou figurative, classe de Nice, antériorité) ; wordmark = logo fait du seul nom écrit ; TSDR = dossier d'une marque à l'USPTO. Un terme nouveau pour le propriétaire est suivi de sa définition courte.

## §7 Sortie (sections de MARQUE.md)
Ligne **Verdict**, puis : 0 En tête (date, mode et sections touchées, fichiers lus, décisions citées, plafond, canal, accords) · 1 Modèle et palier (mesures de la marque dès le palier 2) · 2 Nom de marque et du produit (intention, variantes, oreille, Fournisseur) · 3 Vérification (5 étapes datées, domaine et échéance, veille) · 4 Dépôt (office, classes, coût, aide et sa date limite, quand, accord, échéances) · 5 Logo (déclinaisons, test 32 px daté, droits) · 6 Couleurs et polices · 7 Ton · 8 Descripteur entre guillemets, expéditeurs · 9 Emballage · 10 Identité légale du pays d'immatriculation (EI, Ltd, GmbH, LLC : mentions de `expert-ecom/references/identite-par-pays.md`), responsable produit du marché (UE : opérateur GPSR ; Royaume-Uni : importateur et, pour un cosmétique, personne responsable et SCPN) · 11 Pack (fichier, taille, étiquette, état, par qui ; pseudos réservés, identité côté pub) · 12 Test des 6 écrans · 13 À trancher par le propriétaire.

## §8 Références et script (liste commentée)
- `references/modele-de-boutique.md` : générique ou marque, paliers, niche brandée, sous-nicher, budget de « vraie marque », valeur de revente.
- `references/nom-pas-a-pas.md` : méthode de nom en 9 étapes, 8 procédés, grille sur 20, disponibilité par région, fiche de candidat.
- `references/pack-profil-tailles.md` : bon de commande des fichiers (tailles par plateforme, noms, brief, réception) ; `--pack <marque>` du script.
- `references/identites-par-niche.md` : 12 cartes d'identité fictives (nom, logo, couleurs mesurées, polices, ton) et ce que chacune évite.
- `references/nom-de-marque.md` : trouver et filtrer un nom, variantes, test des 5 personnes.
- `references/verification-depot.md` : disponibilité, protocole des proches, offices, classes, coûts et aides, ® et ™, domaine, clones, squatteurs, mise en demeure.
- `references/logo-couleurs.md` : logo, favicon, déclinaisons, droits d'un logo commandé, couleurs, polices.
- `references/ton-de-marque.md` : ton, tu ou vous, phrases témoins, réponse publique à une plainte.
- `references/pack-lancement.md` : profils, réseaux, Shopify, descripteur, expéditeurs, colis, emballage, EI, GPSR, test des 6 écrans.
- `references/marque-us.md` : vendre ou déposer aux US, marque américaine proche.
- `references/marches.md` : dépôt par région (INPI, EUIPO, UKIPO, USPTO, CIPO, IP Australia, IGE, Golfe, Amérique latine), nom par langue, ton, étiquetage, statut du titulaire. `references/niches.md` : 16 niches (classe, nom, allégations, étiquette).
- `references/types-de-produit.md` : variantes de marque par type de produit, boutiques à étudier, diagnostic « pourquoi ça ne convertit pas », contre-exemple.
- Script : `ecom-marque/scripts/controle_marque.py` depuis la racine du dépôt (`~/.claude/skills/ecom-marque/scripts/` une fois installé) : `--nom`, `--descripteur [--suffixe]`, `--contraste`, `--plafond` (lignes datées, triées, « fait foi »), `--logo <png> [--zone x0,y0,x1,y1] [--sortie dossier]`, `--fichier [--exemple]`, `--pack <marque>` ; `--test` affiche OK.

## §10 Contrôle avant de rendre
- Verdict en tête ; accords demandés ; décisions citées avec leur date ; aucun fait local laissé INCONNU ; aucun fait de référence présenté comme vu ; aucun « tient pour la France » sans l'UE vue ; aucun verrou posé sur « la première pub » seule.
- Chaque coût, délai et règle étiqueté et daté.
- `--fichier <MARQUE.md>` sans erreur : verdict, sections, `<A_REMPLIR`, ®, EI, descripteur, plafond du §0 cité ou INCONNU, test 32 px daté en §5, sections non touchées « non traité » en mode C.
- Date limite d'aide et opérateur responsable UE dits en §13 s'ils sont ouverts.
- Relu comme un débutant (qui fait quoi, où) et comme un ancien (conflit, relevé, paiement, GPSR, coût d'un changement de nom, domaine squatté, preuves d'usage).
