# Textes en allemand (Allemagne, Autriche) et encadrés légaux par pays

Version 0.9.0, 2026-11-29. Textes originaux écrits pour ce skill (anti-copie). À charger dès qu'une boutique écrit à des clients en allemand, et pour tout e-mail de confirmation (A1) ou de rétractation hors de France. Complète `flows-pret-a-coller.md` (FR, EN) et `sav-scripts-pret-a-coller.md` (FR, EN) : même ordre des idées, mêmes règles d'emploi (§0 de chacun), mêmes `<A_REMPLIR>`. Textes écrits par l'agent, PAS relus par un natif : relecture par un germanophone natif avant activation, à demander par le propriétaire (HYPOTHÈSE de qualité tant qu'elle n'est pas faite). Vouvoiement (Sie) par défaut ; « du » seulement si MARQUE.md §7 le dit. Revérifier les règles le 2027-05-29.

## 1. Encadré du droit de rétractation, par pays (en tête de A1 et de A1c)
| Pays | Texte de référence | Ce que A1 contient en plus de la liste de `flows-email.md` (A1) | Exception à connaître |
|---|---|---|---|
| France | Code de la consommation, L.221-5, L.221-13, formulaire type de l'annexe à l'art. R221-1 (Légifrance) | voir `flows-email.md` (liste VÉRIFIÉ) | biens descellés après livraison qui ne peuvent être renvoyés pour des raisons d'hygiène ou de protection de la santé (L.221-28) : ESTIMÉ, à relire |
| Royaume-Uni | Consumer Contracts (Information, Cancellation and Additional Charges) Regulations 2013 (legislation.gov.uk) ; Consumer Rights Act 2015 | 14 jours à compter de la livraison ; modèle d'information et formulaire de rétractation des annexes du texte ; droit de rejet d'un bien défectueux sous 30 jours | même exception d'hygiène pour un bien scellé (cosmétique, sous-vêtement) ouvert après livraison, à écrire AVANT l'achat sur la page, jamais découverte au retour : ESTIMÉ, texte à relire |
| Allemagne | BGB § 312g, § 355 et suivants ; modèle d'information (Muster-Widerrufsbelehrung) et formulaire (Muster-Widerrufsformular) de l'EGBGB, annexes 1 et 2 ; bouton de rétractation en ligne (§ 356a BGB) depuis le 19/06/2026 | Widerrufsbelehrung complète et Muster-Widerrufsformular dans l'e-mail ou en PDF joint ; lien vers le bouton de rétractation | exception d'hygiène (§ 312g Abs. 2 Nr. 3 BGB) ; une Widerrufsbelehrung fausse ou absente prolonge le délai jusqu'à 12 mois et 14 jours et attire les avertissements payants (Abmahnung) : ESTIMÉ, gesetze-im-internet.de à relire |
| Autriche | FAGG (loi sur la vente à distance) §§ 11 à 18 et son modèle (ris.bka.gv.at) | information et formulaire du modèle autrichien (pas celui de l'Allemagne, même s'il se ressemble) | exception d'hygiène prévue aussi : ESTIMÉ, à relire |
| États-Unis | pas de droit fédéral de rétractation pour la vente en ligne ; règles d'État et politique de la boutique | la politique de retour de la boutique, telle qu'écrite dans OFFRE.md | FTC : livrer dans le délai annoncé ou proposer l'annulation (Mail Order Rule) : ESTIMÉ |
Règle : le texte légal se recopie depuis la source officielle du pays le jour de l'écriture (date dans le rendu) ; l'agent ne le traduit jamais d'une autre langue.

## 2. Consentement et pied légal en Allemagne et en Autriche
- **Double opt-in** pour toute adresse de prospection (inscription, case du paiement) : case non pré-cochée, puis e-mail de confirmation (modèle D0 ci-dessous), preuve gardée (date, heure, adresse IP, texte de la case). Allemagne : UWG § 7 et jurisprudence de la Cour fédérale (BGH, 10/02/2011, I ZR 164/09) ; Autriche : TKG 2021 § 174 (ESTIMÉ, textes à relire). `scripts/retention.py flows` refuse un flow `consentement` actif sans `double_opt_in: true` quand `marche` vaut DE ou AT.
- **Paiement ou panier abandonné** : en Allemagne et en Autriche, la personne n'a pas acheté, l'exception du client existant ne joue pas ; sans double opt-in confirmé, le flow reste ÉTEINT (risque de mise en demeure entre concurrents : ESTIMÉ).
- **Client existant** (Allemagne, UWG § 7 Abs. 3) : produits analogues, adresse obtenue à la vente, opposition offerte à la collecte ET dans chaque e-mail (ESTIMÉ).
- **Pied légal à coller** (marketing) : « Sie erhalten diese E-Mail, weil Sie sich für unseren Newsletter angemeldet und Ihre Anmeldung bestätigt haben. Abmelden: <LINK>. Impressum: <A_REMPLIR : Firma, Rechtsform, Anschrift, Vertretungsberechtigte, Registergericht und -nummer, USt-IdNr., E-Mail> » (mentions : `expert-ecom/references/identite-par-pays.md`).
- **Royaume-Uni** (PECR) : consentement, ou « soft opt-in » pour un client ou une personne en négociation d'achat, produits similaires, refus offert à la collecte et dans chaque message (ESTIMÉ, ico.org.uk à relire) ; pied : celui de `flows-pret-a-coller.md` §0.6 avec nom légal, numéro Companies House et adresse.

