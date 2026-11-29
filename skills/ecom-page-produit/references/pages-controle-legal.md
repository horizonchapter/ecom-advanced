# Pages de la boutique, critères, légal du marché, contrôle (détail des §3 bis, §4, §5, §6)

Lu depuis SKILL.md §3 bis, §4, §5 et §6, avant de relire une page de la boutique, de charger le légal d'un marché ou de noter une page.

## §8 Frontières
- Offre, prix, lots, garantie, livraison, après paiement : ecom-offre. E-mails, SMS, demande d'avis, SAV, litiges : ecom-retention. Nom, ton : ecom-marque. Étude : ecom-etude-cible. Produit : ecom-recherche-produit.
- Pubs et budget de test : ecom-ads. Flux : ecom-google. Légal de la vente : `expert-ecom/references/legal-vente-fr.md`. Textes longs : skill optionnel copywriting-kit, si installé. Mise en ligne : publication-sure (skill optionnel, si installé : https://github.com/horizonchapter/publication-sure). Lancer : decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business).
- **Mise en page et style visuel : design-horizon (skill optionnel, si installé : https://github.com/horizonchapter/design-horizon)**, après les textes et le budget du premier écran ; ce skill garde l'ordre des blocs, les textes, les hauteurs et la grille. Jamais : installer, payer, publier.

## §3 bis Pages de la boutique
- Modèle décidé d'abord (produit vedette ou niche), montage dans l'ordre de son §2 ; aucune pub vers l'accueil ; mentions avec « EI », CGV, retours, livraison, confidentialité, rétractation en deux étapes.
- Pages existantes relues texte en main (son §4 et `references/legal-fr.md`), jamais « OK » sans relecture ; pages absentes toutes rédigées ; encadré D211-2 recopié depuis la source officielle.
- Applis et vitesse : `references/applis-vitesse.md` (natif d'abord, une appli = un gain mesuré, achat = le propriétaire) ; compte de paiement et litiges : `references/confiance-et-paiement.md` §9.

## §4 Critères mesurables
- Premier écran aux niveaux du §1, en px, à 390 x 664 et dans le navigateur intégré, deux lots ; environ 80 mots au plus (ESTIMÉ) ; 16 px, prix et conditions 14 px, étiquettes 13 px ; AA ; bouton 48 px.
- Test des 3 secondes humain (quoi, combien pour UN, retour, ce qu'on reçoit, quand) : 3 personnes hors projet, 2 sur 3 justes ; tests simulés hors note tant qu'ils ne sont pas calibrés.
- Contradictions : lieu, délai, coût, retour, unité, nombres d'avis et de clients lus côte à côte sur la fiche ET les pages de la boutique ; une action principale par écran.
- Vitesse : labo, pas plus de 10 % de recul contre la copie de base du thème (HYPOTHÈSE de méthode) ; seuils web.dev sur le terrain seulement.

## §5 Légal du marché et interdits
- Charger le légal du marché LU dans le projet : France `references/legal-fr.md` ; autre pays : `references/marches.md` et `expert-ecom/references/legal-vente-fr.md` §8, mots à risque `expert-ecom/references/copy/mots-en-us.md`, `mots-en-gb.md` ou `mots-autres-langues.md` ; avant un prix barré, un avis, une garantie, un délai, une urgence, un paiement fractionné, une mention légale, un jeu, une personne connue, une allégation, un comparatif.
- Jamais : faux avis, avis importés ou triés, faux stock, faux chrono, minuteur de panier, « X personnes regardent », chiffre de clients sans preuve, célébrité sans contrat.
- Jamais : faux médecin, faux auteur, faux média, fausse date de mise à jour, faux logo de presse, promesse de santé ou de minceur, avant/après truqué, comparaison avec un autre usage.
- Jamais : rareté mise en scène, prix barré jamais pratiqué, option payante cochée, délai non validé, étapes du colis masquées, « aucun frais de douane » sans preuve, image générée qui trompe.
- Jamais : « garantie » pour le seul droit légal (France : L.121-4 10°, VÉRIFIÉ ; ailleurs : garantie écrite avec ses conditions, Magnuson-Moss aux États-Unis, garanties légales non excluables au Royaume-Uni, en Australie et en Nouvelle-Zélande), texte par défaut du thème. Raisons : `expert-ecom/references/pratiques-refusees.md` ; blocages : tête de `references/grille-100.md`.

## §6 Contrôle
- Maquette HTML : points perdus et `[À COMPLÉTER]`, jamais de note ; aperçu : note en % des points applicables, sous 85 % « lancement test » au mieux ; sans capture : plafond seulement (`references/grille-100.md`).
- Captures avant et après (390 x 664, navigateur intégré, page entière, 1440 px) lues comme des images ; puis essai du propriétaire sur téléphone depuis l'aperçu de la pub (`references/premier-ecran.md`).
- Dès environ 100 visites réelles, les enregistrements de session priment sur tout test simulé (`references/diagnostic.md` §1 et §4). État au 28/11/2026 : méthode rejouée sur maquettes et une mesure réelle de premier écran ; seuils non calibrés, chaque écart du premier usage est signalé au skill.
- Tests A/B classés (image 1, titre, carte présélectionnée, puis n°4), jugés au profit par visiteur, volume calculé avant ; natif seulement dès le forfait Grow (`references/diagnostic.md` §5).

## §7 Quelle demande, quels fichiers (ancienne table)
Socle de toute demande qui écrit ou note une page : `legal-fr.md` et la tête de `grille-100.md` (13 blocages). Puis 3 fichiers au plus ; une section citée se lit seule, en plus.
| Demande | En plus du socle |
|---|---|
| Fiche neuve ou refaite ; textes, description | `premier-ecran.md`, `offres-lots.md`, `types-produits.md` (`peu-de-texte.md` pour les textes) |
| Mesurer ou monter le premier écran | `premier-ecran.md`, `mise-en-oeuvre-shopify.md` |
| Page qui ne vend pas, audit | `diagnostic.md`, `grille-100.md` entière, `premier-ecran.md` |
| Pages de la boutique, légales, CGV ; PRÉPARATION | `structure-boutique.md`, `confiance-et-paiement.md`, `arbitrage-et-preparation.md` |
| Réassurance, avis, panier, paiement, cadeau ; lots, Noël | `confiance-et-paiement.md`, `offres-lots.md`, `mise-en-oeuvre-shopify.md` |
| Landing page, page éducative, listicle, advertorial, collection | `pages-dediees.md`, `peu-de-texte.md`, `exemples-pages.md` |
| Thème, applis, lenteur ; photos, shot list, nouveau type | `applis-vitesse.md` ou `shot-list.md`, `types-produits.md`, `exemples-pages.md` |
Tous dans `references/`. Contre-exemples (ce qui ne convertit pas et pourquoi ; jamais un modèle ni une source ; ouverts seulement pour la boutique d'exemple elle-même ou un diagnostic, jamais pour écrire la page d'un autre produit).

## Sortie
- PRÉPARATION : format court d'abord (`references/arbitrage-et-preparation.md` §2 bis), le détail en annexes. Sinon, en tête : niveau visé et conditions restantes, fichiers lus et leurs dates, écarts datés.
- Puis : texte de chaque bloc prêt à coller ; 3 promesses et 3 titres ; ligne de présélection d'OFFRE.md §3 ; shot list (dans `strategie/`) ; plan des pages ; positions du premier écran en px.
- Puis : note sur 100 avec points perdus et N/A ; contrôle des pages ; tests faits et non faits ; `[À COMPLÉTER]` restants ; tests A/B planifiés avec leur volume.
- Fin : gestes du propriétaire dans l'ordre, chacun avec son coût (échantillon, médiateur, REP, responsable UE, domaine, paiements, appli, commande test).
