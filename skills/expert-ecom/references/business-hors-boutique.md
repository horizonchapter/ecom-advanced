# Business en ligne hors boutique : prestation, agence, freelance, prospection, produit digital

À charger quand la demande parle d'un business qui ne vend pas de produits physiques sur une boutique : prestation de services (création de sites, montage, rédaction, gestion de comptes), agence, freelance, offre B2B ou B2C, produit digital, et de TOUT ce qui sert à trouver des clients : prospection, démarchage, devis, closing, relances. Rédigé le 2026-11-29. Rien ici n'est un conseil juridique ni fiscal : chaque règle se relit sur la source citée avant usage, tout point ouvert part en question écrite au propriétaire. Étiquettes : celles de la règle commune 2 (VÉRIFIÉ source + date, ESTIMÉ, HYPOTHÈSE, INCONNU).

## 0. Principe de routage
Le pack a été écrit pour une boutique ; les mécanismes (économie d'abord, preuve avant promesse, verdict honnête, règles datées) valent pour tout business. Trois cas :
1. S'applique tel quel : voir §1.
2. S'adapte : voir §2 (même méthode, vocabulaire de services).
3. Manque au pack : §3 à §9, écrits ici.
Les calculs de boutique (CPA maximal, ROAS d'équilibre, CM1 à CM3) n'ont pas de sens pour une prestation : on les remplace par les indicateurs du §8.

## 1. Fichiers du pack qui s'appliquent tels quels
| Besoin | Fichier | Remarque |
|---|---|---|
| Règles d'écriture (titre, corps, preuves, objections, mots du marché) | `copy/titres-et-formules.md`, `copy/frameworks-corps.md`, `copy/preuves-et-objections.md`, `copy/mots-fr.md` (ou la langue du marché) | Valables pour un message de prospection, une page d'offre, un devis. |
| Faire écrire par une IA sans tomber dans le texte générique | `copy/protocole-ia.md` | Un message de prospection générique est la première cause de silence. |
| Ce qu'on ne fait jamais | `pratiques-refusees.md` | Faux témoignage, fausse rareté, faux « places limitées », fausse référence client, faux compteur : interdits aussi pour une agence. |
| Résultat du mois, bénéfice, point mort | `pnl-tableau-de-bord.md` et `scripts/pnl.py` | Entrée sans ligne « produit » : mettre les prestations en chiffre d'affaires et les outils en coûts fixes ; le script refuse les clés inconnues, lire `mode-business.md` §3 avant. |
| Réserve de cash, plan de crise | `tresorerie.md` | Une prestation encaisse souvent après livraison (délai de paiement) : compter le décalage. |
| Statut, cotisations, TVA, plafonds | `statut-fiscal-fr.md` + §7 ci-dessous | Le fichier traite surtout la vente de marchandises ; les taux de services sont au §7. |
| Règles qui changent | `regles-datees.md` | Toute règle citée ici porte sa date ; passée la date de revérification, la dire « à revérifier ». |
| Marché et pays | `marches-monde.md`, `identite-par-pays.md` | Mentions obligatoires du prestataire par pays. |
| Posture, erreurs de débutant | `SKILL.md` §1, `erreurs-debutant.md` | Un seul projet à la fois, le marché d'abord. |

## 2. Fichiers à adapter à une offre de services
- **ecom-offre** : paliers (3 formules : essentiel, standard, complet), ancrage (montrer d'abord la formule haute), garantie (satisfait ou retouches illimitées jusqu'à validation, remboursement partiel borné : une garantie se chiffre avant de se promettre), bonus, urgence VRAIE (créneau de production réel). Remplacer « lot » par « formule » et « marge produit » par « marge sur le temps passé » (prix divisé par heures réelles, jamais le temps estimé).
- **ecom-marque** : nom (disponibilité du domaine, de l'INPI, des comptes sociaux), logo, pack de profil (photo, bio, lien, épingle), ton. Pour un freelance, la marque est souvent la personne : décider tôt entre nom propre et nom d'agence.
- **ecom-retention** : relances après devis, suivi après livraison, demande d'avis Google ou de témoignage, parrainage, offre de maintenance mensuelle (le « abonnement » d'une agence), traitement d'une réclamation. Le consentement e-mail et les règles anti-spam par pays sont au §5.
- **ecom-etude-cible** : comprendre un client à partir de ses avis (verbatims codés et comptés). Exemple fictif : pour un salon de coiffure de quartier, lire 60 avis Google du salon et de 4 concurrents proches ; coder « attente », « accueil », « résultat », « prix » ; si 14 avis sur 60 citent l'attente, l'angle de la prestation (prise de rendez-vous en ligne, rappel SMS) vient de là, avec le chiffre. Même méthode pour comprendre la cible d'un produit digital (avis des produits voisins).
- **ecom-ads** : pubs d'acquisition pour l'agence elle-même ou pour un client ; économie d'abord, mais le plafond de dépense se calcule sur le coût d'acquisition d'un client signé (§8), pas sur un ROAS d'achat.
- **ecom-page-produit** : une page d'offre de services suit la même grille (premier écran, objection n°1 au bouton, preuve) ; les critères mobiles s'appliquent tels quels.
- **ecom-google** : fiche d'établissement Google et Search de marque servent une activité locale ; Merchant Center ne sert pas.

## 3. Méthode de prospection pas à pas
1. **Cible.** Un seul segment au début : un métier + une zone + un problème visible (exemple fictif : restaurants indépendants d'une ville moyenne sans réservation en ligne). Critères d'exclusion écrits d'avance (déjà équipé, chaîne, fermé). Un segment trop large = message flou.
2. **Liste.** Source publique (annuaire professionnel, cartes en ligne, registre des entreprises) ; 30 à 50 contacts pour un premier test, pas 500. Par ligne : nom de l'entreprise, adresse générique ou nominative professionnelle, preuve du problème (capture ou lien : « pas de site », « site non adapté au mobile »), date et source de la donnée. Aucune donnée privée de particulier hors cadre légal (§5).
3. **Premier message** (court : 60 à 90 mots). Ordre : un fait précis observé chez ELLE ou LUI, la conséquence pour son business, une proposition claire et petite (appel de 15 minutes, démo d'une page, audit de 3 points offert), le moyen de refuser. Pas de pièce jointe, pas de liste de services, un seul appel à l'action. Modèle de structure, jamais de texte recopié.
4. **Relances.** J+3 : un angle nouveau (une preuve, un exemple chiffré, une question simple). J+7 : fermeture polie (« je ne vous relance plus, la proposition reste valable jusqu'au <date> »). Pas de J+14 en froid ; fin de séquence = contact marqué « froid », pas supprimé (on déplace avec trace).
5. **Appel de qualification** (15 à 20 min). Ordre : situation actuelle, ce qui coûte (temps, clients perdus), ce qui a déjà été essayé, délai et budget envisagés, qui décide. Ne jamais donner un prix avant d'avoir compris le problème et le décideur.
6. **Devis.** §6. Envoyé sous 24 h, commenté en appel de 10 min, jamais lâché seul dans une boîte e-mail.
7. **Closing.** Récapituler le problème dans les mots du client, la formule choisie, le résultat attendu, le calendrier, le paiement. Une objection = une question (« qu'est-ce qui vous retient ? »), pas une baisse de prix ; si une remise est offerte, elle est contre quelque chose (acompte, engagement, étendue réduite).
8. **Suivi.** Livraison, vérification que tout fonctionne à J+7, demande d'avis à J+14 (ecom-retention), proposition de maintenance à J+30, parrainage à J+60. Chaque contact reçoit un statut daté dans le CRM : à contacter, contacté, répondu, rendez-vous, devis, signé, perdu (avec raison).
Garde-fous : un lot de test se mesure avant de passer à l'échelle ; sous 3 % de réponse sur 40 messages bien ciblés, on change le ciblage ou le message avant d'ajouter du volume (HYPOTHÈSE de repère, à remplacer par les chiffres réels du propriétaire).

## 4. Qui exécute (rôles d'agents possibles, le propriétaire garde chaque envoi)
- Agent de recherche de prospects : trouve et note les entreprises locales à démarcher, alimente le CRM.
- Agent de rédaction : écrit le message personnalisé et les relances J+3 et J+7 en BROUILLONS.
- Agent de démo : prépare une démo d'une page pour un prospect du CRM.
- Agent d'automatisation : construit relances, rappels, demandes d'avis pour les clients signés.
Règle commune 4 : ces agents préparent ; aucun message n'est envoyé, aucun compte créé, rien n'est dépensé sans le geste du propriétaire. Chaque agent charge la règle légale du canal (§5) avant de rédiger.

## 5. Règles légales par canal et par marché (repères, à revérifier avant l'envoi)
**France**
- E-mail B2B : prospection possible sans consentement préalable si le message est en rapport avec la profession de la personne, avec information sur l'origine des données, identification de l'émetteur et moyen simple de s'opposer à chaque message ; les adresses génériques (contact@) sortent de ces principes. VÉRIFIÉ (cnil.fr, « La prospection commerciale par courrier électronique », lue le 29/11/2026).
- E-mail ou SMS B2C : consentement préalable, libre, spécifique, éclairé, univoque, case non pré-cochée ; exception : clients existants pour des produits ou services similaires. VÉRIFIÉ (même page CNIL, 29/11/2026).
- Téléphone B2C : depuis le 11 août 2026 l'appel commercial à un consommateur exige son accord préalable (opt-in) ; Bloctel (liste d'opposition) a pris fin à cette date. Amende maximale annoncée : 75 000 € (personne physique), 375 000 € (personne morale). ESTIMÉ (synthèses de presse et sites publics relevées par recherche le 29/11/2026, décret n° 2026-662 du 23/07/2026 cité, texte officiel non ouvert ; à relire sur economie.gouv.fr ou Légifrance avant tout appel). Téléphone B2B : hors consentement préalable selon les synthèses, RGPD applicable (ESTIMÉ, même lecture).
- RGPD (tout canal, toute donnée de personne) : informer à la collecte ou au premier contact (qui, pourquoi, durée, droits), traiter une demande d'accès, de rectification ou d'opposition sous un mois, ne garder que la donnée utile, tenir un registre simple de traitements. VÉRIFIÉ pour l'information et le délai d'un mois (CNIL, 29/11/2026).
- LinkedIn et réseaux : les conditions d'usage de la plateforme interdisent souvent l'automatisation de messages et le scraping en masse ; risque de compte restreint (HYPOTHÈSE de lecture, à relire dans les conditions de la plateforme avant tout outil). Message individuel, manuel, personnalisé : le plus sûr.
**Autres marchés (repères, ESTIMÉ, chacun à vérifier à la source avant d'écrire à un contact de ce pays)**
- Royaume-Uni : PECR et UK GDPR ; e-mail à une société (B2B) plus souple qu'à un particulier ; consentement pour un particulier ; opposition simple obligatoire.
- États-Unis : CAN-SPAM, opt-out (identité claire, adresse postale physique, lien de désinscription honoré sous 10 jours ouvrés) ; SMS : TCPA, consentement écrit préalable.
- Canada : CASL, consentement exprès ou implicite limité, opposition obligatoire ; régime strict, amendes élevées.
- UE hors France : directive ePrivacy transposée pays par pays, B2C = consentement, B2B variable selon le pays ; appliquer le plus strict à défaut de lecture.
Détail du consentement par pays pour les e-mails : `ecom-retention/SKILL.md`. Marché non lu = INCONNU, on n'écrit pas.

## 6. Devis et facturation d'une prestation
- **Devis** : identité du prestataire (forme, SIREN ou équivalent), client, description précise du livrable et de ce qui est exclu, nombre de révisions incluses, calendrier, prix HT et mention de TVA (ou « TVA non applicable » avec l'article en France si franchise), échéancier (acompte courant 30 à 50 %, HYPOTHÈSE de pratique), durée de validité, conditions de paiement, propriété et cession des droits (à la livraison complète et au paiement). Signature ou « bon pour accord » datés.
- **Facture** : numérotation continue sans trou, date, mêmes identités, détail, taux et montant de TVA ou mention d'exonération, date d'échéance, pénalités de retard et indemnité de recouvrement de 40 € entre professionnels (ESTIMÉ, règle connue du Code de commerce, à relire sur service-public.fr). Auto-entrepreneur : mention du statut et de la franchise de TVA le cas échéant.
- **Client particulier** : un contrat conclu à distance ou hors établissement ouvre en principe un délai de rétractation de 14 jours, avec renonciation possible pour un service exécuté tout de suite à la demande expresse du client ; mention obligatoire dans le devis (ESTIMÉ, règle générale du Code de la consommation, `legal-vente-fr.md` §4 et §8 pour la mécanique côté vente).
- **Client étranger** : TVA et mentions selon le pays et selon que le client est assujetti ou non (`statut-fiscal-fr.md` §9 à §12 ; INCONNU tant que non lu).
- **Facturation électronique** : obligation française étalée à partir de septembre 2026 pour la réception, puis l'émission selon la taille ; date et calendrier à revérifier sur impots.gouv.fr avant la première facture (INCONNU : calendrier micro non lu).
- Un agent prépare le devis et la facture en brouillon ; l'envoi, l'encaissement et toute déclaration restent au propriétaire.

## 7. Statut et cotisations d'une activité de services
Lire d'abord le statut réel du projet (`parametres-projet.md`) ; ce qui suit vaut seulement pour une micro-entreprise française.
- Taux de cotisations 2026 (du CA encaissé) : prestations de services BIC 21,2 % (22,9 % avec versement libératoire) ; profession libérale non réglementée BNC 25,6 % (27,8 % avec libératoire) ; libérale réglementée Cipav 23,2 % (25,4 % avec libératoire) ; vente de marchandises 12,3 % pour comparaison. VÉRIFIÉ (entreprendre.service-public.gouv.fr F36232, « vérifié le 1er janvier 2026 », lue le 29/11/2026).
- Plafond de CA micro 2026 : 83 600 € HT pour les services (BIC ou BNC), 203 100 € pour la vente de marchandises ; dépassement deux années de suite = régime réel l'année suivante. VÉRIFIÉ (F32353, lue le 29/11/2026). Activité mixte (vente + services) : plafonds combinés selon règles propres, INCONNU, à lire sur la fiche.
- Classement BIC ou BNC : une création de sites, de la prestation technique ou de l'artisanat relève souvent du BIC prestation ou du BNC selon la nature (conception intellectuelle ou exécution) ; ne pas supposer, c'est une question écrite à l'URSSAF ou au guichet unique (INCONNU tant que non tranché).
- Aucune charge déductible en micro (pub, outils, sous-traitance) : sur une prestation avec sous-traitant ou logiciels chers, la marge réelle se calcule APRÈS cotisations sur le CA brut (`statut-fiscal-fr.md` §1). Société (EURL, SASU) : charges déductibles mais comptabilité, frais de greffe, cotisations du dirigeant ; arbitrage chiffré par le propriétaire avec un expert (le pack ne tranche pas).
- ACRE, CFE, compte dédié, TVA : `statut-fiscal-fr.md` §2, §3, §8 (seuils de franchise de TVA des services différents de ceux des marchandises : à lire sur entreprendre.service-public.gouv.fr avant la première facture, INCONNU ici).
- Assurance responsabilité civile professionnelle : souvent attendue d'un prestataire par ses clients ; obligation selon l'activité INCONNUE, à demander.

## 8. Indicateurs de prospection et d'acquisition
| Indicateur | Définition | Repère de départ |
|---|---|---|
| Taux de réponse | réponses / messages envoyés | HYPOTHÈSE : 5 à 15 % en B2B local bien ciblé ; mesurer le sien |
| Taux de rendez-vous | rendez-vous tenus / messages envoyés | HYPOTHÈSE : 1 à 5 % |
| Taux de signature | clients signés / devis envoyés | HYPOTHÈSE : 20 à 40 % |
| Panier moyen | CA signé / nombre de clients | à mesurer ; formule haute d'abord pour l'ancrage |
| Coût d'acquisition (CAC) | temps passé (heures x taux horaire visé) + outils + pub / clients signés | calculé, jamais estimé de tête |
| Délai de signature | jours entre premier message et signature | à mesurer |
| Valeur client | CA sur 12 mois par client (maintenance incluse) | à mesurer |
Les repères ci-dessus sont des HYPOTHÈSES de départ sans source officielle ; le propriétaire les remplace par ses chiffres après 40 messages. Règle de décision : coût d'acquisition inférieur au tiers de la marge d'un client sur 12 mois, sinon on change segment, offre ou canal (même logique que `economie-unitaire.md` §1, vocabulaire de services). Un seul canal testé à la fois, mesuré en lot de 40.

## 9. Produit digital (modèle, guide, template, formation courte)
- Offre : une promesse, une cible, un prix d'entrée et un prix haut ; garantie chiffrée (taux de remboursement attendu inscrit dans le plan).
- Marge : coût de production nul à l'unité, mais frais de plateforme et de paiement, temps de support et publicité ; calculer comme `economie-unitaire.md` avec coût produit à zéro et CAC réel.
- Légal : rétractation et renonciation pour contenu numérique (mention et case de renonciation expresse) : `legal-vente-fr.md` §4 ; TVA des services électroniques vendus à des particuliers d'autres pays de l'UE : `statut-fiscal-fr.md` §5 (guichet OSS) ; licence d'usage écrite.
- Preuve : aucun faux résultat chiffré, aucun témoignage inventé (`pratiques-refusees.md`) ; promesse de revenu interdite sans preuve.

## 10. Avant de lancer : « on lance ? »
La question « ce business vaut-il d'être lancé, ce segment ou cette offre ? » va à `decision-business` (verdict STOP, PIVOT ou CONTINUER avec test de 72 h) ; cette base fournit ensuite le plan de prospection, le statut et le devis. Garde-fou : un seul projet prioritaire, tout nouveau front de prospection est signalé comme dispersion.
