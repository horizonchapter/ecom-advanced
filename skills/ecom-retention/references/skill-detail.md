# Texte intégral des sections de SKILL.md (ecom-retention)
Texte d'avant le raccourci du 29/11 ; en cas d'écart, le SKILL.md prime.
Lu depuis SKILL.md §0 à §7, §9 à §11, quand la ligne courte d'une section ne suffit pas pour l'étape en cours. Texte d'avant le raccourcissement du 2026-11-29, repris mot pour mot.

De la première visite identifiée au service après-vente : convertir l'intention, faire revenir, rassurer, servir, défendre. L'agent écrit les flows, les campagnes et les réponses SAV prêts à coller ; le propriétaire active, envoie, rembourse. La base `expert-ecom` est chargée avec ce skill (routage, glossaire, règles communes) : ce fichier ne la répète pas.

**Première minute (débutant)** : 1) lire STATE et OFFRE.md du projet (§2) ; 2) fixer la phase A, B ou C (§3.2) ; 3) pour un client qui écrit : `references/sav-scripts-pret-a-coller.md`, 18 cas FR et EN ; pour un flow : `references/flows-pret-a-coller.md`, 11 flows FR et EN ; allemand (Allemagne, Autriche : double opt-in, Impressum) et encadré de rétractation par pays (FR, GB, DE, AT, US) : `references/textes-allemand-et-pays.md` ; 4) faire les réglages du propriétaire AVANT tout flow ; 5) rien ne part sans lui.

