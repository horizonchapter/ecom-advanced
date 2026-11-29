# RETENTION-2026-11-28 (exemple FICTIF abrégé, boutique de bougies, consommable qu'on rachète)

Boutique inventée « Brume » (bougie parfumée, 34 € TTC, 4 à 7 jours de livraison, retours 30 jours), écrite pour montrer la FORME d'un livrable et le regard d'ancien sur un produit de rachat. Version abrégée : les flows complets sont dans `exemples/flows-fictif-bougie.json` (`python -B scripts/retention.py flows exemples/flows-fictif-bougie.json` : 0 erreur, 0 alerte). Aucun fait réel ; rien n'est activé.

Terminé = ce fichier ; verdict aux nombres recomptés ; réglages ; 4 flows écrits en entier (JSON) ; calendrier ; section ouverte.

## 0. Tête
- Fichiers lus (fictifs) : STATE.md, DECISIONS.md, OFFRE.md (garantie, livraison, ligne Relances : absente, donc remise = 0), ETUDE-CIBLE sections 4, 5, 6, 13. Manque : MARQUE.md (prénom de signature).
- **Verdict** : 0 commande et liste vide, la rétention ne rapporte rien avant la première vente ; la valeur est ensuite dans le RACHAT : une bougie se consomme en 40 à 60 heures (HYPOTHÈSE), donc la relance de réachat part vers la fin de l'usage prévu, pas à date fixe. Avant d'écrire des flows de fidélité, mesurer le rachat à 90 jours sur 50 clients (règle du skill) : tant que ce n'est pas mesuré, aucun CPA de pub ne se justifie par la valeur de vie.
- Contradiction à trancher par le propriétaire : OFFRE.md « 30 jours » contre CGV « 14 jours » : les e-mails citent la décision la plus récente, jamais moins que le droit légal.

## 1. Réglages avant la première vente
Adresse d'expéditeur sur le domaine de la boutique (jamais gmail) avec SPF, DKIM, DMARC ; mention d'opposition en pied ; pixel et consentement alignés ; page « avis contrôlés » (L. 111-7-2, VÉRIFIÉ Légifrance, 2026-11-28) ; fonction de rétractation en ligne ; suivi de colis à la marque sans masquer le trajet réel.

## 2. Flows (les textes complets : JSON)
| Flow | Base | État | Rôle |
|---|---|---|---|
| A1 confirmation | transactionnel | actif à l'ouverture | contrat sur support durable, rétractation, garanties |
| A1b expédition | transactionnel | actif | lien de suivi, délai réel |
| A3 paiement abandonné | consentement | actif si case cochée | lever l'objection n°1 (parfum trop fort ?) avec une preuve à valider |
| A5 demande d'avis | client existant | actif pour les cochés seulement | avis honnêtes, mention de contrôle |
Éteints, à écrire après la mesure : réachat (J+40 environ, HYPOTHÈSE), VIP, winback.

## 3. Calendrier et segments
Saison des fêtes : relances de réachat préparées en septembre pour la saison suivante ; segments : première commande, rachat, cadeau (case « pour qui »). Aucune remise de relance sans ligne « Relances » dans OFFRE.md ; si le propriétaire en demande une expressément : coût écrit, cas dans `flows-email.md` §5.1.

## 4. À remplir par le propriétaire
Prénom de signature, adresse de retour, médiateur, texte de la case marketing, lien de la fonction de rétractation, mention de contrôle des avis.