## 3. Flows en allemand (même ordre, mêmes délais que `flows-pret-a-coller.md`)
**D0. Confirmation d'inscription (double opt-in, transactionnel, délai 0)** — Betreff 1: « Bitte bestätigen Sie Ihre Anmeldung » · Betreff 2: « Nur noch ein Klick » · Vorschau: « Ohne Bestätigung senden wir Ihnen nichts. »
> Guten Tag <Vorname>,
> bitte bestätigen Sie, dass Sie E-Mails von <Marke> erhalten möchten: <BESTÄTIGUNGSLINK>.
> Wenn Sie sich nicht angemeldet haben, ignorieren Sie diese E-Mail einfach; Sie erhalten dann keine weiteren Nachrichten.

**A1b. Versandbestätigung (transactionnel)** — Betreff 1: « Ihre Bestellung <Nummer> ist unterwegs » · Betreff 2: « Versendet: hier können Sie Ihr Paket verfolgen » · Vorschau: « Voraussichtliche Lieferung zwischen <Datum min> und <Datum max>. »
> Guten Tag <Vorname>,
> Ihre Bestellung wurde versendet. Sendungsverfolgung: <TRACKING-LINK>.
> Voraussichtliche Lieferung: zwischen <Datum min> und <Datum max> (Werktage). Die Sendungsverfolgung kann bis zu <A_REMPLIR : 24 bis 48> Stunden brauchen, bis sie aktualisiert wird.
> Fragen? Antworten Sie einfach auf diese E-Mail; wir melden uns innerhalb von <A_REMPLIR : 24> Stunden an Werktagen.
> <Signatur MARQUE.md>

**A2. Noch unterwegs (transactionnel)** — Betreff 1: « Ihr Paket ist noch unterwegs: der aktuelle Stand » · Betreff 2: « Kurzes Update zu Ihrer Lieferung »
> Guten Tag <Vorname>,
> Ihr Paket ist noch nicht angekommen, liegt aber im angekündigten Zeitraum (bis <Datum max>). Letzter Status: <STATUS> (<Datum>). Sendungsverfolgung: <LINK>.
> Ist es am <Datum max> noch nicht da, antworten Sie auf diese E-Mail: Wir kümmern uns darum und schlagen Ihnen innerhalb von <A_REMPLIR : 24> Stunden an Werktagen eine Lösung vor.

**A3. Abgebrochener Kauf (marketing, double opt-in confirmé seulement ; 1 h puis 25 h)**
1 (1 h) — Betreff: « Ihre Bestellung ist noch nicht abgeschlossen » / « <Vorname>, es fehlt nur noch ein Schritt » · Vorschau: « Ihre Auswahl ist gespeichert. »
> Guten Tag <Vorname>,
> Sie haben <Produkt> ausgewählt, die Zahlung wurde aber nicht abgeschlossen. Ihre Auswahl ist gespeichert: <LINK>.
> Noch unsicher? Die Frage, die uns am häufigsten gestellt wird: <A_REMPLIR : Einwand Nr. 1 der Zielgruppenstudie, Antwort in 2 Sätzen, mit Beleg>.
> Lieferung: <Lieferzeit>. Rücksendung: <SICHERE FORMULIERUNG aus sav-retours-litiges.md §3, übersetzt und geprüft>.
2 (25 h) — Betreff: « Noch eine Frage vor der Bestellung? » / « <Produkt>: was unsere Kunden sagen »
> Guten Tag <Vorname>,
> <BELEG: Bewertung eines Käufers DIESES Shops, mit Zustimmung, oder gemessene Tatsache>.
> Ihr Warenkorb ist noch da: <LINK>. Wenn Sie etwas zögern lässt (Größe, Lieferzeit, Material), antworten Sie hier: Ein Mensch liest Ihre Nachricht.
> <A_REMPLIR : Rabatt aus OFFRE.md « Relances » oder diesen Satz löschen>

**A6. Willkommen (double opt-in confirmé ; 0 h puis 49 h)**
1 — Betreff: « Willkommen bei <Marke> » / « So funktioniert <Marke> » · Vorschau: « Drei Dinge, die Sie vor der Bestellung wissen sollten. »
> Guten Tag <Vorname>,
> danke für Ihre Anmeldung. Drei Dinge über <Marke>:
> 1. Was wir verkaufen und für wen: <A_REMPLIR : ein Satz aus der Studie>.
> 2. Wie wir liefern: <gemessene Lieferzeit>, mit Sendungsverfolgung.
> 3. Wenn es nicht passt: <SICHERE FORMULIERUNG Rücksendung>.
> Zum Sortiment: <LINK>. Abmelden können Sie sich jederzeit (Link unten).
2 (49 h) — Betreff: « Die Frage, die wir am häufigsten hören »
> Guten Tag <Vorname>, die meisten Kunden fragen sich: <Einwand Nr. 1>. Kurz gesagt: <Antwort + Beleg>. <LINK PRODUKT oder FAQ>.