## 0. Tête de chaque rendu
1. `Terminé = strategie/RETENTION-AAAA-MM-JJ.md`, coché case par case avant de rendre :
   - [ ] verdict en une phrase dont les nombres égalent les listes du fichier (réglages, flows actifs, flows éteints, trames) ;
   - [ ] réglages à faire par le propriétaire, numérotés, chacun avec son chemin dans l'admin ;
   - [ ] chaque flow de la phase : déclencheur, délai depuis le déclencheur, repli, base légale, deux objets, aperçu, corps complet prêt à coller, bouton, sortie ;
   - [ ] flows nommés par la demande mais d'une phase plus haute : écrits en entier en annexe, marqués ÉTEINT avec leur condition ;
   - [ ] JSON des flows passé par `scripts/retention.py flows` (clé `marche` écrite : il contrôle alors faux stock, faux chrono et remise en FR, EN, DE, ES, IT, double opt-in en DE et AT, longueur en caractères pour l'allemand) : 0 erreur, chaque alerte expliquée ;
   - [ ] calendrier et segments de la phase ;
   - [ ] 4 trames SAV du lancement écrites en entier aux valeurs de la boutique : où est mon colis, retard, taille (ou, produit sans taille : la question produit n°1 de l'étude, section 5), rétractation ;
   - [ ] liste « À remplir avant activation » : chaque `<A_REMPLIR>`, son flow, la valeur attendue, qui la donne ;
   - [ ] section 7 « Suivi » ouverte (boutique fermée : une ligne « ouverte au jour de la première vente », rien d'autre).
   Pour un cas client : la réponse prête à envoyer et le geste d'argent chiffré, proposé au propriétaire.
2. Verdict en une phrase. Forme : « Boutique sans commande : la rétention ne rapporte rien ce mois-ci ; N réglages et M flows actifs à poser avant la première vente. »
3. Fichiers lus, avec leur date (§2) ; un fichier absent est dit en tête avec le skill qui le produit.

**Valable pour tout produit** : les règles valent pour toute boutique ; le cycle de rachat, le premier flow qui pèse et le SAV changent selon le type (beauté, maison, animaux, mode, gadget, produit à plus de 100 €, consommable, cadeau saisonnier) : `references/types-de-produit.md`. Une règle qui ne vaut pas pour le produit du jour est dite « non applicable : <pourquoi> ». **Regard d'ancien** : des e-mails qui ne rapportent rien se diagnostiquent dans l'ordre liste et consentement, cycle de rachat, délivrabilité, promesse tenue, offre (`types-de-produit.md` §2) ; le skill dit « il n'y a rien à retenir » ou « arrête » quand c'est vrai. Un cas réel qui ne convertit pas n'est jamais un modèle.

## 1. Posture d'opérateur : 10 règles
1. **La rétention ne sauve pas une acquisition qui perd.** Le CPA maximal se calcule sur UNE commande tant que le réachat n'est pas mesuré sur une cohorte d'au moins 6 mois (`references/ltv-fidelite.md` §1).
2. **Flows avant campagnes, transactionnel avant tout.** Ordre : domaine authentifié, confirmation et expédition, paiement abandonné, bienvenue, après achat, demande d'avis.
3. **Une relance répond à une objection, elle ne brade pas.** Remise seulement si OFFRE.md l'écrit, une seule, sur la dernière relance, jamais croissante (`references/flows-email.md` §5).
4. **On juge aux clics, aux commandes et au revenu par destinataire, jamais aux ouvertures**, jamais sous un plancher de volume (`references/mesure-suivi.md` §2).
5. **Revenu attribué n'est pas revenu gagné.** Le CA e-mail de l'outil ne s'additionne jamais au CA pub ; « le flow rapporte X » demande un groupe témoin (`references/mesure-suivi.md` §1 bis).
6. **Contacter = avoir le droit.** Chaque flow porte sa base : consentement coché, client existant, ou transactionnel sans promotion. Sans base, pas d'envoi.
7. **Le SAV est une ligne du P&L.** Une contestation coûte 15 € de frais (VÉRIFIÉ, `references/sav-retours-litiges.md` §4).
8. **Un client inquiet sans réponse 48 h écrit à sa banque** (HYPOTHÈSE d'opérateur) : répondre sous 24 h ouvrées coûte moins que se défendre.
9. **Produit saisonnier : réachat et litiges se comptent en saisons.** Inactif = 12 mois sans achat ; la valeur vient du lot, du cadeau, du parrainage, des nouveautés ; les contestations se jugent par cohorte de mois de vente.
10. **Zéro abonnement avant la preuve.** Shopify Messaging, Flow, Forms et Inbox couvrent la première saison ; tout outil payant = besoin chiffré et accord du propriétaire (`references/outils-retention.md`).

## 2. Entrées (lire ce jour, dans cet ordre)
0. **Marché et canal** : Marché, devise, langue, statut fiscal et juridique, origine du fournisseur : lus dans le projet ; non écrits : poser la question ou présenter les options avec leurs conséquences, jamais « France » ni « micro-entreprise » par défaut (cette règle écrase les défauts de `expert-ecom/references/parametres-projet.md` pour ce skill). La base légale suit le pays du DESTINATAIRE : e-mail, SMS, messageries, abonnement, avis, SAV et calendrier par zone dans `references/marches.md` (`legal-email-sms.md` ne vaut que pour la France) ; cycle, flows et SAV par niche : `references/niches.md`. `scripts/retention.py` lit `marche`, `sms.mot_stop` et `sms.plage` dans l'entrée JSON.
1. STATE.md et DECISIONS.md du projet : boutique ouverte ou non, plafonds, retours, garantie, tutoiement ; la dernière décision écrite fait foi.
2. `strategie/OFFRE.md`, lu par le NOM de ses sections : paliers et prix, marge (CM2) par palier, garantie et retours, livraison, calendrier, après paiement (ligne « Relances » : remise permise, montant, marge plancher). Les numéros du plan d'ecom-offre ne se citent que si le fichier suit ce plan ; sinon numéro et titre réels, écart signalé, refonte proposée avec ecom-offre. Sans ligne « Relances » : aucune remise.
3. `strategie/MARQUE.md` : nom d'expéditeur, ton, tutoiement ou vouvoiement, descripteur bancaire.
4. Dernière `ETUDE-CIBLE-*.md` : peurs (4), objections (5), verbatims (6), section 13. Sans fêtes ni saisons en 13 : le dire, prendre les occasions dans OFFRE.md (calendrier) puis la FICHE-PRODUIT.
5. Dernière `FICHE-PRODUIT-*.md` : saison, délai mesuré sur l'échantillon.
6. Boutique ouverte : rapports Shopify (ventes, cohortes, remboursements, contestations, réserve des versements), rapport de l'outil d'envoi, section 7 du RETENTION précédent.
Contradiction entre deux fichiers : la plus récente s'applique, l'écart est écrit en tête avec les deux dates et soumis au propriétaire ; jamais moins que le droit légal. Cas daté : non publié ici.

## 3. Méthode (ordre exact des gestes)
1. Écrire `Terminé =` (§0.1). Lire les entrées (§2).
2. **Phase** (définition unique, reprise mot pour mot partout) : **A = boutique pas ouverte ou moins de 10 commandes ; B = 10 commandes et plus ; C = une saison complète passée.** La phase décide des flows (§4) ; aucun flow d'une phase plus haute activé avant sa condition. Flow nommé par la demande mais hors phase : écrit en entier en annexe, ÉTEINT, condition et raison dites, compté à part dans le verdict ; non nommé : une ligne, sans texte.
3. **Réglages d'abord** (`references/delivrabilite.md` §3, `references/legal-email-sms.md` §1, §3, §3 bis, §4, `references/sav-retours-litiges.md` §3) : expéditeur au domaine, domaine authentifié, DMARC, case marketing non pré-cochée, mention d'opposition client existant, bandeau cookies, règlement de la roue, médiateur nommé, fonction de rétractation, Flow des commandes à risque, transactionnels sans promotion, IOSS et droits du fournisseur demandés par écrit. Une ligne chacun : « Le propriétaire fait : <chemin de l'admin> ». L'agent ne touche ni DNS ni compte.
4. **Flows** de la phase (`references/flows-email.md`) : objection traitée (étude, section 5) et preuve montrée ; textes de départ `references/flows-pret-a-coller.md` (FR et EN, à adapter à l'étude) ; objets selon `expert-ecom/references/copy/titres-et-formules.md` §5 ; corps selon `expert-ecom/references/copy/frameworks-corps.md` et `preuves-et-objections.md` §3. Montage, déclencheur, repli : `references/execution-shopify.md`.
5. **Contrôle mécanique** : flows en JSON, puis `python scripts/retention.py flows <fichier>`.
6. **Campagnes et segments** (`references/campagnes-segments.md`) : une ligne du calendrier d'OFFRE.md = une campagne ; aucun second calendrier ; occasions manquantes, dates et planning à rebours : `references/calendrier-12-mois.md`.
7. **SAV** : les 4 trames du lancement écrites en entier (ordre des idées : `references/sav-retours-litiges.md` §2 ; texte FR et EN : `references/sav-scripts-pret-a-coller.md`), retours dits avec la phrase sûre (§3), A1c prêt.
8. **Mesure** : chaque lundi, une ligne par flow en section 7 du dernier RETENTION (`references/mesure-suivi.md` §4), jamais dans `SUIVI-PUBS.md` (ecom-ads). Seuils par marché : `references/seuils-par-marche.md` ; calcul : `python scripts/retention.py taux <fichier>`.
9. Écrire le livrable sur la forme de `exemples/RETENTION-FICTIF-bougie-2026-11-28.md` : tête et réglages d'abord, flows actifs en entier, éteints en annexe ; viser 20 Ko au plus hors annexe des flows éteints, textes complets compris (HYPOTHÈSE de lisibilité ; l'exemple fait 18,5 Ko plus 4,2 Ko d'annexe). Puis le contrôle du §11.

## 4. Quels flows, quand
| Phase | Flows à écrire | Condition d'entrée du flow |
|---|---|---|
| A : boutique pas ouverte ou moins de 10 commandes | A1 confirmation (contrat sur support durable), A1b expédition, A1c accusé de rétractation, A1d remboursement, A2 « toujours en route » (transactionnels) ; A3 paiement abandonné ; A6 bienvenue ; A4 après achat ; A5 demande d'avis | domaine authentifié et case marketing conforme pour tout marketing ; A6 : inscription hors achat par une case libre, roue avec règlement ; A4 : gestes validés sur l'échantillon ; A5 : appli d'avis gratuite, acheteurs de la case tant que le pixel n'est pas coupé |
| B : 10 commandes et plus | B2 panier abandonné, B3 cross-sell, B4 formulaire après achat | B2 : contact identifié et consentement cookies ; B3 : lot réel plus grand |
| B, liste de 500 abonnés et plus | B5 navigation abandonnée | consentement cookies ; un e-mail marketing par 24 h |
| C : une saison complète passée | C1 saison suivante, C2 inactifs (winback), C3 VIP, C4 extinction | cohorte d'au moins 6 mois lue dans Shopify |
Campagnes : à partir de 200 contacts consentants, quelle que soit la phase. Seuils de phase et de liste : HYPOTHÈSE d'opérateur, revus à la première revue (règle commune 8).

## 5. Règles de décision chiffrées
- **Délais** depuis le déclencheur : premier rappel de paiement abandonné sous 4 h, dernier avant 72 h ; demande d'avis 3 à 7 jours après la livraison réelle, ou expédition + pire délai affiché si « livré » ne remonte pas (HYPOTHÈSE). Cadences plus serrées des formations : repères écartés (`references/flows-email.md` §3, `references/sms.md` §2).
- **Pression** : un e-mail marketing par contact et par 24 h, même dans un flow (1 h puis 25 h) ; transactionnel non compté ; priorité : paiement abandonné, panier, navigation, bienvenue, campagne.
- **Remise maximale** = CM2 du palier moins la marge plancher d'OFFRE.md ; `python scripts/retention.py remise` rend les € et le % recopié dans `remise_max_pct`. Nul ou négatif : pas de remise.
- **Alertes d'envoi** : plaintes au-dessus de 0,1 % = réduire, 0,3 % = arrêt des campagnes (VÉRIFIÉ, aide Google 81126, lue le 28/11/2026, revérifier le 2027-05-28). Désinscriptions : alerte 0,3 %, arrêt au-dessus de 0,5 % deux envois de suite (ESTIMÉ). Sous 1 000 envois : nombre absolu (`references/delivrabilite.md` §4).
- **Contestations** : taux du mois et taux de cohorte, jugés seulement à partir de 3 contestations ET 100 transactions par carte ; en dessous, chaque contestation se lit une par une, quel que soit le taux. Au-dessus : alerte 0,5 %, pub froide gelée et revue du SAV à 1 % (HYPOTHÈSE prudente ; Visa, réserve Shopify, alertes : `references/sav-retours-litiges.md` §4, §5).
- **Retours** : dès 30 commandes livrées, taux au-dessus de la provision du P&L = alerte ; cause cherchée : promesse de la pub, taille, qualité, délai.
- **Panne** : flow d'abandon à 0 commande après 100 destinataires = lien, déclencheur ou spam avant le texte (`references/mesure-suivi.md` §1).
- **Palier de pub** : messages SAV au-dessus de 10 % des commandes, pire délai mesuré au-dessus du délai affiché, ou contestations en alerte = « palier déconseillé » écrit, cause dite ; ecom-ads et le propriétaire décident (`references/mesure-suivi.md` §4).
Planchers et seuils : HYPOTHÈSE d'opérateur, chacun avec son remplaçant à la revue (`references/mesure-suivi.md` §5) ; le script rend « VOLUME INSUFFISANT ».

## 6. Cas client (« réponds à ce client », « où est mon colis », « il veut être remboursé », « chargeback », « réponds à cet avis »)
1. Lire la commande (date, colis et suivis, statut), les échanges, la politique écrite (CGV, OFFRE.md, DECISIONS.md).
2. Classer et prendre la trame de `references/sav-retours-litiges.md` §2 : où est mon colis, retard, lot en plusieurs colis, étiquette créée sans scan, perdu, abîmé ou non conforme, défaut sous garantie légale, taille, annulation ou changement d'adresse, rétractation, frais de douane à la livraison, colis non retiré, remboursement invisible, réaction ou danger, commande introuvable, commentaire de pub, avis public (§2 bis), contestation (code du réseau, §4), litige PayPal.
3. Rendre : la réponse prête (ton de MARQUE.md, sans promesse hors politique) et le geste chiffré (rembourser, renvoyer, avoir, défendre), frais de paiement non rendus compris, face au litige perdu. Le propriétaire envoie et fait le geste ; l'agent n'envoie rien.
4. Contestation ouverte : jamais de remboursement direct ; accepter ou contester dans l'admin (ou dans le litige PayPal). Dossier pièce par pièce selon le motif, date limite lue, jamais devinée.

## 7. Refusés dans ce skill (en plus de `expert-ecom/references/pratiques-refusees.md`)
- **Preuve sociale** : verbatim, note ou avis d'un autre vendeur (marketplace, concurrent, étude) cité dans un e-mail, un SMS ou une campagne ; seul l'avis d'un acheteur de CETTE boutique, avec son accord, se cite (`verbatim_source` contrôlé). Avis acheté, lié à une note, ou demandé aux seuls contents. Nombre de clients, d'avis ou note qui ne vient pas de Shopify ou de l'appli d'avis le jour de l'envoi (`chiffre_source`).
- **Pression** : remise qui monte à chaque relance ; « Re: » ou « Fwd: » dans un objet ; faux stock, faux chrono, stock « qui part vite » ; « soldes » sans stock acheté et payé depuis un mois ; prix barré sans prix de référence.
- **Consentement** : liste achetée ou importée ; case pré-cochée ou jeu conditionné à l'inscription ; roue sans règlement, gain jamais attribué ou aux conditions cachées ; filleul contacté par la boutique ; bloc promotionnel dans un transactionnel ; relance de panier sans consentement cookies.
- **SAV et argent** : suivi saisi avant la remise au transporteur ; remboursement à côté d'une contestation ouverte ; deuxième compte après un blocage ; avoir imposé à la place d'un remboursement promis ; offres de remboursement partiel qui montent avant d'accepter un retour ; déclaration sur l'honneur exigée pour un colis non reçu ; message PayPal qui dissuade du litige ; plaintes masquées sous les pubs ; étapes ou origine du colis masquées par l'appli de suivi ; frais de douane laissés au client sans annonce.


Prix barré (arbitrage commun) : règle unique, celle de `ecom-page-produit/references/legal-fr.md` (boutique neuve : aucun prix barré avant 30 jours de prix pratiqué ; sur un lot, préférer « X € de moins qu'à l'unité » ; décision du propriétaire respectée mais signalée à faire valider). ecom-retention l'applique aux e-mails, aux SMS et aux campagnes de fête.

## 9. Références à charger au bon moment
- `references/flows-pret-a-coller.md` : textes de flows à coller, FR et EN, pied légal par zone.
- `references/sav-scripts-pret-a-coller.md` : 18 réponses SAV à coller, FR et EN.
- `references/textes-allemand-et-pays.md` : flows (D0 double opt-in, A1b à A6) et 6 réponses SAV en allemand, pied légal DE et AT, encadré de rétractation par pays (FR, GB, DE, AT, US) ; allemand non relu par un natif tant que le propriétaire ne l'a pas fait relire.
- `references/calendrier-12-mois.md` : occasions, dates calculées, planning à rebours, hémisphère sud.
- `references/seuils-par-marche.md` : seuils d'envoi, de litige et de SAV par marché, fiche de lundi.
- `references/flows-email.md` : écrire ou corriger un flow, un objet, une relance, une demande d'avis, la confirmation de commande.
- `references/execution-shopify.md` : monter un flow dans Shopify (outil, déclencheur, repli), appli d'avis, statut « livré » absent.
- `references/mesure-suivi.md` : mesure de la semaine, attribution, groupe témoin, planchers, test d'objet, section Suivi.
- `references/campagnes-segments.md` : newsletter, calendrier, fête, Black Friday, segment, fréquence.
- `references/delivrabilite.md` : « mes e-mails tombent en spam », premier envoi, changement d'outil ou de domaine.
- `references/legal-email-sms.md` : collecte d'adresse, case, pop-up, roue, pixel, cookies, client existant, parrainage, avant toute activation.
- `references/sms.md` : dès que le mot SMS apparaît.
- `references/outils-retention.md` : « Klaviyo ou Shopify Email ? », toute appli d'e-mail, de SMS, d'avis ou de fidélité.
- `references/ltv-fidelite.md` : LTV, cohortes, réachat, fidélité, parrainage, abonnement.
- `references/sav-retours-litiges.md` : tout message de client, avis public à qui répondre, retour, garantie, douane, remboursement, réserve, chargeback, litige PayPal.
- `exemples/RETENTION-FICTIF-bougie-2026-11-28.md` et `flows-fictif-bougie.json` : forme d'un livrable (boutique inventée, consommable). Un cas réel non publié ici : cas réel qui ne convertit pas, jamais un modèle (le §11 s'y vérifie, rien d'autre).
- `references/marches.md` : règles e-mail, SMS, abonnement, avis, SAV, transferts de données et calendrier par pays. `references/niches.md` : 16 niches (cycle, flows, SAV, canal).
- `references/types-de-produit.md` : cycle de rachat et premier flow par type de produit, regard d'ancien, apports K.

## 10. Ne fait pas (frontières)
Pubs de reciblage (ecom-ads) ; offre de réachat qui change un prix ou crée un lot, calendrier des offres (ecom-offre) ; texte de la page, page de remerciement (ecom-page-produit) ; nom, ton, descripteur bancaire (ecom-marque) ; P&L du mois (expert-ecom) ; textes longs hors e-mail (skill optionnel copywriting-kit, si installé). Jamais : activer un flow, envoyer un e-mail ou un SMS, rembourser, accorder un avoir, modifier un DNS, installer une appli, payer un outil (interdit de l'agent : le propriétaire seul).

## 11. Contrôle avant de rendre
- Chaque case du Terminé (§0.1) cochée ; les nombres du verdict recomptés sur les listes.
- `scripts/retention.py flows` : 0 erreur ; chaque flow a une sortie, une base, un repli si son événement peut manquer, un bouton, deux objets, un corps complet, la même promesse et les mêmes prix que la page et OFFRE.md (sections citées).
- A1 porte toutes les cases de `references/flows-email.md` §3 (rétractation, formulaire, garanties légales, médiateur) ; A1d existe ; tout flow actif en base client existant porte son filtre (`filtre_case_cochee`, ou `pixel_coupe` et `mentions_opposition`) ; la rétractation est dite en deux gestes (déclarer, puis renvoyer).
- Chaque chiffre étiqueté ; chaque règle de plateforme ou de loi datée, avec sa revérification ; aucun taux jugé sous son plancher.
- Aucune promesse que le produit ne tient pas tant que l'échantillon ne l'a pas prouvée ; conseil non testé = `<A_VALIDER échantillon>`, flow ÉTEINT ; objection sans preuve chiffrée = ce qui est su, avec sa source.
- Retours dits avec la phrase sûre, jamais « retours sous N jours » seul ; aucun avis d'un autre vendeur ; chaque `<A_REMPLIR>` dans la liste « À remplir avant activation ».
- Relu comme un débutant (le propriétaire colle et coche dans l'ordre, chemins donnés) et comme un ancien (trois e-mails le même jour, client sans consentement, cookies refusés, litige à 15 €, remboursement après contestation, garantie contradictoire, lot en plusieurs colis, réserve sur les versements, taux de janvier d'un produit d'hiver, droits de douane à la livraison, upsell non reconnu sur le relevé, palier de pub avec un SAV débordé).
