Version 0.6.0, 2026-11-28. À charger dès qu'un e-mail, un SMS, une relance, un avis ou une réponse SAV part vers un client d'un marché que le projet nomme (ou ne nomme pas) : `legal-email-sms.md` est écrit pour la France (CNIL, L34-5, FAQ du 22/07/2026) et ne vaut pas ailleurs. Marché, langue, statut fiscal, plateforme d'envoi : lus dans le projet, jamais « France » par défaut ; rien d'écrit : poser la question ou présenter les options (§1). Atlas général : `expert-ecom/references/marches-monde.md` (autre agent ; absent : le dire). Étiquettes : VÉRIFIÉ seulement pour une page ouverte ce jour ; le reste est ESTIMÉ (connaissance d'opérateur ou extrait non ouvert : à rouvrir avant usage, surtout les amendes) ; HYPOTHÈSE ; INCONNU. L'agent écrit les messages et les règles ; il n'envoie rien (le propriétaire envoie, règle commune 4) et ne donne pas d'avis juridique : un point juridique douteux part à un conseil.

# La rétention selon le marché

## 1. Question d'entrée
« À qui écrit-on, de quel pays, et par quel canal ? » La base légale dépend du PAYS DU DESTINATAIRE (pas de celui de la boutique) : une boutique française qui écrit à des Américains doit respecter les règles américaines et réciproquement. Options à présenter : un seul pays (un jeu de règles) ; plusieurs pays (le plus strict s'applique à toute la liste jusqu'à segmentation par pays, avec l'étiquette du pays enregistrée à la collecte) ; ne pas collecter d'adresse de pays non instruit. La liste est segmentée par pays dès la collecte.

## 2. E-mail : base légale, désinscription, sanction, par zone
| Zone | Principe | Ce que chaque e-mail porte | Sanctions (ESTIMÉ, à rouvrir) |
|---|---|---|---|
| États-Unis (CAN-SPAM) | on peut écrire sans consentement préalable (opt-out), mais ni objet trompeur ni adresse d'expéditeur masquée ; désinscription honorée sous 10 jours ouvrés | adresse postale physique de l'expéditeur, lien de désinscription clair, objet honnête ; pas de vente de la liste d'un désinscrit | amende civile par e-mail, plus de 50 000 $ par message : ESTIMÉ ; les États (Californie : CCPA/CPRA) ajoutent des droits sur les données |
| Canada (CASL) | opt-in : consentement exprès, ou implicite dans des cas limités (relation d'affaires : en pratique 2 ans après un achat, 6 mois après une demande, ESTIMÉ) ; la preuve du consentement incombe à l'expéditeur | identité de l'expéditeur, coordonnées, désinscription en un clic honorée sous 10 jours ouvrés | amendes administratives pouvant atteindre 10 millions de dollars canadiens par violation pour une entreprise : la loi, non confirmée par l'extrait de recherche du 28/11/2026 (ESTIMÉ) ; plus forte pénalité individuelle vue : 75 000 CAD (2021, extrait non ouvert) |
| Royaume-Uni (UK GDPR, PECR) | opt-in pour le prospect ; « soft opt-in » pour un client existant : produits similaires, choix de se désinscrire offert à la collecte ET à chaque message | identité, désinscription simple et gratuite | amende pouvant aller jusqu'à 17,5 M£ ou 4 % du chiffre d'affaires mondial sous UK GDPR (ESTIMÉ) ; la loi de 2025 sur les données (DUAA) rapproche les amendes PECR de ce niveau : ESTIMÉ |
| UE (RGPD, ePrivacy) | opt-in ; exception de « client existant pour produits similaires » transposée à des degrés différents selon les pays (voir §3) | identité de l'expéditeur, désinscription en un clic, base légale et durée de conservation dans la politique de confidentialité | amende RGPD jusqu'à 20 M€ ou 4 % du chiffre d'affaires mondial (ESTIMÉ) ; sanctions nationales supplémentaires |
| Suisse | opt-in, avec exception pour les clients existants ; mention de l'expéditeur ; désinscription gratuite (loi contre la concurrence déloyale, ESTIMÉ) | idem | amende pénale (INCONNU ici) |
| Australie (Spam Act 2003) | consentement exprès ou déduit (relation existante) ; désinscription honorée sous 5 jours ouvrés | identité, désinscription | sanctions civiles élevées (INCONNU ici) |
| Nouvelle-Zélande (Unsolicited Electronic Messages Act 2007) | consentement exprès ou déduit ; désinscription | idem | INCONNU |
| Golfe | lois de protection des données récentes (Émirats : décret-loi 45 de 2021 ; Arabie saoudite : loi en vigueur depuis septembre 2024, ESTIMÉ) ; consentement attendu ; langue arabe | idem | INCONNU |
| Brésil (LGPD) | base légale à documenter (consentement ou intérêt légitime) ; droits d'accès et d'effacement | idem | INCONNU |
Pour toute zone : consentement horodaté et conservé ; pas de liste achetée ; pas de collecte par case précochée ; désinscription = désinscription de TOUTES les listes de marketing sauf message transactionnel ; un abandon de panier n'est pas transactionnel dans l'UE (France : FAQ CNIL du 22/07/2026 ; ailleurs : base écrite par pays).

## 3. UE : ce que les pays changent
| Pays | Point d'attention (ESTIMÉ) |
|---|---|
| France | opt-in, exception « produits similaires » ; voir `legal-email-sms.md` |
| Allemagne | double opt-in (confirmation par e-mail) exigé en pratique par la jurisprudence ; § 7 de la loi contre la concurrence déloyale ; mises en demeure de concurrents |
| Espagne | consentement préalable (loi LSSI), exception pour les clients ; autorité de protection des données (AEPD) active |
| Italie | opt-in strict ; autorité Garante active, amendes élevées en démarchage |
| Pays-Bas | exception pour clients existants (même produit ou service, désinscription offerte) |
| Belgique | consentement ; exception limitée |
| Pays nordiques | consentement ; exception pour clients existants en Suède (loi marketing) ; Norvège : hors UE mais dans l'EEE |
| Pologne | consentement préalable à tout démarchage électronique |
Règle de conduite : un double opt-in pour tout nouveau pays UE (coût : un clic de plus, gain : preuve de consentement) ; l'agent écrit le flux et laisse le propriétaire trancher.

## 4. SMS et messageries
| Zone | Règles principales (ESTIMÉ) |
|---|---|
| États-Unis | loi TCPA : consentement écrit préalable avec mention claire pour le marketing, heures autorisées 8 h à 21 h dans le fuseau du DESTINATAIRE, STOP honoré (tout moyen raisonnable de révocation, à jour de la règle fédérale d'avril 2025), dommages-intérêts légaux élevés par message (ordre de grandeur de 500 à 1 500 $ : ESTIMÉ), lois d'État additionnelles (Floride, Oklahoma, Maryland...) ; opérateurs : enregistrement 10DLC ou numéro court obligatoire ; coût par SMS plus élevé qu'en Europe (INCONNU à la date) |
| Canada | CASL aussi pour les SMS ; consentement exprès conservé |
| Royaume-Uni | PECR : consentement ou soft opt-in ; identifiant d'expéditeur |
| UE | consentement ; plages horaires et jours selon le pays (France : voir `sms.md`) ; Allemagne : double opt-in en pratique |
| Australie | Spam Act, désinscription ; plages à lire |
| Golfe | identifiants d'expéditeur enregistrés auprès de l'autorité locale (Émirats : TDRA ; Arabie saoudite : CST ; ESTIMÉ) ; liens et messages promotionnels filtrés |
| Amérique latine, Espagne, Italie | WhatsApp Business prédomine sur le SMS : opt-in obligatoire, modèles de messages approuvés, politique de la plateforme à lire ; coût par conversation (INCONNU à la date) |
Le script `retention.py` lit la plage horaire et le mot de désinscription dans l'entrée JSON : `{"marche": "...", "sms": {"mot_stop": "...", "plage": ["08:00", "20:00"]}}`. Sans `marche`, il alerte : jamais de plage ou de mot par défaut présentés comme une règle du pays.

## 5. Délivrabilité : règles des fournisseurs de messagerie (valables pour tous les marchés)
Depuis février 2024, Gmail et Yahoo exigent des expéditeurs de masse (plus de 5 000 messages par jour : ESTIMÉ) SPF, DKIM, DMARC, désinscription en un clic, taux de plainte sous 0,3 % (ESTIMÉ ; détails et seuils de la boutique : `delivrabilite.md`). Une boutique qui écrit dans plusieurs pays garde un domaine d'envoi séparé du domaine de boutique et surveille la réputation par fournisseur. Heures d'envoi par fuseau du destinataire, jamais l'heure de la boutique.

## 6. Transfert de données et sous-traitants
Les outils d'e-mail et SMS américains traitent des données de personnes de l'UE : transfert encadré (cadre de protection des données UE-États-Unis, validé par la Commission en 2023, contesté devant la justice européenne : état à relire, ESTIMÉ) ; politique de confidentialité à jour ; contrat de sous-traitance avec l'outil (accord de traitement des données). Le propriétaire signe, jamais l'agent.

## 7. Abonnement, résiliation et renouvellement automatique
| Zone | Règle (ESTIMÉ) |
|---|---|
| UE générique | information claire avant l'achat, résiliation facile ; France : résiliation en ligne (L.215-1-1) ; Allemagne : bouton de résiliation (depuis juillet 2022) |
| Royaume-Uni | régime d'abonnement de la loi DMCC 2024 : entrée en vigueur à relire (INCONNU à la date) |
| États-Unis | loi fédérale ROSCA (consentement clair, résiliation simple), lois d'État de renouvellement automatique (Californie et d'autres) ; la règle fédérale « cliquer pour résilier » a été annulée le 8 juillet 2025 par un tribunal d'appel (extrait de recherche non ouvert, ESTIMÉ) et l'autorité de la concurrence américaine cherche à la remettre en vigueur (extrait de mai 2026, non confirmé) |
| Canada, Australie | lois provinciales ou fédérales sur les contrats en ligne et garanties : à lire par pays |
Rappel de renouvellement : e-mail avant la date quand la loi du pays l'exige (INCONNU : la liste des pays) ; abonnement : pause et saut proposés avant la résiliation (`ltv-fidelite.md`).

## 8. Avis clients : règles par zone
Faux avis, avis achetés, avis conditionnés à une note, ou masquage d'avis négatifs : interdits et sanctionnés dans toutes les zones ci-dessous. États-Unis : règle de la FTC sur les avis et témoignages (en vigueur depuis octobre 2024, courriers d'avertissement en décembre 2025, pénalité civile de plus de 50 000 $ par infraction : extraits de recherche non ouverts, ESTIMÉ). Royaume-Uni : faux avis interdits par la loi DMCC (depuis le 6 avril 2025, ESTIMÉ). UE : directive Omnibus (information sur la vérification des avis ; France : L.111-7-2, déjà lu). Une demande d'avis partout : la même à tous (jamais réservée aux clients satisfaits) ; le fait de remercier d'un avis par une remise : à lire par zone (INCONNU pour plusieurs pays).

## 9. SAV, retours et litiges par zone
| Zone | Ce que le SAV doit savoir (ESTIMÉ) |
|---|---|
| UE | rétractation 14 jours, bouton en ligne depuis le 19 juin 2026 (VÉRIFIÉ, source secondaire : hlc.com, 28/11/2026), remboursement sous 14 jours après la rétractation, garantie légale de 2 ans |
| Royaume-Uni | annulation 14 jours ; droits du Consumer Rights Act ; remboursement sans délai injustifié |
| États-Unis | politique de retour écrite, tenue ; litiges par carte (rétrofacturation) : réponse dans les délais du réseau ; plaintes à l'autorité de l'État |
| Australie | garanties du consommateur non excluables ; remboursement ou remplacement pour défaut majeur |
| Hors zone | règles locales : INCONNU |
Frais de douane à la livraison, colis non retiré, remboursement invisible : trames de `sav-retours-litiges.md` §3, à adapter au marché (devise, transporteur du pays, langue). Réponses dans la langue du client ; délai de réponse annoncé tenable (HYPOTHÈSE : 24 h ouvrées) ; fuseaux : horaires du support écrits.

## 10. Calendrier de rétention par marché
Les flows saisonniers suivent le calendrier du marché (`ecom-offre/references/marches.md` §6) : Black Friday partout, Boxing Day dans le Commonwealth, Saint-Nicolas aux Pays-Bas et en Belgique, Ramadan dans le Golfe, fêtes des mères et des pères à des dates différentes, saisons inversées dans l'hémisphère sud. Jamais un flow écrit pour la France réutilisé tel quel ailleurs.

## 11. Règles datées de ce fichier (à reporter dans `expert-ecom/references/regles-datees.md`)
Bouton de rétractation UE (VÉRIFIÉ, 2026-11-28, revérifier 2027-02-01) ; règle de la FTC sur les avis, annulation de la règle d'abonnement, montants d'amendes CAN-SPAM, CASL, TCPA, UK GDPR (ESTIMÉ, 2026-11-28, 2027-03-01) ; exigences des fournisseurs de messagerie (ESTIMÉ, 2027-03-01) ; cadre de transfert UE-États-Unis (ESTIMÉ, 2027-01-15).

## 12. INCONNU
Amendes et décisions récentes hors États-Unis, Canada, Royaume-Uni et UE ; détail des règles horaires du SMS hors États-Unis et France ; coûts réels des SMS et de WhatsApp par pays ; régime d'abonnement britannique à la date ; exigences d'enregistrement d'une boutique étrangère dans le Golfe.
