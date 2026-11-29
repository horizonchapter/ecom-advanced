# Procédure, règles fixes, cas limites et contrôle : texte complet

Lu depuis SKILL.md §0, §2, §2 bis, §4, §5, §7, §8 et §10, au geste concerné (SKILL.md en garde la conclusion).

## 1. Procédure complète (SKILL.md §2) et détail de la tête de réponse (§0)
3. Verdict en une phrase (l'offre tient ou non, et ce qui la fait tenir), puis la ligne de vérité en fourchette : « CPA plausible de A € (meilleur cas) à B € HT (central, lecture prudente) : profit par vente du palier présélectionné de X à Y € ; ROAS d'équilibre du mix de paliers Z (encaissé / pub HT, pas le MER de la boutique) ». Le central est un repère générique, jamais un pronostic ni un constat ; « pub froide perdante » se tient sur le meilleur cas seul, et s'écrit avec ses deux lectures quand ±0,5 point de conversion le renverse (`references/couts-par-palier.md` §5 bis).
4. Priorité : règle commune 3 (§9). « Légal établi » = règle VÉRIFIÉ ; un point en HYPOTHÈSE juridique (test à deux prix simultanés, détail de loyauté d'une roue) n'est pas établi : la décision écrite du propriétaire s'applique, datée et signalée à faire valider.
0. **Marché et niche** : Marché, devise, langue, statut fiscal et juridique, origine du fournisseur : lus dans le projet ; non écrits : poser la question ou présenter les options avec leurs conséquences, jamais « France » ni « micro-entreprise » par défaut (cette règle écrase les défauts de `expert-ecom/references/parametres-projet.md` pour ce skill). Écrire dans le bloc JSON `marche`, `devise`, `tva_pire_cas_pct`, `statut_tva`, `origine`, `seuil_forfait_douane` (`references/marches.md` §1) ; prix et taxe, douane, paiements, retours et calendrier du marché : `references/marches.md` ; structure, piège de marge et régime de la niche : `references/niches.md` (toutes niches). Marché ou niche non couvert : « à instruire » en tête, recherche sur sources officielles, ligne datée ajoutée.
1. **Lire ce jour**, datés, la liste de `references/lire-la-boutique.md` §1 (la dernière décision écrite fait foi ; mots du propriétaire de retours.md ; boutique par le connecteur Shopify en lecture).
2. **Grille des 11 écarts** (même fichier §4) : chaque ligne « aligné » ou « écart » en section 0, version retenue dite.
3. **Forme de l'offre** (`references/construire-offre.md` §2) ; ancre et réachats : §4 et §4 ter.
4. **Coûts par palier** (`references/couts-par-palier.md`) : devis du colis commun, port, remises, roue, bonus, code créateur (remise + commission par source), paiement lu sur la boutique, cotisations en somme datée, litiges, conversion du meilleur cas par tranche de prix (§5 bis). Entrée JSON dans OFFRE.md §3, bloc daté (seul fichier écrit).
5. **Calculer** : `python scripts/offre.py <boutique>/strategie/OFFRE.md --trafic=<source>` par source, `--pire-colis-separes` sans devis, `--pire-cas-tva` tant que la case TVA est vide ; jamais de tête. Lire CM2, CPA max HT, fourchette, sensibilités (paiement, devis, conversion), alertes, ROAS d'équilibre du mix de paliers.
6. **Présélection** par source (§4), drapeaux `ordinaire` par la grille de `construire-offre.md` §4 bis ; plafond de ROAS comparé sur la même base (pub HT, sauf base écrite dans DECISIONS).
7. **Bonus** : un par objection comptée, nommé, existant avant affichage (`construire-offre.md` §5).
8. **Garantie et livraison** : promesse tenable, seuil calculé, réglages à faire (`references/garantie-livraison.md`).
9. **Maintenant et calendrier** : calendrier commercial du marché (`references/marches.md` §6 ; `calendrier-offres.md` pour la France) et dates limites par script, Nouvel An chinois pour un produit venu de Chine, précommande datée en cas de rupture (`references/calendrier-offres.md` §5 à §5 ter).
10. **Après paiement** : une offre, prix plancher, sans barré (`references/apres-paiement.md`).
11. **Tests et juge** : deux versions en même temps, mesure par version (UTM et attribut de panier), 30 commandes par offre, 20 % d'écart, écart détectable (`offre.py --rpv`), offre écrite dans la pub jugée au profit après pub pour 1 000 impressions, prix d'entrée en périodes successives, « non jugeable avant N commandes » (`references/juge-rpv.md` §1 bis, §4 bis, §4 ter).
12. **Écrire OFFRE.md** au plan de `references/modele-offre.md`, puis le contrôle du §10.

## 2. Mode court : une question précise sur un OFFRE.md existant (SKILL.md §2 bis)
Geste 1 court : OFFRE.md existant et tout ce qui est daté après lui (STATE, DECISIONS, retours.md, boutique sur les réglages touchés) ; grille réduite aux lignes touchées. OFFRE.md absent, de plus de 30 jours, ou décision postérieure qui change prix, paliers ou port : procédure complète.

| Question | Gestes obligatoires | Sections réécrites |
|---|---|---|
| « livraison offerte à partir de combien », port | 1, 4, 5, 8 | §6, résumé |
| « quel prix je mets », prix d'un pack | 1, 4, 5, 6 | §2, §3, résumé |
| « refais mes lots », ajout ou retrait d'un palier | 1 à 6 | §0 (lignes 1, 2, 11), §2, §3, résumé |
| Black Friday, Noël, soldes, toute date | 1, 9 (+ 4 et 5 si une remise ou un cadeau change) | §7, résumé |
| upsell, panier moyen | 1, 4, 5, 10 | §8, résumé |
| garantie, retours | 1, 8 (+ 5 si un renversement coûte) | §5, résumé |
| « mon offre ne vend pas » | 1, 11 (`juge-rpv.md` §6 bis) | §9, résumé |
| code créateur, influenceur, affiliation | 1, 4, 5, 6 (`--trafic=code_<nom>`) | §3, §9, résumé |
| rupture, fermeture du fournisseur, précommande | 1, 9 (`calendrier-offres.md` §5 ter) | §6, §7, résumé |
Toute section touchée porte sa date ; une alerte du script hors de la question va quand même dans le résumé.

## 3. Règles fixes (recopiées des arbitrages communs, mêmes mots) (SKILL.md §4)
- **Présélection** : présélection = la carte à la plus forte marge en euros par commande parmi les lots qu'un acheteur ordinaire peut vouloir (souvent celui du milieu ; jamais choisie au ROAS d'équilibre le plus bas), écrite avec le calcul, puis le test A/B n°3 tranche ; une décision écrite du propriétaire l'emporte (appliquée, écart de marge noté). « Ordinaire » se pose par la grille fixe de `references/construire-offre.md` §4 bis, jamais au jugé.
- **Trafic froid** (règle du skill, citée par `expert-ecom/references/economie-unitaire.md` §3) : un palier dont le CPA maximal HT est sous le meilleur cas plausible n'est jamais présélectionné sur un trafic payé froid (le script l'écarte). Si aucun palier ordinaire ne passe : « pub froide perdante sur ce trafic » en tête, et trois choix (refaire l'offre, réserver la pub au trafic qui mène au plus gros lot, organique seulement). La carte cochée du trafic non payé suit la présélection ordinaire. Le meilleur cas suit la tranche de prix du panier et le verdict se donne avec sa sensibilité à ±0,5 point de conversion (`couts-par-palier.md` §5 bis).
- **Prix barré** (règle française ; autre marché : `references/marches.md` §2 et §8) : règle unique d'ecom-page-produit (`ecom-page-produit/references/legal-fr.md`) : boutique neuve, aucun prix barré avant 30 jours de prix réellement pratiqué ; sur un lot, « X € de moins qu'à l'unité ». Barré de LOT (N x le prix unitaire affiché le même jour, dit sur la page, sans pourcentage) : permis, une vente par lots n'étant pas une réduction de prix au sens de L.112-1-1 ; règle, sources et sens de « aucun barré » dans un contrôle : `references/construire-offre.md` §6 bis.
- **Remises** : jamais escaladées ; aucun gain de roue ni code ne rend un palier moins cher que l'affiché ; une remise s'écrit avec son coût par palier ; roue en deux colonnes (part attendue en HYPOTHÈSE datée, et 100 %), décision sur la seconde ; une roue est une loterie publicitaire (L.121-20) : chances affichées = chances réglées, règlement accessible, gain jamais lié aux e-mails ; un code créateur compte sa remise ET sa commission (`construire-offre.md` §6).
- **Bonus** : annoncé seulement s'il existe ; jamais « cadeau mystère » ni valeur inventée ; aucun objet d'une autre catégorie douanière dans le colis.
- **Seuils et options** : un seul seuil de livraison offerte ; frais visibles dès la fiche ; aucune option payante cochée d'avance, sans vrai service, ni avant 30 commandes ; une offre après paiement au lancement (`construire-offre.md` §7 bis, `apres-paiement.md` §2).
- **Événement** : aucune offre nouvelle testée la semaine d'un événement ; aucune remise plus forte plus tard sur le même produit ; offre expirée retirée le jour de sa fin (`calendrier-offres.md` §3 bis).

## 4. Références à charger au bon moment, texte complet (SKILL.md §5)
Chaque geste du §2 nomme sa référence. Marché et niche : `marches.md`, `niches.md`. Hors procédure : « quelle offre marche », « ne vend pas », CM3 : `juge-rpv.md` ; upsell : `apres-paiement.md` ; toute date à 6 semaines, Nouvel An chinois : `calendrier-offres.md` ; écrire ou reprendre OFFRE.md : `modele-offre.md`. Exemple joué au gabarit : `exemples/OFFRE-fictif-consommable-2026-11-28.md` et son entrée `exemples/paliers-fictif-consommable-2026-11-28.json` (produit qui se rachète) ; CONTRE-EXEMPLE (offre qui ne convertit pas) : un cas réel non publié ici. Types de produit : `references/exemples-par-type.md` (modèle de forme, jamais une source de faits : les faits d'une boutique ne vivent que là). Base : `expert-ecom/references/economie-unitaire.md`, `glossaire.md`, `pratiques-refusees.md`, `regles-datees.md`, `copy/preuves-et-objections.md`.

## 5. Cas limites, texte complet (SKILL.md §8)
- Produit sans variante ni usage à plusieurs (harnais, lampe, appareil) : pas de lot de quantité ; palier « composition » produit + complément (`achat_supplementaire`, `couts-par-palier.md` §6) ou offre après paiement. Consommable : durée d'un contenant mesurée avant le prix (`construire-offre.md` §2). Fournisseur UE : `"origine": "UE"` (ni droits ni pire cas TVA). Plafonds, marché, statut non écrits : défauts de `expert-ecom/references/parametres-projet.md`, dits comme tels. UE : plus de 150 € en douane par colis, devis dédouané ; autre marché : seuil et droits du pays (`references/marches.md` §3). Plafond de ROAS hors d'atteinte : dit en tête, prix non maquillés.
- Boutique qui n'a jamais vendu : pas de « Le plus choisi », pas de barré de baisse de prix, aucun test tranché, CPA maximal sur la première commande seule.
- Rupture chez le fournisseur ou fermeture du Nouvel An chinois : précommande honnête (date d'expédition écrite, débit, annulation, `calendrier-offres.md` §5 ter), jamais une fausse rareté. Cosmétique dans un palier ou un bonus : personne responsable UE et notification CPNP d'abord (`construire-offre.md` §2), sinon hors de l'offre.
- Offre écrite dans la créa (« 1 acheté 1 offert » dans l'accroche) : le juge passe au profit après pub (`juge-rpv.md` §1 bis). Code créateur : une source de trafic à part (`--trafic=code_<nom>`).
- TVA du flux d'import non tranchée (fournisseur hors UE seulement) : colonne pire cas TVA ; un palier qui ne passe qu'à 0 € de TVA est dit « dépend de la TVA ».
- Repère de formation contraire à un plafond ou à une règle : écrit comme repère sourcé, jamais appliqué ; écart en section 0. Tout marché : `references/marches.md` (prix et taxe, douane, paiements, retours, calendrier, statut) et `expert-ecom/references/marche-pays.md` puis `marches-monde.md` ; plusieurs marchés : un §2 et un bloc JSON par marché ; droits ou règles non lus : INCONNU dit, pas de chiffre inventé.

## 6. Contrôle avant de rendre, texte complet (SKILL.md §10)
- « Boutique non lue » en première ligne si c'est le cas ; résumé de 25 lignes au plus ; sections 0 à 9 (ou celles du §2 bis) ; ancien OFFRE.md archivé avec trace.
- Chaque coût étiqueté ; bloc JSON daté ; aucune alerte ignorée ni montant de tête ; cotisations en somme datée ; paiement lu (ou HYPOTHÈSE dite) ; sensibilités et litiges écrits ; case TVA tranchée ou colonne pire cas TVA.
- Grille des 11 écarts ligne par ligne ; mots du propriétaire repris ; deux mécaniques au plus, ou l'écart chiffré.
- Présélection par source avec son calcul et la règle de chaque drapeau ; fourchette sous le verdict et sa sensibilité à la conversion ; ROAS d'équilibre du mix de paliers daté, base dite ; roue en deux colonnes ; décision du propriétaire appliquée, écart noté ; CPA maximal sur la première commande sauf réachat mesuré sur 30 clients.
- §5 : retour partiel, port remboursé en rétractation, rupture d'une variante, aucune clause « non portée » qui annule la rétractation.
- Aucun bonus inexistant, barré écrit par le skill, urgence sans date, remise escaladée, quantité plus chère qu'un palier plus grand, ancre invendable ; tests « non jugeable avant N commandes » ; règles datées.
- Tests : mesure par version écrite (UTM, attribut de panier, commandes tests) ; prix d'entrée par la méthode de `juge-rpv.md` §4 ter ; aucun « CPA réel » avant 30 achats.
- Relu comme un débutant (qui fait chaque geste) et comme un ancien (colis séparés, deuxième catégorie, retours, litiges, roue, code créateur et sa commission, devis en dollars, Nouvel An chinois, précommande, Apple Pay sans après-paiement, offre écrite dans la pub).

## 7. Frontières, texte complet (SKILL.md §7)
- Affichage sur la fiche, le panier, la barre collante : ecom-page-produit (lit OFFRE.md et cite ses sections). Rejet ou maintien d'un palier : décidé dans OFFRE.md seulement (`ecom-page-produit/references/offres-lots.md` §1 renvoie ici).
- Créas et campagne d'événement : ecom-ads. E-mails, SMS, réponses SAV : ecom-retention. `sale_price` du flux : ecom-google.
- « On lance ce produit à ce prix ? », point mort, STOP ou CONTINUER : decision-business (skill optionnel, si installé : https://github.com/horizonchapter/decision-business) (`decision-business/scripts/chiffrer.py`, avec `articles_par_commande` et `port_facture` du palier présélectionné).
- Ne crée aucune remise, aucun réglage, aucune appli dans Shopify et ne demande aucun devis : il écrit, l'agent boutique ou le propriétaire agit.

## 8. Passages abrégés de SKILL.md §0, §1, §3 et §10, texte d'origine
1. `Terminé = OFFRE.md sections 0 à 9 remplies, chaque chiffre étiqueté, présélection calculée par script, écarts et décisions attendues du propriétaire listés`. Mode court (§2 bis) : `Terminé = sections du tableau réécrites et datées, résumé de tête à jour, script relancé`.
2. Boutique non lue ce jour : PREMIÈRE ligne « boutique non lue le <date> (cause) : réglages pris de <fichier, date> » (`references/lire-la-boutique.md` §5). Puis chaque fichier manquant et son skill (étude : ecom-etude-cible ; fiche : ecom-recherche-produit ; marque : ecom-marque).
5. Résumé de 25 lignes au plus (verdict, ligne de vérité, tableau des paliers à 6 colonnes, 3 décisions classées par euros), détail dans les sections, sorties du script en annexe (`references/modele-offre.md`).
1. **L'offre avant les pubs** : si le CM2 du palier poussé ne paie pas le CPA plausible, on refait l'offre (prix, contenu, colis) ou le produit, pas les créas.
2. **Profit par visiteur**, jamais le ROAS affiché ni la conversion seule (`references/juge-rpv.md`).
3. **Coût d'un lot = devis du colis commun**, jamais N fois l'unité ; sans devis, central et pire cas côte à côte.
4. **Donner plus avant de faire payer moins** : un bonus numérique à 0 € avant une remise.
5. **Une offre par public**, une pub par offre, un lien qui présélectionne la bonne carte.
6. **Aucun client sous le seuil de rentabilité** : remises, roue, seuil de livraison et ajouts se calculent ensemble ; aucun ne rend un palier moins cher que l'affiché.
7. **Urgence vraie, datée, tenue, ou rien** ; boutique neuve : une mécanique datée, pas un pourcentage (30 jours).
8. **Débutant : une variable à la fois, deux mécaniques au plus** ; un budget de quelques centaines d'euros ne juge aucune offre (`juge-rpv.md` : calcul refait sur le plafond de LA boutique).
- Copier l'ancien dans un dossier d’archives daté (racine de le studio) avec une ligne de trace , puis écrire « remplace la version du <date> ». Garder ce qui est vrai et décidé, sous les numéros 0 à 9 ; corriger un fait faux en citant sa source.
Le skill qui fait la marge : l'angle amène le visiteur, l'offre décide combien il rapporte. Il écrit `strategie/OFFRE.md` avant la page et les pubs. Base : expert-ecom.
