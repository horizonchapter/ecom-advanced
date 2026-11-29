# Comptes pub, Business Manager, blocages (0.16.0, 2026-11-28)

À charger quand on parle de compte pub, de Business Manager, de pub refusée, de compte bloqué ou désactivé. Toute création de compte, tout moyen de paiement, toute demande d'examen est un geste du propriétaire (interdit de l'agent). Pages d'aide Meta sur les comptes : non ouvertes le 28/11/2026 ; les points ci-dessous sont des bonnes pratiques (HYPOTHÈSE) ou des repères (ESTIMÉ). Revérifier le 2027-05-28.

## 1. Monter le compte proprement (avant la première pub)
1. Un seul Business Manager, au nom réel de l'entreprise (raison sociale et SIRET lus dans `administratif/` du projet, jamais supposés).
2. Administrateur : le profil personnel réel et ancien du propriétaire, un seul profil, complet, utilisé sans VPN (incohérences de lieu citées comme cause de blocage : ESTIMÉ, guide d'opérateur). Double authentification par une application d'authentification plutôt que par SMS ; pour basculer, AJOUTER l'application d'abord, retirer le SMS ensuite (dans l'autre ordre, on peut se fermer l'accès) ; codes de secours générés et rangés hors du téléphone (ESTIMÉ, guide et aides tierces concordantes, 28/11/2026 ; page d'aide Meta non ouverte).
3. Un deuxième administrateur de confiance, personne réelle qui accepte, pour ne jamais perdre l'accès ; le guide en conseille deux en plus de soi (3 au total), chacun avec sa double authentification. Profil admin bloqué : ouvrir le ticket au support depuis un autre admin. Choisir les admins et les ajouter = gestes du propriétaire.
4. Domaine de la boutique vérifié dans le Business Manager ; informations de l'entreprise complètes (raison sociale, adresse, site, téléphone) ; vérification de l'entreprise faite quand Meta la demande.
5. Moyen de paiement au nom de l'entreprise, approvisionné : les échecs de paiement répétés sont cités comme cause de blocage (ESTIMÉ, blogs et forums). Le guide veut plusieurs moyens de paiement en service (3 ou 4) et une banque en ligne en principal (ESTIMÉ, avis d'auteur) : repère d'opérateur seulement ; choisir une banque, ajouter une carte ou un compte de paiement = gestes du propriétaire (interdit de l'agent), jamais de l'agent.
6. **Fuseau horaire et devise décidés AVANT la création du compte pub** : fuseau = celui du pays de vente, devise = celle de la banque qui paie. Ils ne se changent pas ensuite ; la seule sortie est un nouveau compte pub dans le même Business Manager (ESTIMÉ (guide d'opérateur et blogs tiers concordants, résultats de recherche du 28/11/2026 ; aucune page Meta trouvée qui le dise) ; à vérifier dans les réglages au moment de créer). Le pays vient de la dernière décision de marché écrite dans DECISIONS.md ; tant qu'elle manque, ce choix attend : le dire dans le plan.
7. Montée en dépense progressive : un compte neuf a une limite quotidienne qui monte seule avec la dépense (ESTIMÉ, annoncé par un praticien). L'écrire dans le calendrier du plan.
8. Page Facebook et compte Instagram de la marque reliés, page remplie (description, photo, bannière, lien du site) avec quelques vraies publications de la marque (3 à 4 selon le guide) avant la première pub ; les « chauffer » par une campagne n'est pas nécessaire (ESTIMÉ, annoncé par un praticien). La campagne d'« échauffement » à photo mignonne et demande de like du guide est refusée (appât à l'engagement, `expert-ecom/references/pratiques-refusees.md` §4).
9. Avis de la page Facebook : les couper « pour éviter les mauvaises notes » est permis mais refusé comme réflexe ; on répond aux avis (HYPOTHÈSE : couper retire de la confiance plus qu'il ne protège). Décision du propriétaire.
10. Voyage à l'étranger de l'admin : un guide conseille de prévenir avant de se connecter d'un autre pays (HYPOTHÈSE, aucune source Meta).

## 2. Pub refusée, compte restreint : l'ordre des gestes
1. Lire le motif exact dans « Qualité du compte » et le noter dans `erreurs.md` du projet.
2. Couper ce qui brûle (la pub ou la campagne concernée), jamais tout le site.
3. Trouver la cause dans la pub ET la page d'arrivée (promesse, santé, attribut personnel, avant/après, musique, délai faux) : `conformite-pub.md`.
4. Corriger à la source ; republier une version corrigée, jamais la même pub ni le même post ID.
5. Demander un examen (geste du propriétaire) seulement si la pub était conforme ; délai de recours : à lire sur la notification (sources contradictoires, INCONNU).
6. Compte pub désactivé : garder la boutique, les e-mails clients et le fournisseur ; recours officiel ; jamais un nouveau compte pour contourner.
Plan de crise (règle d'opérateur) : prestataire de paiement bloqué = réduire la pub et garder les autres moyens de paiement ; trésorerie à sec = couper toute la pub tout de suite.

## 3. Ce qu'on refuse (liste unique : `expert-ecom/references/pratiques-refusees.md` §4)
- Payer un « insider » pour faire valider une pub ou éviter un bannissement : contraire aux conditions de Meta, et c'est une dépense (interdit de l'agent).
- Acheter des comptes, faire tourner des comptes au nom de proches, monter un « setup invincible » de plusieurs Business Manager de secours : identité empruntée, perte de tout recours.
- Nouveau compte, nouvelle société ou nouveau prestataire de paiement après un blocage.
- Republier à l'identique une pub refusée ; reformuler la même promesse pour passer le contrôle.
- Proxys, serveur distant, navigateur « anti-détection » pour tenir plusieurs identités (« set-up invincible ») : contournement des contrôles d'intégrité.
- **Compte pub loué à une agence** : option légitime de CAPACITÉ seulement (compte personnel plafonné ou bloqué alors qu'il est conforme), jamais pour diffuser des pubs que le compte personnel se voit refuser (santé, avant / après) : contourner une politique reste une violation, quel que soit le compte. Frais et contrat : accord du propriétaire (argent, interdit de l'agent).
Écrire « refusé : <ligne de pratiques-refusees.md> » et la version honnête.

## 4. Ce qui protège vraiment le chiffre d'affaires
- Les e-mails et SMS clients consentis (ecom-retention) : c'est le chiffre qui survit à un compte bloqué.
- Une deuxième source de trafic propre (organique de la marque, Google Merchant Center : ecom-google), pas un deuxième compte pub.
- Une pub et une page qui disent la même chose (produit, prix, délai = pire délai constaté).
- Des allégations simples : le gros risque de refus vient des éléments médicaux (blouse blanche, « recommandé par les médecins »), pas d'un produit de fête (ESTIMÉ, annoncé par un praticien).
