Version 0.7.0, 2026-11-29. Le pack de profil PRÊT À PRODUIRE : un bon de commande pour la personne ou l'outil qui fabrique les fichiers (`brand`, `design`, un graphiste, un outil gratuit), avec tailles par plateforme, marges de sécurité, formats, noms de fichiers et contrôle de réception. La liste des éléments du pack et les règles d'identité (réservations, expéditeurs, descripteur) restent dans `pack-lancement.md` ; ici, la production. Tailles : voir l'étiquette de chaque ligne ; les plateformes changent, tout est à relire dans l'aide de la plateforme le 2027-05-29 ou avant la première publication (règle datée, `expert-ecom/references/regles-datees.md`). Créer les comptes et publier les fichiers : gestes du propriétaire (interdit de l'agent). Le skill décide, il ne fabrique pas.

## 1. Fichiers maîtres (à demander en premier, tout le reste s'en déduit)
| Fichier maître | Format | Contenu | Règle |
|---|---|---|---|
| Wordmark horizontal | SVG + PNG transparent 1200 x 400 | le nom écrit, version colorée ET négative (blanc) | lisible à 120 px de large |
| Symbole ou initiale | SVG + PNG 1024 x 1024 | un seul signe, centré, 12 % de marge | lisible à 32 px, en noir et blanc (`--logo`) |
| Profil rond | PNG 800 x 800, sujet dans le disque central | symbole sur aplat de la couleur de marque | pas de texte fin |
| Palette | liste de HEX | 2 de marque + 2 neutres + 1 d'action | chaque paire mesurée par `--contraste` |
Tout le pack se dérive de ces 4 fichiers ; un fichier de plateforme sans ces maîtres est refait à la main à chaque changement. Le graphiste cède par écrit ses droits avant tout usage (`logo-couleurs.md` §4).

## 2. Tailles par plateforme (une ligne = un fichier à livrer)
| Plateforme | Fichier | Taille | Format | Marge de sécurité | Étiquette |
|---|---|---|---|---|---|
| Shopify | favicon | 32 x 32 affiché (fournir 512 x 512 carré) | PNG | symbole seul | VÉRIFIÉ (help.shopify.com : 16 ou 32 px idéal, réduit à 32 px, 28/11/2026) |
| Shopify | logo de marque (Paramètres > Marque) | au moins 512 x 512 | PNG ou SVG | 10 % | ESTIMÉ (extrait d'aide, 29/11/2026) |
| Shopify | logo d'en-tête et logo du paiement | horizontal, fond transparent, hauteur affichée réglée dans le thème et l'éditeur de paiement | PNG ou SVG | 5 % | HYPOTHÈSE sur la taille ; réglage à constater |
| Shopify | image de partage d'un lien | 1 200 x 630 (ou 1 200 x 628) | JPG ou PNG | texte dans les 80 % centraux | ESTIMÉ (convention Open Graph ; page d'aide sans taille, 29/11/2026) |
| Instagram | photo de profil | 320 x 320 au moins ; fournir 800 x 800 | JPG ou PNG | sujet dans le disque central | ESTIMÉ (guides tiers, 28/11/2026) |
| TikTok | photo de profil | 200 x 200 au moins ; fournir 800 x 800 | JPG ou PNG | idem | ESTIMÉ (guides tiers) ; aucune bannière de profil |
| Facebook | photo de profil | 170 x 170 affiché sur ordinateur ; fournir 800 x 800 | JPG ou PNG | disque central | ESTIMÉ |
| Facebook | couverture | environ 851 x 315 au moins ; fournir 1 640 x 624 | JPG | coin bas gauche masqué par le profil : ni texte ni produit | ESTIMÉ |
| YouTube | photo de chaîne | affichée à 98 x 98 ; fournir 800 x 800, moins de 15 Mo | JPG ou PNG | disque central | ESTIMÉ (extrait de l'aide YouTube, 29/11/2026) |
| YouTube | bannière | 2 560 x 1 440 (minimum 2 048 x 1 152, 6 Mo au plus) | JPG ou PNG | contenu dans la bande centrale ~1 546 x 423 (1 235 x 338 au minimum) | ESTIMÉ (guides tiers citant l'aide, 29/11/2026) |
| Pinterest | profil | 165 x 165 affiché ; fournir 800 x 800 | JPG ou PNG | disque central | ESTIMÉ (connaissance d'opérateur, non rouvert) |
| E-mail | en-tête | 600 px de large affichés ; fournir 1 200 x 400 (retina) | PNG | 5 % | ESTIMÉ |
| E-mail | signature | 150 à 200 px de large ; fournir 400 x 133 | PNG | texte réel à côté, jamais une image seule | ESTIMÉ |
| Colis | sticker rond | diamètre 4 à 5 cm ; vecteur | SVG puis export imprimeur | 3 mm de fond perdu, demandé à l'imprimeur | ESTIMÉ |
Plateformes non listées (X, LinkedIn, Snapchat, WhatsApp Business, Google Business Profile, boutiques de marché) : INCONNU ici ; lire l'aide de la plateforme le jour où le compte s'ouvre, et ajouter la ligne au tableau avec sa date. Un format qui n'existe pas sur le réseau (bannière TikTok, couverture Instagram) n'est jamais demandé.

## 3. Noms de fichiers (un seul schéma pour tout le pack)
`<marque>_<usage>_<largeur>x<hauteur>.<ext>`, tout en minuscules, sans accent ni espace : `plixo_profil-rond_800x800.png`. `python scripts/controle_marque.py --pack <marque>` imprime la liste type du bon de commande (10 fichiers, tailles de fabrication) ; les tailles d'affichage et de marge viennent du tableau ci-dessus. La marque est écrite dans MARQUE.md §11 ligne par ligne : fichier, taille, étiquette, état, par qui.

## 4. Brief à envoyer au producteur de fichiers (copier-coller)
> Marque : <nom>. Produit : <mot du client>. Cible et ton : <ligne de l'étude et de MARQUE.md §7>. Livrer : les 4 fichiers maîtres du §1, puis les fichiers du tableau §2 aux tailles de la colonne « Fournir » (ou de la colonne « Taille » si elle est seule). Palette : <HEX>, texte sur fond au moins 4,5:1. Polices : <deux noms, licence jointe>. Formats : SVG pour les logos, PNG pour tout élément transparent, JPG pour les photos et couvertures. Espace colorimétrique sRGB. Poids : moins de 1 Mo par fichier sauf la bannière. Noms : schéma `<marque>_<usage>_<largeur>x<hauteur>.<ext>`. Droits : cession écrite des droits d'auteur sur tous les fichiers. Livrer aussi la version négative du wordmark et un rognage à 32 px du symbole.

## 5. Contrôle de réception (par l'agent, 10 minutes)
- [ ] Chaque fichier a la bonne taille (en pixels, vérifiée) et le bon format ; poids sous la limite de la plateforme.
- [ ] `python scripts/controle_marque.py --logo <symbole.png>` : lisible à 32 px et 16 px, sur fond clair et foncé.
- [ ] Chaque paire de couleurs : `--contraste <texte> <fond>` à 4,5:1 ou plus ; bouton d'achat sur blanc à 3:1 ou plus.
- [ ] Les profils rognés en rond gardent le sujet entier ; la couverture Facebook ne cache rien sous le coin masqué ; la bannière YouTube garde le texte dans la bande centrale.
- [ ] Même nom, même orthographe, même couleur dominante sur chaque fichier (test des 6 écrans, `pack-lancement.md` §3).
- [ ] Droits : cession écrite reçue ; polices avec licence d'usage commercial ; aucun modèle de plateforme ni logo d'IA déposé en figuratif (`logo-couleurs.md` §4).
- [ ] État écrit en MARQUE.md §11 : fait, à refaire, ou « accord demandé le <date> ».
