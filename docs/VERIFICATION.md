# Verification report (public summary)

What was checked in the pack before publication, how, and what is still open. Every test below was run by AI agents on written or simulated cases. **No real sale has validated any threshold.** Labels used in the pack: `VÉRIFIÉ` (verified, with source and date), `ESTIMÉ` (calculated, or reported by a third party without proof), `HYPOTHÈSE`, `INCONNU`.

## 1. Method in short

| Check | How | Who |
|---|---|---|
| Quality with and without the pack | the same request answered by an agent with the skill and by an agent without it, graded blind out of 10 | an AI judge agent |
| Final grade per skill | a "veteran" judge agent (e-commerce operator profile) reads and plays the skill, then grades it out of 10 | an AI judge agent |
| Triggering | new e-commerce requests, and requests that are not e-commerce, checked against the skill descriptions | scripted check |
| Genericity | 3 fictional products (a 34 EUR serum, a 39 EUR dog harness, a 149 EUR lamp), 3 requests each | an AI agent that did not write the pack |
| Market generality | a US case (LLC, English, pet niche, 29 USD bowl, 4 requests), a UK case (Ltd, 24 GBP) and a German case (GmbH, 29 EUR) played on five skills | an AI agent that did not write the pack |
| Anti-copy | script comparing runs of identical consecutive words between the skills and the written material they were built from | scripted check |
| Coherence | script checking shared blocks, cross-file links, descriptions under 1,024 characters | scripted check |
| Scripts | `--test` of the 9 scripts | scripted check |
| Shortening review (29/11/2026) | 27 trap cases, then a word-by-word comparison old and new `SKILL.md`, then a replay | a different agent than the author |

## 2. Results by skill

| Skill | Final grade /10 | Shortening review (trap criteria met) | `SKILL.md` characters before, after |
|---|---|---|---|
| expert-ecom | 8.5 | 13 of 14 | 23,583 to 17,485 |
| ecom-offre | 8.5 | 11 of 15 | 22,841 to 17,095 |
| ecom-page-produit | 8.5 | 11 of 15 | 25,311 to 16,170 |
| ecom-ads | 8.5 | 12 of 15 | 27,238 to 17,005 |
| ecom-recherche-produit | 8 | 15 of 15 | 36,213 to 16,688 |
| ecom-marque | 8 | 13 of 15 | 24,791 to 16,604 |
| ecom-google | 8 | 11 of 15 | 31,167 to 15,524 |
| ecom-retention | 8 | 11 of 15 | 27,812 to 16,193 |
| ecom-etude-cible | 7.5 | 14 of 15 | 21,510 to 15,110 |

No skill reaches 10, for one common reason: no real sale validates the thresholds, which stay `ESTIMÉ` or `HYPOTHÈSE`. Grades are those of the final verification, after the corrections described below.

## 3. Figures

| Figure | Value | Nature |
|---|---|---|
| Same request, with vs without the pack | 7.5 to 8.5 out of 10 against 4 to 6 | MEASURED once, on one test case taken from a real store of the original project, one judge agent |
| Triggering by description | 30 of 30 new e-commerce requests, 0 of 10 false triggers | MEASURED on written test phrases (first set, 28/11/2026) |
| Anti-copy | 0 run of 8 or more identical words; 50 source texts, 155,421 words | VÉRIFIÉ by script, 28/11/2026 |
| Coherence check | 0 defect | VÉRIFIÉ by script |
| Final review of the pack (28/11/2026) | GO: 0 blocking, 0 important, 3 minor (all handled) | judged by an AI reviewer |
| `SKILL.md` size, 9 skills together | 240,466 to 147,874 characters (-38 %) | MEASURED (29/11/2026) |
| Same, in tokens | about 75,100 to 46,200 | ESTIMÉ (3.2 characters per token, no tokenizer) |
| Content kept by the shortening | 0 sentence lost (the detail moved to `references/`) | VÉRIFIÉ by script |
| Trap cases, shortening review | 27 cases (3 per skill), 13 regressions found and corrected | MEASURED |
| Replay of 11 cases, binary grading | 47 of 55 criteria met; 10 of the 13 watched criteria met | MEASURED on simulated players |
| Scripts | 9 scripts, all pass `--test` (examples of checks: `pnl.py` 15 groups, `offre.py` 79, `plan_test.py` 52) | VÉRIFIÉ |

