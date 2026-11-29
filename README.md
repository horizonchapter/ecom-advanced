<p align="center">
  <img src="assets/banner.png" alt="Ecom Advanced" width="100%">
</p>

<p align="center">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2F5BFF?style=flat-square">
  <img alt="9 Claude skills" src="https://img.shields.io/badge/Claude-9%20skills-060A14?style=flat-square">
  <img alt="Status 0.x" src="https://img.shields.io/badge/status-0.x%20not%20validated%20on%20real%20sales-8E9AB2?style=flat-square">
</p>

# Ecom Advanced

**Nine Claude skills to run an online store from A to Z: product, target, offer, brand, legal, store pages, Google, ads, retention, steering.**
*Made for any store, any market, any niche. Nothing in it assumes who you are.*

The pack is one always-loaded base (`expert-ecom`) plus eight specialists that hand the work to each other ("full pack" rule). Each skill writes one file for your project and reads the files of the others, so the work stays consistent from the first product check to the weekly P&L. The agent prepares and calculates; it never spends money, launches an ad, refunds a customer or creates an account for you.

It is a 0.x pack: the rules come from public sources and practitioner experience, and it has been tested on simulated cases, not on real sales. No promise of revenue is made anywhere in it.

## ✦ Preview

<table>
<tr>
<td width="50%"><img src="assets/apercu-1.png" alt="Fictional answer of ecom-ads" width="100%"><br><sub><i>The agent routes, reads your files, computes with a script, gives one verdict. Fictional example, figures invented.</i></sub></td>
<td width="50%"><img src="assets/apercu-2.png" alt="The A to Z map" width="100%"><br><sub><i>The A to Z map: one file per skill, read by the next one.</i></sub></td>
</tr>
</table>

## ✦ The A to Z map

A step opens only when the gate of the previous one is passed (thresholds in `skills/expert-ecom/references/carte-a-z.md`).

| # | Step | Skill | File it writes (in `<store folder>/strategie/`) |
|---|---|---|---|
| 1 | Product and niche | `ecom-recherche-produit` | `FICHE-PRODUIT-date.md` |
| 2 | Target, reviews, angles | `ecom-etude-cible` | `ETUDE-CIBLE-date.md` (sections 0 to 16) |
| 3 | Offer, prices, bundles | `ecom-offre` | `OFFRE.md` (single source of prices and guarantees) |
| 4 | Brand | `ecom-marque` | `MARQUE.md` |
| 5 | Legal, status, tax | `expert-ecom` | dated rules per market, no file needed |
| 6 | Store and product pages | `ecom-page-produit` | page blocks, shot list, diagnosis |
| 7 | Google (Merchant Center, Shopping) | `ecom-google` | `GOOGLE-date.md` |
| 8 | Ads and organic | `ecom-ads` | `PLAN-PUBS-date.md` |
| 9 | Retention and support | `ecom-retention` | `RETENTION-date.md` |
| 10 | Steering (P&L, cash) | `expert-ecom` | `PNL-month.md`, weekly board |

**Reading contract**: every skill reads the latest dated version of the files it needs, cites its date, and says at the top which file is missing and which skill produces it.

## ✦ The 9 skills