**A4. Nach dem Kauf (client existant)** — Betreff: « So haben Sie lange Freude an <Produkt> » / « 3 Tipps für den Start »
> Guten Tag <Vorname>, Ihr <Produkt> ist angekommen. Damit es lange hält: <TIPP 1 geprüft>, <TIPP 2 geprüft>, <TIPP 3 geprüft>. Ein Problem bei der Lieferung? Antworten Sie hier, bevor Sie etwas zurücksenden.

**A5. Bewertung (client existant ; même message pour tous)** — Betreff: « Ihre Meinung hilft uns und den nächsten Kunden » / « Wie gefällt Ihnen <Produkt>? »
> Guten Tag <Vorname>, Sie nutzen <Produkt> seit einigen Tagen. Erzählen Sie uns in einer Minute, wie es Ihnen gefällt: <LINK BEWERTUNG>. Wir veröffentlichen alle Bewertungen, gute wie weniger gute. <HINWEIS ZUR PRÜFUNG DER BEWERTUNGEN aus der Rechtsseite>. Ein Problem? Schreiben Sie uns zuerst an <Kontakt>, wir finden eine Lösung.

## 4. Réponses SAV en allemand (cas de `sav-scripts-pret-a-coller.md`, même numéro)
**1. Wo ist mein Paket** — Guten Tag <Vorname>, Ihre Bestellung vom <Datum> ist unterwegs: <Status>, zuletzt aktualisiert am <Datum>. Sendungsverfolgung: <Link>. Der angekündigte Lieferzeitraum läuft bis <Datum max>; ist das Paket dann nicht da, antworten Sie auf diese Nachricht und wir schlagen Ihnen innerhalb eines Werktags eine Lösung vor.
**2. Verspätung** — Guten Tag <Vorname>, Sie haben recht: Ihr Paket sollte bis <Datum max> ankommen, und das ist nicht passiert. Letzter Status: <Status>. Neue Schätzung: <Datum> (oder: wir kennen noch kein neues Datum). Sie können wählen: weiter warten oder eine vollständige Erstattung: <A_DÉCIDER>. Ohne Antwort verfolgen wir das Paket weiter und schreiben Ihnen am <Datum>.
**6. Beschädigt oder nicht wie beschrieben** — Guten Tag <Vorname>, das tut uns leid; so soll keine Lieferung ankommen. Können Sie uns ein Foto des Artikels und der Verpackung schicken? Danach schlagen wir Ihnen vor: <A_DÉCIDER : Ersatz, Erstattung, ohne Rücksendung wenn diese mehr kostet als der Artikel>.
**7. Größe, Passform oder Produktfrage n°1 de l'étude** — Guten Tag <Vorname>, danke für Ihre Nachricht. An unserem gemessenen Muster entspricht <Größe oder Merkmal> <Maße>. Nach Ihren Angaben (<Angaben des Kunden>) empfehlen wir <Größe oder Lösung>. Möchten Sie lieber zurücksenden, so geht es: <Link oder Widerruf>.
**8. Widerruf oder Rücksendung** — Guten Tag <Vorname>, wir haben Ihren Widerruf vom <Datum> erhalten. So geht es weiter: 1) <Schritt des Kunden>, 2) Rücksendeadresse: <Adresse>, 3) Rücksendekosten: <wer zahlt, laut AGB und Widerrufsbelehrung>, 4) Erstattung innerhalb von 14 Tagen nach Eingang des Widerrufs; wir dürfen sie zurückhalten, bis die Ware bei uns ist oder Sie den Versand nachweisen. Bitte bewahren Sie den Versandbeleg auf.
**11. Zoll oder Steuer bei Lieferung verlangt** — Guten Tag <Vorname>, danke für den Hinweis. Laut unserer Bestellbestätigung waren <Zoll und Steuern im Preis enthalten / nicht enthalten, Satz aus OFFRE.md>. Schicken Sie uns bitte das Foto des Zahlungsbelegs; wir antworten bis <Datum> mit <A_DÉCIDER : Erstattung des Betrags oder Erklärung>.
Règles : prénom ou « Guten Tag » sans prénom si inconnu ; jamais « Sehr geehrte Damen und Herren » quand le nom est connu ; signature = prénom + marque.

## 5. Contrôle de collage (allemand)
- [ ] Relu par un natif, ou marqué « non relu par un natif » dans le rendu et le flow ÉTEINT.
- [ ] DE ou AT : `double_opt_in: true` sur chaque flow `consentement` du JSON, D0 actif avant tout autre flow marketing.
- [ ] Widerrufsbelehrung et formulaire recopiés du modèle officiel du pays (Allemagne ou Autriche), datés.
- [ ] Impressum dans le pied, identique au site (`expert-ecom/references/identite-par-pays.md`).
