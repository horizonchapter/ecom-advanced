# Scaling : quand monter, comment, et quand s'arrêter (0.16.0, 2026-11-28)

À charger quand on demande « ma pub marche, je scale ? », « je monte le budget ? », ou dès qu'une gagnante existe au sens de `media-buying.md` §7. Monter un budget est un geste du propriétaire ; le skill écrit la règle, le palier et la date. Repères chiffrés : ESTIMÉ (opérateurs), sauf mention. Revérifier le 2027-05-28.

## 1. Conditions préalables (toutes, sinon on ne scale pas)
1. ROAS d'équilibre du palier poussé sous le plafond du propriétaire, et panier qui paie le CPA réel (`seuils-economie.md`). Un ROAS d'équilibre au-dessus d'environ 2 se vend à petit budget mais ne scale pas sur Meta seul (ESTIMÉ, convergence de deux formations).
2. Au moins 2 gagnantes, pas une seule. Une échelle sur une seule créa s'effondre avec elle.
3. Livraison qui tient : délai réel stable, remboursements sous 8 %, litiges qui n'approchent pas 1 %, note des avis au-dessus de 3,5 à 3,7 (ESTIMÉ, seuils d'alerte : `expert-ecom/references/pnl-tableau-de-bord.md`). Score de retours clients Meta stable (`seuils-economie.md` §8).
4. Trésorerie : 1 à 2 semaines de pub d'avance, en comptant le versement Shopify à J+3 ouvrés et plus pour un compte jugé risqué (`expert-ecom/references/tresorerie.md`). Cash à sec = toute la pub coupée.
5. Production de créas capable de suivre : le moteur du scaling est le flux de gagnantes, pas la structure.
Une condition manque : écrire laquelle, et ce qui la lève.

## 2. Vertical : plus de budget sur ce qui marche
- On ne monte que la campagne d'ÉCHELLE, jamais une campagne de test.
- Jamais sur un seul bon jour : 2 à 3 jours de profit d'abord. **Lecture de la décision**, chaque matin à la même heure : les 3 derniers jours complets ET le dernier jour, comparés à l'échelle de ROAS (`seuils-economie.md` §3 bis). Les 3 jours au-dessus du ROAS cible et le dernier au moins à l'équilibre : palier suivant ; dernier jour sous l'équilibre : on ne touche à rien ; 3 jours dans la tranche entre l'équilibre et la cible : on ne touche à rien ; 3 jours sous l'équilibre : palier précédent. Un mauvais jour seul après une hausse ne fait jamais baisser (règle anti-émotion). ESTIMÉ (logique d'un auteur, `recettes-operateurs.md` §3 ; ROAS cible = décision du propriétaire, sinon N/A et l'équilibre sert de seuil).
- Ampleur, repère d'opérateur : +20 à 30 % tous les 2 à 3 jours de profit ; plus large marge (ROAS bien au-dessus de l'équilibre), pas plus rapide que +40 à 50 % tous les 2 jours. Meta ne publie aucun seuil en pourcentage (VÉRIFIÉ (source secondaire : aide Meta citée par un récap, 28/11/2026)) : c'est une prudence, pas une règle de plateforme.
- Jusqu'à environ 1 000 €/jour, on peut monter par paliers fixes (ex. 50, 75, 100, 150, 200, 300 €) ; au-delà, en pourcentage. ESTIMÉ. Trois autres façons d'opérateurs (paliers du document d'opérateur avec saut d'un palier au-dessus d'un ROAS d'environ 3,5, paliers du guide, plus larges passé environ 1 500 par jour, CBO montée de 100 en 100) : `recettes-operateurs.md` §3, côte à côte, sans moyenne inventée.
- Le budget d'échelle monte EN MÊME TEMPS que de nouvelles gagnantes y entrent ; une remontée s'explique souvent par une nouvelle créa qui prend la dépense (ESTIMÉ, cas d'auteur). Sans nouvelle gagnante, pas de hausse durable : une échelle qui stagne demande plus de créas, pas plus d'argent.
- Changement fait un peu avant minuit, heure du compte (la plateforme répartit la journée depuis minuit). ESTIMÉ, effet faible. Un document d'opérateur règle plutôt entre 14 h et 16 h : aucune source Meta pour l'un ou l'autre ; on choisit une heure, on l'écrit, on la garde (`recettes-operateurs.md` §4).

## 3. Promotion d'une gagnante vers l'échelle
- Dupliquer par **post ID** (« utiliser une publication existante ») : likes, commentaires et partages suivent. ESTIMÉ (méthode d'opérateurs, décrite par des sources secondaires).
- Seul le profit fait entrer une créa en échelle (CPA ou ROAS par UTM) ; une TOFU très engageante mais non rentable reste en test.
- La gagnante reste aussi dans sa campagne de test tant que celle-ci est rentable ; la campagne de test garde son budget (jamais de hausse) ; s'il n'existe pas encore de campagne d'échelle, on en crée une NEUVE pour la gagnante, on ne transforme jamais la campagne de test en échelle (`media-buying.md` §3 et §6).
- Seuil de promotion d'un opérateur, à côté du nôtre : environ 1 000 € de dépense sur la vie de la créa avec au moins 20 % de marge, et une campagne d'échelle ouverte quand 3 créas l'ont passé (ESTIMÉ, guide d'opérateur, `recettes-operateurs.md` §5). Repère pour un compte qui dépense déjà ; il ne remplace pas la définition de gagnante (`media-buying.md` §7) ni les conditions du §1.
- Les itérations d'une gagnante se testent dans une campagne de test à part (une variable, `usure-innovation.md` §7) ; la campagne d'échelle ne reçoit que des créas déjà rentables et reste intacte (ESTIMÉ, même auteur, et règle « Trouver ou Apprendre » de `media-buying.md` §4).
- Variante « CBO maîtresse » d'un auteur (test et échelle dans la même CBO, `recettes-operateurs.md` §3) : plus simple, mais la lecture à budget égal se perd et un test raté pèse sur l'échelle ; le skill garde la séparation tant que le compte a moins de 2 gagnantes (HYPOTHÈSE de prudence), et la présente au propriétaire au-delà.
- Jamais republier un post ID REFUSÉ tel quel (`comptes-blocages.md`).
- Part du budget : au début 40 à 50 % en échelle ; viser 70 à 80 % en échelle et 20 à 30 % en test ; une campagne de test plus grosse que l'échelle est une erreur de structure. ESTIMÉ (praticiens, lives d'octobre 2026).