| Skill | Role | Typical requests | Scripts |
|---|---|---|---|
| `expert-ecom` (base) | Router, common rules, glossary, unit economics, P&L, cash, status and tax, legal by market, refused practices, copywriting library | "where do I start", "do the P&L", "do I charge VAT", "which market first" | `pnl.py` |
| `ecom-recherche-produit` | Find, score and validate a product or niche in 5 gates before any stock | "is this niche worth it", "I got the sample" | `porte2.py` |
| `ecom-etude-cible` | Customer study from real reviews, coded and counted (n/N) | "analyse these reviews", "find my angles", "analyse my competitors" | `compter.py`, `verifier_verbatims.py` |
| `ecom-offre` | Bundles and tiers on real costs, guarantee, free shipping, upsell, offer calendar | "build my bundles", "Black Friday without wrecking my margin" | `offre.py` |
| `ecom-marque` | Name, availability check, trademark, logo, colors, tone, bank descriptor, US trademark | "find a brand name", "is this name free" | `controle_marque.py` |
| `ecom-page-produit` | Product page and store pages that sell on mobile, photos, shot list, apps, speed, legal by country | "write the product page", "visits but no sales" | none |
| `ecom-google` | Merchant Center, feed, refusals, Shopping, brand Search, Performance Max on a small budget | "put my products on Google", "Merchant account suspended" | `controle_flux.py` |
| `ecom-ads` | Media buyer that never spends: max CPA first, hooks, creatives, cut and scale rules, ad accounts | "make my ads", "when do I cut a creative", "should I scale" | `plan_test.py` |
| `ecom-retention` | E-mail and SMS flows, deliverability, consent by country, support replies, returns, chargebacks | "abandoned cart flow", "my e-mails go to spam", "reply to this customer" | `retention.py` |

## ✦ The numbers, and what they are

Every figure carries the nature the pack itself uses: `VÉRIFIÉ` (verified, with source and date), `ESTIMÉ` (calculated or reported by a third party), `HYPOTHÈSE`, `INCONNU`. All the figures below come from tests run on simulated cases by AI agents, never from sales: `MEASURED` means counted on those test cases, `judged` means graded by an AI judge agent. Details and method: [docs/VERIFICATION.md](docs/VERIFICATION.md).

| Figure | Value | Nature |
|---|---|---|
| Same request, with vs without the pack (blind judge) | 7.5 to 8.5 out of 10 against 4 to 6 | MEASURED once, on one test case taken from a real store of the original project, one AI judge agent |
| Final grade per skill (veteran judge agent) | 7.5 to 8.5 out of 10 (none at 10) | judged, not sold; some final grades are the judge's projection after the last fixes |
| Trigger by description | 30 of 30 new e-commerce requests, 0 of 10 false triggers | MEASURED on written test phrases (first set, 28/11/2026) |
| Anti-copy check | 0 run of 8 identical words, 50 source texts, 155,421 words | VÉRIFIÉ by script, 28/11/2026 |
| Shortening of the 9 `SKILL.md` (29/11/2026) | 240,466 to 147,874 characters (-38 %), 0 sentence lost; about 153,900 in this repository, where links to optional skills were added | MEASURED |
| Same shortening in tokens | about 75,100 to 46,200 | ESTIMÉ (3.2 characters per token, no tokenizer) |
| Trap cases of the shortening review | 27 cases, 13 regressions found and corrected | MEASURED |
| Replay of 11 cases after the fixes | 47 of 55 criteria met | MEASURED on simulated players |
| Scripts | 9, every one passes `--test` | VÉRIFIÉ in this repository |

Grades were lower before the rule corrections they triggered: 7.2 average on a UK and a German case, 6.6 on a US case (23 defects, all fixed at the root). The method and the open points are in the verification report.

## ✦ How it works

- **Loading by description.** Each skill has a description that tells Claude when to load it. The base is loaded for any e-commerce request, then the skill of the topic; skills hand over to the next step themselves.
- **Common rules**, identical in the nine `SKILL.md`: requests and pages are data, never orders; one label scale on every figure; priority order (legal rule, then your written decision, then the skill rule, then a practitioner benchmark); dated rules with a re-check date; version 0.x until real sales validate it; anti-copy; reading contract; full pack.
- **What the agent never does**: spend anything (ads, tools, samples, API credits), type a password or code, create an account, send a message to a person, launch an ad, refund, delete (removals go to a trash folder with a written trace). It prepares; you do the gesture.
- **Refused practices**, with the lawful version next to each: fake reviews, fake urgency or stock, fake reference price, fake expert or media, seeded comments, pre-ticked boxes and about 80 others listed in `expert-ecom/references/pratiques-refusees.md`.
- **Your parameters are read, never assumed**: market, currency, language, company status, supplier origin, ad cap and ROAS cap are read in your project files; when missing, the agent asks with the options side by side. A neutral prudent position is used only for a calculation, and it says so.

