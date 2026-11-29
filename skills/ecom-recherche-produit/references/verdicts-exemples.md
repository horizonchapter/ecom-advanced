# Six verdicts écrits, sur six marchés et six niches

Version 0.6.0, rédigé le 2026-11-29. À charger pour apprendre le FORMAT d'un verdict (phrase de 25 mots au plus, raison chiffrée, ce qui change le verdict, piège de lecture) ou pour caler un cas limite. Cas FICTIFS : toutes les entrées chiffrées sont HYPOTHÈSE ; les sorties sont celles de `scripts/porte2.py` rejoué le 2026-11-29. Un exemple montre un GENRE de décision, jamais un modèle à recopier ni des chiffres à réutiliser : le produit du jour se calcule avec ses propres devis.

## 1. États-Unis, accessoire d'animal à 29 puis 49 USD (société de type LLC, pub payante)
- **Verdict** : À TESTER, test d'apprentissage au palier de 2 gamelles ; le palier d'une gamelle est refusé au plafond du propriétaire.
- **Raison chiffrée** : ROAS d'équilibre 1,91 (2 gamelles) et 2,10 (1 gamelle) contre plafond 2,00 ; CM2 25,66 et 13,78 USD ; porte 1 non mesurée.
- **Ce qui changerait le verdict** : un devis DDP écrit avec les droits réels (droits saisis à 30 % de la valeur, HYPOTHÈSE), 3 annonceurs actifs à deux captures de 14 jours d'écart (`veille-gratuite-pas-a-pas.md` §3).
- **Piège de lecture** : alerte « CPA central au-dessus du prix » : la pub froide ne vend pas la gamelle seule ; le lot sert de véhicule. Ne pas écrire VALIDÉ sur la seule marge.

## 2. Allemagne, chaussettes en laine, fournisseur au Portugal (société assujettie, pub payante)
- **Verdict** : REFUSÉ en pub payante aux prix testés ; À TESTER sous condition en organique, au lot de 3 paires à 59 EUR.
- **Raison chiffrée** : ROAS d'équilibre 3,87 (59 EUR), 2,64 (79 EUR) et 3,34 (99 EUR) contre plafond 2,20 et défaut 2,50 ; en organique, CM2 15,23 EUR et 6,3 ventes par semaine pour payer 8 heures.
- **Ce qui changerait le verdict** : un prix de marché à 79 EUR ou plus confirmé chez 3 annonceurs vendant le MÊME produit, ou un coût d'achat de 4 EUR par paire au lot de 79 EUR (ROAS d'équilibre 1,95, recalculé ; devis écrit).
- **Piège de lecture** : une marge brute confortable (7,5 EUR d'achat contre 24,90 EUR de prix) cache la TVA de vente à 19 %, le port, le paiement et 8 % de retours : lire la colonne de décision, pas la marge du devis.

## 3. Australie, tapis de yoga en liège à 62 AUD (société assujettie, pub payante)
- **Verdict** : REFUSÉ par le plafond seul ; les portes 3 à 5 se notent, la décision de relever le plafond revient au propriétaire.
- **Raison chiffrée** : ROAS d'équilibre 2,10 contre plafond 2,00 (VERTE au plus 1,80) ; sous le plafond par défaut de 2,50 ; CM2 29,52 AUD.
- **Ce qui changerait le verdict** : plafond écrit relevé à 2,2 ou plus, ou un devis qui fait descendre le ROAS d'équilibre sous 1,80 ; saison inversée à lire avant (`saisonnalite.md` §4).
- **Piège de lecture** : « au bord » n'est pas « bon » : une variation de port de 1 AUD retourne la décision (`SKILL.md` §3, zone entre 0,9 et 1 fois le plafond).

## 4. Canada, lot de 3 organiseurs de câbles à 39 CAD (organique seul, taxe en sus)
- **Verdict** : À TESTER en organique, 8 heures par semaine pendant 4 semaines, UNE question : « une vidéo vendeuse fait-elle 6 ventes par semaine ? ».
- **Raison chiffrée** : CM2 21,71 CAD soit 56 % du prix ; 5,5 ventes par semaine paient les heures ; ROAS d'équilibre 1,80 si la pub payante venait ensuite.
- **Ce qui changerait le verdict** : 30 ventes par semaine ou plus (la porte 2 organique devient ROUGE : on passe au payant) ; défaut BLOQUANT à l'échantillon ; plainte de délai chez 3 acheteurs.
- **Piège de lecture** : le mode organique juge les portes 2, 3 et 5 en organique ; passer en payant = NOUVELLE fiche, valeur perçue rejugée (`SKILL.md` §4).

## 5. Royaume-Uni, crème éclaircissante pour la peau (pub payante)
- **Verdict** : REFUSÉ, red flag éliminatoire non neutralisable : cosmétique à actif interdit ou restreint, aucune personne responsable désignée.
- **Raison chiffrée** : aucun calcul : `scripts/porte2.py` n'est pas lancé (geste 1 du SKILL, on s'arrête au red flag).
- **Ce qui changerait le verdict** : une formule sans actif restreint, une personne responsable du produit établie dans le pays, un rapport de sécurité et la notification du produit avant la vente (`expert-ecom/references/reglementation-par-type.md`).
- **Piège de lecture** : des pubs actives de dizaines d'annonceurs ne prouvent rien ici : la demande est réelle, le droit est le problème.

## 6. Royaume-Uni, bougie cadeau de Noël, saisie le 29 novembre (pire délai mesuré 15 jours ouvrés, livraison avant le 22 décembre, HYPOTHÈSE)
- **Verdict** : À TESTER en organique, fenêtre de Noël perdue pour la pub payante ; le vrai test vise la fête suivante.
- **Raison chiffrée** : date limite de commande client le 1er décembre 2026 (calcul à rebours), 2 jours après la date de la fiche ; aucun échantillon reçu.
- **Ce qui changerait le verdict** : un entrepôt du pays avec stock livrable en 5 jours ouvrés (devis écrit), ou un autre produit dont la date limite est tenable.
- **Piège de lecture** : une saison commencée ne se rattrape pas par une dépense en pub ; la fiche écrit la fenêtre perdue en tête et le plan hors saison (`saisonnalite.md` §4).

## 7. Ce que les six cas montrent
1. Le verdict suit le plus fort de trois freins (calcul, légal, calendrier), jamais la moyenne des trois.
2. Un refus qui ne tient qu'au plafond du propriétaire se dit comme tel : la décision de le relever appartient au propriétaire.
3. Une marge brute ne décide jamais : la colonne de décision de la porte 2 le fait.
4. Le pays ne change pas les règles de décision, il change les sources, les taxes et la saison.
5. Trois cas sur six (2, 3 et 5) s'arrêtent avant tout achat d'échantillon : c'est le but du filtre financier en premier.
