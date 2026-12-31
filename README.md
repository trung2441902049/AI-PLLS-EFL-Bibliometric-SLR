# AI-assisted language learning strategies in EFL higher education: review materials

Companion materials for a bibliometric map and a systematic review of learner strategies in AI-assisted English learning in higher education. They cover searches of 24 December 2026.

> **Status: provisional.** AI agents coded 147 of the 161 full-text reports. The authors had not verified those decisions and entries when the article was submitted. Treat every count that rests on them as provisional. Author names are left out while the article is under anonymous review.

## What is here

| Folder | Content |
|---|---|
| `protocol/` | The protocol **as conducted**, with amendments and deviations, both codebooks and the instructions given to the AI agents |
| `search/` | Queries, filters, dates, counts at each step, known-item check |
| `screening/` | Status of all 241 records with exclusion codes, agreement tables |
| `fulltext/` | The 161 reports, AI decisions, the 14 late reports, 18 borderline reports, checks for shared samples |
| `synthesis/` | Coded study details, strategies, outcome relations, instruments, theme lists, claims with report IDs and page numbers |
| `bibliometrics/` | Derived keyword matrix, cited-title and title/abstract flags, countries, VOSviewer files |
| `scripts/`, `run_all.py` | Code that rebuilds the tables, figures and checks |
| `outputs/` | The results of the last full run |
| `docs/` | Data dictionary, roles of AI and people, limits and known discrepancies |

## Run it

```bash
python -m pip install -r requirements.txt
python run_all.py            # add --skip-r if R is not installed
```

Python 3.10 or later with NumPy and Matplotlib. Base R 4 is optional. It draws Figure 2 and runs an independent check of the null model. A full run takes about two to three minutes, most of it in R. No account, download or licensed data is needed.

`scripts/checks.py` compares 86 counts recomputed from the tables with the counts printed in the article and exits with an error if one differs. It does not cover every number in the article. Many that cannot be rebuilt are listed in `docs/LIMITS_AND_DISCREPANCIES.md`.

## Where each table and figure comes from

| Article | Data | Script | Output |
|---|---|---|---|
| Table 1, database coverage | `screening/screening.csv`, `fulltext/reports.csv` | `scripts/tables.py` | `outputs/table1_database_coverage.csv` |
| Table 2, cited titles | `bibliometrics/record_flags.csv` | `scripts/tables.py` | `outputs/table2_cited_titles.csv` |
| Table 3, study characteristics | `synthesis/study_details.csv`, `fulltext/reports.csv` | `scripts/tables.py` | `outputs/table3_study_characteristics.csv` |
| Table 4, strategy groups | `synthesis/strategy_evidence.csv` | `scripts/tables.py` | `outputs/table4_strategy_groups.csv` |
| Table 5, relations | `synthesis/outcome_evidence.csv`, `synthesis/study_details.csv` | `scripts/tables.py` | `outputs/table5_relations.csv` |
| Figure 1, selection | `screening/`, `fulltext/`, `search/identification_counts.csv` | `scripts/figure1.py` | `outputs/figure1_selection.png` |
| Figure 2, keyword degree | `bibliometrics/keyword_incidence.csv`, `keyword_labels.csv` | `scripts/null_model.py`, `scripts/figure2.R` | `outputs/figure2_keyword_degree.png` |
| Agreement figures | `screening/agreement_tables.csv`, `fulltext/ai_decisions.csv` | `scripts/agreement.py` | `outputs/agreement_*.csv` |
| Sensitivity counts | `fulltext/`, `synthesis/` | `scripts/checks.py` | `outputs/sensitivity_scenarios.csv` |

The narrative cells of Tables 4 and 5 (typical actions, main limits) are not data and are not rebuilt.

## Main counts

241 records were screened and 161 reports went to full text. The core analysis has 89 reports, counted as 88 study units because two reports probably share a sample. Metacognitive strategies were coded in 76 of the 88 and a strategy was related to an assessed outcome in 11. Fourteen reports were assessed after the core had been fixed. Nine were included and are kept apart from the core.

Three units must not be mixed: a **record** is a database entry, a **report** is a publication, and a **study unit** is one or more reports on the same sample.

## What is not here

Database exports, abstracts, full texts, quotations from articles, keyword labels used in fewer than five records, completed reviewer forms and working logs. Reasons are in `NOTICE.md`. What cannot be rebuilt without them is listed in `docs/LIMITS_AND_DISCREPANCIES.md`.

## Use

No licence has been chosen yet. See `NOTICE.md` before reusing anything.