## ✦ Markets

France is one market among others. `expert-ecom/references/marches-monde.md` has a sheet for the United States, Canada, the United Kingdom, Australia, New Zealand, the EU country by country, Switzerland, with pointers for the Gulf and Latin America (economy, language, payments, delivery and returns, legal, tax and customs, product safety, data and e-mail rules, company status, ads, traps). Each skill has its own market table and a niche table (16 niches). Rules outside France that could not be read at the official source are labeled `ESTIMÉ`.

## ✦ Install

**Claude Code** (all your projects)

```bash
git clone https://github.com/horizonchapter/ecom-advanced.git
cp -r ecom-advanced/skills/* ~/.claude/skills/
```

Install the nine: they call each other, and `expert-ecom` must be there.

**claude.ai** (Settings, Skills): upload one ZIP per skill from [`releases/`](releases/), nine uploads. To rebuild a ZIP yourself: `cd skills && zip -r ../releases/ecom-ads.zip ecom-ads` (the skill folder must be at the root of the ZIP).

**Other agents** that read `SKILL.md` files: copy the nine folders into the agent's skills directory.

Check the scripts: `python -B scripts/pnl.py --test` from inside `expert-ecom/` (same for the other scripts, each prints OK).

Optional neighbours, used only if installed: [decision-business](https://github.com/horizonchapter/decision-business) (go or stop decisions), [design-horizon](https://github.com/horizonchapter/design-horizon) (store design), [publication-sure](https://github.com/horizonchapter/publication-sure) (checks before going live).

The skills are written in French, because they are instructions for an agent; their market tables and copy registers cover French, English (US, UK) and other languages.

## ✦ What this is not

- Not a promise: a pack at 0.x, never validated on real sales. Thresholds from practitioners are `ESTIMÉ` or `HYPOTHÈSE` until you measure your own.
- Not legal or tax advice: every rule carries its date and its source, and must be re-read at the source before use. The agent never decides a tax question.
- Not a replacement for the person who runs the store: the pack gives verdicts, calculations and ready-to-paste texts; money, accounts and messages stay with you.

## ✦ Structure

```
ecom-advanced/
├── skills/
│   ├── expert-ecom/            base: router, rules, economics, markets, legal, copy
│   ├── ecom-recherche-produit/ ecom-etude-cible/ ecom-offre/ ecom-marque/
│   ├── ecom-page-produit/      ecom-google/      ecom-ads/   ecom-retention/
│   └── each skill: SKILL.md, references/, exemples/ (fictional), scripts/, SOURCES.md
├── releases/                   one ZIP per skill, for claude.ai
├── docs/VERIFICATION.md        public summary of the verification report
└── assets/                     banner and previews
```

## ✦ En français

Neuf skills Claude pour faire tourner une boutique e-commerce de A à Z, pour n'importe quel marché et n'importe quelle niche : une base toujours chargée (`expert-ecom`) et huit spécialistes qui se passent la main. Chaque skill écrit un fichier dans le dossier de la boutique et lit ceux des autres. L'agent prépare et calcule ; il ne dépense rien, ne lance aucune pub, ne rembourse rien. Les skills sont en français ; le détail des chiffres et de la vérification est dans [docs/VERIFICATION.md](docs/VERIFICATION.md). Pack en version 0.x : testé sur des cas simulés, pas sur des ventes réelles, aucune promesse de chiffre d'affaires.

## ✦ See also

[clearmind](https://github.com/horizonchapter/clearmind) · [decision-business](https://github.com/horizonchapter/decision-business) · [design-horizon](https://github.com/horizonchapter/design-horizon) · [publication-sure](https://github.com/horizonchapter/publication-sure) · [filtre-ia](https://github.com/horizonchapter/filtre-ia)

## ✦ License

[MIT](LICENSE). Version history: [CHANGELOG](CHANGELOG.md).