## 4. Horizontal : de nouvelles poches d'audience
Pousser le budget d'une même campagne remplit une seule poche et fait monter le coût. On ouvre, dans cet ordre (le premier qui plafonne fait passer au suivant ; même logique que l'échelle d'innovation de `usure-innovation.md` §4) :
1. Itérations des gagnantes, en continu (hook, puis visage, puis appel ; corps intact).
2. Nouvel angle de l'étude, avec **une page par angle gagnant** quand l'angle change la promesse (ecom-page-produit, pages dédiées).
3. Nouveau mécanisme quand l'angle fatigue : même bénéfice, autre forme ou autre usage.
4. Nouvel avatar ou autre émotion principale (de la honte vers le rire, de l'usage vers le cadeau).
5. Nouvelle page d'arrivée : une page changée peut débloquer une pub bloquée.
6. Nouveau marché seulement si le produit tient sur le premier (et après relecture du légal du pays : `expert-ecom/references/marche-pays.md`).

## 5. Paliers futurs : pas avant 1 000 €/jour de dépense
Le skill les cite pour qu'on les reconnaisse ; il ne les propose jamais avant ce volume.
- **Cost cap (objectif de coût par résultat)** : Meta vise un coût moyen hebdomadaire ; trop bas, la campagne ne dépense plus. Ajustements de 5 à 10 % et 7 jours d'attente après un changement. VÉRIFIÉ (source secondaire : récap citant l'aide Meta, 28/11/2026).
- **Bid cap** : plafond à chaque enchère, plus strict ; ne dépense pas si le prix n'est pas tenu.
- **Campagne de seconde chance** en cost cap (créas peu servies qui ont vendu, anciennes gagnantes) : ESTIMÉ (un praticien). Pas un fourre-tout.
- **Surf scaling** (hausse dans la journée annulée le soir) : seulement avec un vrai volume et une marge large, 1 à 2 fois par semaine au plus ; ce n'est pas une hausse durable. ESTIMÉ (un praticien).
- **Le tCPA de toute enchère plafonnée part du CPA maximal COMPLET** (`expert-ecom/references/economie-unitaire.md` §2 : CPA maximal HT moins le profit voulu). Une formule « prix - 10 % - coût produit » oublie la TVA, le paiement, les retours et les cotisations : refusée. Exemple neutre (calcul, chiffres inventés) : produit à 49,90 € TTC, coût livré 12 € ; la formule du formateur donne 49,90 - 4,99 - 12 = 32,91 € ; le CPA maximal complet (TVA, paiement, retours, cotisations retirés, `expert-ecom/scripts/pnl.py --unite`) est bien plus bas : la différence se perd à chaque vente.

## 6. Signes d'arrêt du scaling (on redescend, on ne pousse plus)
Délais qui s'allongent, tickets SAV qui s'accumulent, remboursements ou litiges qui montent, note qui baisse, score de retours clients Meta qui baisse, MER de la semaine sous le MER d'équilibre (`expert-ecom/references/pnl-tableau-de-bord.md`). Un seul signe = budget gelé ; deux = retour au palier précédent et correction de la cause avant toute hausse.

## 7. Erreurs de débutant
Doubler le budget d'un coup ; monter tous les jours sans nouvelle gagnante ; monter le budget d'un test ; scaler sur une créa ; scaler avec un prestataire de paiement ouvert depuis quelques semaines ; scaler sans regarder le solde bancaire.