## 4. What the tests found and what was done

- **Genericity (3 fictional products).** Defects: caps and defaults inherited from a single project were written as universal rules (ad cap, ROAS cap, one country, one supplier origin); product types missing (cosmetics, pet equipment, electrical items). Fix: all parameters are now read in the user's project files, missing ones are asked or shown side by side, and a product-type table was added to every skill. Grades before the fix: expert-ecom 7, recherche-produit 6, offre 6.5, page-produit 8, ads 7.5.
- **US case.** Average 6.6 before the fix. Defects included a crash of the unit command of `pnl.py`, `porte2.py` ignoring percentage duties, and a script printing the wrong currency. 23 defects were corrected at the root. Result: market sheets for the US, Canada, UK, Australia, New Zealand, the EU, Switzerland, scripts that handle currency, tax-on-top and percentage duties.
- **UK and German cases.** Average 7.2 on five skills before the fix. Main gap: written and tested in French first, so "other country" was a table of benchmarks, not a path. Eight corrections were listed (country fees in the product gate, promise-word checks by language, German flow and support templates, country identity table, feed allegation words, trust-mention check and substring counting for German compounds, brand-conflict reminder, UK and German objection files); the judge expected 8 to 8.5 after them.
- **Shortening of the nine `SKILL.md` (29/11/2026).** Aim: faster loading, same rules. The review replayed 27 trap cases; 13 criteria failed because the shortening had dropped a refusal, a threshold or a step. All 13 were put back at the top of the file, and the word-by-word comparison found a few more refusals and thresholds, also restored. No skill was rolled back.
- **Anti-copy.** The skills are reworded rules, not copies. The script found no run of 8 identical words against the source texts. A reader can check each rule at its public source in each `SOURCES.md`.

## 5. What is still open

- **No real sales.** Thresholds (cut rules, tiers, rates) come from practitioners and third-party sources. A review is planned after a first real campaign (for example 10 orders), reading cost per purchase, conversion and average basket on the store admin.
- **Some laws stay `ESTIMÉ`**: a few official pages could not be opened by the tools (some EU legal texts, some government pages answering 403, the US Federal Register, some state tax details). They carry the label and a re-check date; re-read them at the source before use.
- **Replay not perfect.** 8 of 55 criteria still failed in the replay (for example a missing reminder that your written decision overrides an A/B test result, VAT on ad spend not restated in one case, a missing pointer from the Google plan to the ads skill). They are minor wording gaps, not removed rules.
- **Conservation proof is weaker for four skills** that keep a full duplicate of the old text in `references/`: the script passes by construction, only the manual review covers what stays in `SKILL.md`.
- **Counting note.** The review report states 111 criteria met out of 129 (86 %); its per-skill denominators add up to 134. The per-skill figures above are copied as written; the total is not used in the README.
- **Public copy.** The text of this repository was generalized for publication (no personal paths, names, stores or internal tooling); the rules were kept. `SKILL.md` files are about 4 % longer than in the shortening figures because of added links to optional neighbouring skills.
- **Language of answers** is not part of the verification: the skills are written in French; in normal use an agent answers in the language of the request.

## 6. Re-run it yourself

```bash
cd skills/expert-ecom && python -B scripts/pnl.py --test
cd ../ecom-offre && python -B scripts/offre.py --test
```

Each script prints OK. The other scripts follow the same pattern (`skills/<name>/scripts/<script>.py --test`).
