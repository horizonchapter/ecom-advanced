Version 0.7.0, 2026-11-29. Textes originaux écrits pour ce skill (anti-copie : aucun modèle d'une source). À charger au geste 4 du SKILL : l'agent COPIE le bloc de la langue de la boutique, remplace chaque `<A_REMPLIR : ...>`, puis passe le flow en JSON dans `scripts/retention.py flows`. Ce fichier donne le texte ; quand, à qui et pourquoi : `flows-email.md` ; pied légal par pays : §0 ci-dessous ; l'envoi reste au propriétaire.

# Flows prêts à coller, français et anglais

## 0. Règles d'emploi (lire avant de coller)
1. **Une langue par destinataire**, celle de la boutique pour ce marché (`marches.md`) ; une boutique qui vend en deux langues a deux flows, jamais un e-mail bilingue. Anglais : orthographe du pays (US : color, ship ; UK, CA, AU : colour, post), prix et date au format du pays, `<A_REMPLIR>` identique dans les deux langues.
2. **Tutoiement ou vouvoiement** : celui de MARQUE.md §7 ; les blocs FR sont écrits au vouvoiement, remplacer « vous / votre » par « tu / ton » si MARQUE.md le dit (accorder les verbes). L'anglais n'a pas ce choix : le registre se règle par les contractions (« we're » pour direct, « we are » pour sobre).
3. **Interdits repris du SKILL §7** : aucun « Re: » ni « Fwd: », aucun faux chrono, aucun stock « qui part vite », aucune remise sans ligne « Relances » dans OFFRE.md. Les blocs n'en contiennent aucune ; la ligne `<A_REMPLIR : remise OFFRE.md §... ou supprimer cette phrase>` n'apparaît qu'au dernier e-mail d'un flow.
4. **Preuve** : `<PREUVE>` = UN fait de CETTE boutique (avis d'un acheteur avec son accord, délai mesuré, garantie écrite). Jamais un avis d'une autre boutique ni d'un marketplace. Sans preuve : supprimer la ligne, ne rien inventer.
5. **Transactionnels (A1b, A2, A1c, A1d)** : aucun produit poussé, aucun code, aucun lien `/products/`. Marketing : base légale du flow dans le JSON.
6. **Pied légal à ajouter à tout e-mail marketing** (le transactionnel porte seulement l'identité et l'adresse de contact) :
| Zone du destinataire | Bloc à coller en pied |
|---|---|
| UE, Royaume-Uni (FR / EN) | « Vous recevez ce message parce que vous avez accepté de recevoir nos actualités. Se désinscrire : <LIEN>. <A_REMPLIR : raison sociale, adresse postale, e-mail de contact> » / « You are receiving this because you agreed to hear from us. Unsubscribe: <LINK>. <A_REMPLIR: legal name, postal address, contact email> » |
| Allemagne, Autriche (DE) | pied allemand avec Impressum et rappel du double opt-in confirmé : `textes-allemand-et-pays.md` §2 ; aucun flow marketing actif sans `double_opt_in: true` |
| Royaume-Uni (EN) | bloc EN ci-dessus avec nom légal, numéro Companies House et siège si Ltd (`expert-ecom/references/identite-par-pays.md`) ; « soft opt-in » seulement pour un client ou une personne en négociation d'achat (PECR) |
| États-Unis (EN) | identique + adresse postale physique valable obligatoire (CAN-SPAM, `marches.md` §2) ; le lien de désinscription fonctionne au moins 30 jours après l'envoi (ESTIMÉ, `marches.md` §2, à relire) |
| Canada (EN / FR) | identité de l'expéditeur, adresse postale, moyen de contact et mécanisme de désabonnement (CASL, `marches.md` §2) ; Québec : version française aussi |
| Australie, Nouvelle-Zélande (EN) | identité et coordonnées de l'expéditeur + désabonnement fonctionnel (`marches.md` §2) |
Autres zones : `marches.md` §2 et §12 (INCONNU : demander au propriétaire un avis local avant d'envoyer).

## A1b. Expédition avec suivi (transactionnel, déclencheur : numéro de suivi saisi, délai 0)
**FR** : Objet 1 : « Votre commande <A_REMPLIR : numéro> est en route » · Objet 2 : « Colis expédié : suivez-le ici » · Aperçu : « Livraison estimée entre <date min> et <date max>. »
> Bonjour <prénom>,
> Votre commande est partie. Voici son suivi : <LIEN DE SUIVI>.
> Livraison estimée : entre <date min> et <date max> (jours ouvrables). Le suivi peut mettre jusqu'à <A_REMPLIR : 24 à 48> h à se mettre à jour après l'expédition : c'est normal.
> Une question ? Répondez à ce message, nous répondons sous <A_REMPLIR : 24> h ouvrées.
> <signature MARQUE.md>

**EN** : Subject 1: "Your order <number> is on its way" · Subject 2: "Shipped: track your package" · Preview: "Estimated delivery <min date> to <max date>."
> Hi <first name>,
> Your order has shipped. Track it here: <TRACKING LINK>.
> Estimated delivery: <min date> to <max date> (business days). Tracking can take up to <FILL: 24 to 48> hours to update after dispatch; that's normal.
> Questions? Just reply to this email and we'll get back to you within <FILL: 24> business hours.
> <signature>

Cas limite : suivi resté à « étiquette créée » plus de 4 jours : trame SAV (`sav-scripts-pret-a-coller.md`, cas 4), pas un nouvel e-mail automatique.

## A2. « Toujours en route » (transactionnel, déclencheur : pas de scan de livraison à expédition + `<pire délai mesuré> - 2` jours)
**FR** : Objet 1 : « Votre colis voyage encore, voici où il en est » · Objet 2 : « Un point sur votre livraison »
> Bonjour <prénom>,
> Votre colis n'est pas encore arrivé : c'est dans le délai annoncé (jusqu'au <date max>). Dernière position connue : <STATUT DU SUIVI> (<date>). Suivi : <LIEN>.
> S'il n'est pas là le <date max>, écrivez-nous en répondant à ce message : nous regardons avec vous et nous proposons une solution sous <A_REMPLIR : 24> h ouvrées.

**EN** : Subject 1: "Your package is still on the move; here's where it is" · Subject 2: "A quick update on your delivery"
> Hi <first name>,
> Your package hasn't arrived yet, and it's still within the delivery window we gave you (up to <max date>). Last known status: <TRACKING STATUS> (<date>). Track it: <LINK>.
> If it isn't with you by <max date>, reply to this email and we'll look into it together and come back with a fix within <FILL: 24> business hours.

## A3. Paiement abandonné (marketing sur consentement coché ; 1 h puis 25 h ; un seul e-mail par 24 h)
Principe : lever l'objection n°1 de l'étude (section 5), jamais de remise ici sauf OFFRE.md « Relances » ; le second e-mail change d'angle (preuve, puis question).
**FR 1 (1 h)** : Objets : « Votre commande est restée en plan » / « <prénom>, il reste une dernière étape » · Aperçu : « Votre sélection est gardée au chaud. »
> Bonjour <prénom>,
> Vous avez choisi <produit> et le paiement n'a pas abouti. Votre sélection est conservée : <LIEN DE REPRISE>.
> Un doute ? Voici la réponse à la question qu'on nous pose le plus : <A_REMPLIR : objection n°1 de l'étude, réponse en 2 phrases, avec la source de la preuve>.
> Livraison : <délai>. Retours : <PHRASE SÛRE de sav-retours-litiges.md §3>.

**FR 2 (25 h)** : Objets : « Une question avant de commander ? » / « <produit> : ce que disent nos clients »
> Bonjour <prénom>,
> <PREUVE : verbatim d'un acheteur de cette boutique, avec accord, ou fait mesuré>.
> Votre panier est toujours là : <LIEN>. Si quelque chose vous retient (taille, délai, matière), répondez ici : une vraie personne vous lit.
> <A_REMPLIR : remise OFFRE.md « Relances » ou supprimer cette phrase>

**EN 1 (1 h)** : Subjects: "Your order didn't go through" / "<first name>, one last step" · Preview: "We've saved your selection."
> Hi <first name>,
> You picked <product> and checkout didn't finish. Your selection is saved: <RESUME LINK>.
> Not sure yet? Here's the answer to the question we get most: <FILL: objection #1 from the study, 2-sentence answer, with the proof source>.
> Delivery: <time>. Returns: <SAFE WORDING from sav-retours-litiges.md §3>.

**EN 2 (25 h)** : Subjects: "Any questions before you order?" / "<product>: what customers say"
> Hi <first name>,
> <PROOF: verbatim from a buyer of THIS store, with permission, or a measured fact>.
> Your cart is still here: <LINK>. If something is holding you back (size, shipping time, material), reply to this email; a real person reads it.
> <FILL: offer from OFFRE.md "Relances" or delete this line>

## A6. Bienvenue (inscription hors achat, case libre ; 0 h, puis 49 h)
**FR 1** : Objets : « Bienvenue chez <marque> » / « Voici comment <marque> fonctionne » · Aperçu : « Trois choses à savoir avant de commander. »
> Bonjour <prénom>,
> Merci de nous rejoindre. Trois choses à savoir sur <marque> :
> 1. Ce que nous vendons et pour qui : <A_REMPLIR : une phrase de l'étude de cible>.
> 2. Comment nous livrons : <délai mesuré>, suivi à chaque étape.
> 3. Si ça ne convient pas : <PHRASE SÛRE retours>.
> Pour voir la sélection : <LIEN>. Vous pouvez vous désinscrire à tout moment (pied de ce message).
**FR 2 (49 h)** : Objet : « La question qu'on nous pose le plus »
> Bonjour <prénom>, la plupart de nos clients se demandent : <objection n°1>. Réponse courte : <réponse + preuve>. <LIEN FICHE ou FAQ>.

**EN 1** : Subjects: "Welcome to <brand>" / "How <brand> works" · Preview: "Three things to know before you order."
> Hi <first name>,
> Thanks for joining us. Three things to know about <brand>:
> 1. What we sell and who it's for: <FILL: one sentence from the audience study>.
> 2. How we ship: <measured time>, tracked every step.
> 3. If it's not right for you: <SAFE RETURNS WORDING>.
> Browse the range: <LINK>. You can unsubscribe at any time (footer of this email).
**EN 2 (49 h)** : Subject: "The question we get most"
> Hi <first name>, most customers wonder: <objection #1>. Short answer: <answer + proof>. <PRODUCT OR FAQ LINK>.

## A4. Après achat : bien l'utiliser (client existant, filtre `filtre_case_cochee` ; livraison réelle + 1 jour)
Écrit seulement si le geste est validé sur l'échantillon ; sinon `<A_VALIDER échantillon>` et flow ÉTEINT.
**FR** : Objets : « Pour profiter au mieux de <produit> » / « 3 gestes pour bien démarrer »
> Bonjour <prénom>, votre <produit> est arrivé. Pour qu'il vous serve longtemps : <GESTE 1 validé>, <GESTE 2 validé>, <GESTE 3 validé>. Un souci à la réception ? Répondez ici, avant tout retour.
**EN** : Subjects: "Getting the most from your <product>" / "3 quick tips to start"
> Hi <first name>, your <product> has arrived. To get the most from it: <TESTED TIP 1>, <TESTED TIP 2>, <TESTED TIP 3>. Any problem on arrival? Reply here before sending anything back.

## A5. Demande d'avis (client existant ; livraison réelle + 3 à 7 jours ; même message pour tous, sans tri des contents)
**FR** : Objets : « Votre avis nous aide, et il aide les suivants » / « Comment s'est passé votre <produit> ? »
> Bonjour <prénom>, vous utilisez <produit> depuis quelques jours. Racontez-nous, en une minute : <LIEN AVIS>. Nous publions tous les avis, bons ou moins bons. <MENTION DE CONTRÔLE DES AVIS de la page légale>. Un problème ? Écrivez-nous d'abord à <contact>, nous réglons.
**EN** : Subjects: "Your feedback helps us, and the next customer" / "How's your <product> working out?"
> Hi <first name>, you've had <product> for a few days now. Tell us how it's going in a minute: <REVIEW LINK>. We publish every review, good or not so good. <REVIEW-POLICY NOTE from the policy page>. Something wrong? Email <contact> first and we'll fix it.
Interdits : récompense contre un avis positif, lien différent selon la note, demande de retirer un avis.

## B2. Panier abandonné (phase B ; contact identifié + cookies acceptés ; 4 h, puis 26 h)
**FR** : Objets : « Votre panier vous attend » / « <prénom>, vous aviez oublié quelque chose ? »
> Bonjour <prénom>, vous avez laissé <produit> dans votre panier : <LIEN>. Livré en <délai mesuré>, <PHRASE SÛRE retours>. <PREUVE>. 
**EN** : Subjects: "Your cart is waiting" / "<first name>, did you forget something?"
> Hi <first name>, you left <product> in your cart: <LINK>. Delivered in <measured time>. <SAFE RETURNS WORDING>. <PROOF>.

## B3. Compléter la commande (phase B ; commande payée + 7 jours ; seulement si OFFRE.md a un lot ou un complément réel)
**FR** : Objets : « Ce qui va bien avec <produit> » / « Pour aller plus loin avec <produit> »
> Bonjour <prénom>, beaucoup de clients qui ont pris <produit> ajoutent ensuite <complément>, parce que <RAISON FACTUELLE, mesurée ou issue de l'étude>. <LIEN>. Aucune obligation : votre première commande suffit déjà.
**EN** : Subjects: "What goes well with <product>" / "Take <product> a step further"
> Hi <first name>, many people who bought <product> go on to add <add-on>, because <FACTUAL REASON, measured or from the study>. <LINK>. No pressure: your first order is plenty on its own.
Le chiffre « beaucoup de clients » exige `chiffre_source` (Shopify) ; sans mesure, écrire « certains ».

## C1. Réachat ou saison suivante (phase C ; consommable : fin d'usage prévue ; saisonnier : 6 à 8 semaines avant la saison)
**FR** : Objets : « C'est bientôt le moment de <action du client> » / « Votre <produit> : on prévoit la suite ? »
> Bonjour <prénom>, vous avez reçu votre <produit> en <mois>. Il dure en général <durée mesurée ou HYPOTHÈSE dite>. Pour ne pas en manquer : <LIEN>. <A_REMPLIR : offre de réachat OFFRE.md ou supprimer>
**EN** : Subjects: "Almost time for <customer action>" / "Your <product>: planning the next one?"
> Hi <first name>, you got your <product> in <month>. It typically lasts <measured duration or stated ASSUMPTION>. So you don't run out: <LINK>. <FILL: repurchase offer from OFFRE.md or delete>

## C2. Inactifs (winback ; 12 mois sans achat, ou cycle du produit x 2 ; deux e-mails puis extinction)
**FR 1** : Objets : « Ça fait un moment, <prénom> » / « Du nouveau chez <marque> depuis votre dernière visite »
> Bonjour <prénom>, nous ne nous sommes pas écrit depuis <durée>. Depuis, <NOUVEAUTÉ RÉELLE, une seule>. <LIEN>. Si nos messages ne vous servent plus, un clic suffit pour les arrêter : <LIEN DÉSINSCRIPTION>.
**FR 2 (+10 jours)** : Objet : « Dernier message de notre part, sauf si vous le voulez »
> Bonjour <prénom>, on ne veut pas encombrer votre boîte. Voulez-vous continuer à recevoir <marque> ? Oui : <LIEN>. Sans réponse de votre part, nous arrêterons les envois.
**EN 1** : Subjects: "It's been a while, <first name>" / "What's new at <brand> since your last visit"
> Hi <first name>, we haven't been in touch for <duration>. Since then: <ONE REAL NEWS ITEM>. <LINK>. If our emails aren't useful anymore, one click stops them: <UNSUBSCRIBE LINK>.
**EN 2 (+10 days)** : Subject: "Our last email, unless you want more"
> Hi <first name>, we don't want to crowd your inbox. Want to keep hearing from <brand>? Yes: <LINK>. If we don't hear back, we'll stop sending.
Après le second : désinscrire réellement (C4), ne pas relancer par un autre canal.

## C3. VIP (3 commandes ou panier cumulé au seuil mesuré ; un seul e-mail, sans remise croissante)
**FR** : Objet : « Merci, <prénom> : une petite attention » 
> Bonjour <prénom>, vous êtes l'un de nos clients les plus fidèles. Merci. <A_REMPLIR : avantage réel et déjà écrit dans OFFRE.md (accès anticipé, échantillon, livraison), jamais un chiffre de rareté inventé>.
**EN** : Subject: "Thank you, <first name>: a little something"
> Hi <first name>, you're one of our most loyal customers, and we're grateful. <FILL: real perk already written in OFFRE.md (early access, sample, shipping), never an invented scarcity figure>.

## Contrôle de collage (30 secondes)
- [ ] Tous les `<...>` remplacés ; chiffres avec `chiffre_source` ; verbatim avec `verbatim_source` (acheteur de la boutique).
- [ ] Deux objets, aperçu, un bouton, une sortie ; pied légal de la zone du destinataire (§0.6).
- [ ] Même promesse, mêmes prix, mêmes délais que la page et OFFRE.md ; langue et orthographe du pays.
- [ ] `python scripts/retention.py flows <fichier.json>` : 0 erreur.
