# Data dictionary

All tables are UTF-8 CSV files with a header row. `id` is the record ID used throughout (S01 to S243, with gaps where duplicates were removed). 1 means yes, 0 means no, blank means not applicable or not coded.

## screening/

| File | Columns |
|---|---|
| `screening.csv` | `in_scopus`, `in_web_of_science`, `referred_to_full_text`, `exclusion_code` (final code at title and abstract, see `protocol/CODEBOOK_TITLE_ABSTRACT.md`) |
| `agreement_tables.csv` | 2 x 2 counts of referral (advance or unclear) against exclusion for the two reviewers. Sample 1 has 50 records. Sample 2 has 25 and is compared with three versions of the first reviewer's decisions |
| `exclusion_history.csv` | How the number of exclusions changed |

## search/

| File | Columns |
|---|---|
| `identification_counts.csv` | `item`, `count`, `note` |
| `known_items.csv` | `set` (benchmark or additional test), `doi`, whether indexed, whether each query retrieved it |

## fulltext/

| File | Columns |
|---|---|
| `reports.csv` | Bibliographic reference. `status`: Core, Borderline, Proposed exclusion, Late included, Late excluded. `code`: exclusion code. `study_unit`: ID that represents the unit. `study_location`: as reported in the article |
| `ai_decisions.csv` | Decisions of the two agents before they were compared, the proposal after the check, and the verdicts on checked entries. `in_random_sample` marks the 30 reports drawn at random. Verdicts for the other reports come from the later, extended check |
| `late_reports.csv` | The 14 late reports. `assessed_by` gives the type of assessor. `judgement_recorded_evidence`: logs, screen records or texts show it. `strategy_related_to_assessed_outcome`: the article itself relates the two. `delayed_measure` and `unaided_language_measure` refer to language or knowledge tests |
| `borderline_reassessment.csv` | Decisions and short reasons of agents A and B |
| `overlap_checks.csv` | 79 pairs of reports checked by AI for a shared sample |

## synthesis/ (147 main reports, AI-coded)

| File | Columns |
|---|---|
| `study_details.csv` | `design`, `level`, `n_analysed`, `skills` and `AI_types` (several values separated by a vertical bar), `tailoring` (who adapts AI use to the learner), `delayed` and `no_AI` (delayed measure, unaided language measure), `followup_page`, `allocation` |
| `strategy_evidence.csv` | One row per coded strategy: `group`, `source` of evidence, page |
| `outcome_evidence.csv` | One row per coded finding: `link`, `direction`, `source`, `location` in the article, `AI_at_assessment`, `delay` |
| `instruments.csv` | Instruments named in the articles. `strategy_measure` is 1 when the instrument measures strategies |
| `theme_membership.csv` | Which study units carry a theme finer than a strategy group. One coding pass by one agent |
| `claims.csv` | Coding statements with supporting and qualifying IDs and page numbers |

Codes in `link`: `strategy_use`, `correlate_of_strategy`, `ai_to_strategy`, `instruction_to_strategy`, `strategy_perceived_benefit`, `strategy_behaviour`, `strategy_assessed_outcome`, `ai_assessed_outcome`, `perceived_benefit_only`. They are defined in `protocol/CODEBOOK_FULL_TEXT.md`. `ai_assessed_outcome` compares AI conditions on a score and is not evidence that strategies work.

## bibliometrics/ (223 Scopus records)

| File | Columns |
|---|---|
| `keyword_incidence.csv` | `record_code` (1 to 223), `term_code` (T001 to T703) after merging of variants |
| `keyword_labels.csv` | Number of records per term. The label is given for terms in five or more records |
| `keyword_variants_plotted_terms.csv` | Raw forms merged into each of the 26 plotted terms |
| `record_flags.csv` | Year, document type, author keywords present, retracted after the search, and four flags for matching cited titles |
| `title_abstract_flags.csv` | Wording flags for the 161 reports sent to full text. No titles or abstracts are reproduced |
| `countries.csv` | Records per affiliation country, one count per country and record, 221 records with affiliation data |
| `vosviewer/` | Map and network files for the 26 terms |

`record_code` is a running number and is not linked to `id`.
