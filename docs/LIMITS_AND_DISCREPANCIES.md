# Limits and known discrepancies

## Limits

1. **Unverified coding.** All entries in `synthesis/` come from AI coding of 147 reports. The random check of 30 reports found 14 minor and 7 major errors among 246 entries. The check was then extended. Across all 147 reports it found 174 minor and 50 major errors among 1,384 entries and added 119 entries. Errors found were corrected. Other errors may remain.
2. **Statements about single articles.** Codes and claims about a named article are provisional readings. Check the article before you rely on them or repeat them. Working notes on weaknesses of individual studies are left out of this release for that reason. `synthesis/claims.csv` keeps a few remarks on design where the count depends on them.
3. **No quality appraisal.** Counts say how often something was reported, not how strong the evidence is.
4. **Search.** The query names learner strategies and misses relevant studies that use other words (see `search/known_items.csv`).
5. **Late reports.** One reader judged each of the 11 human-read reports. One of the three AI-assessed reports had no second check, and two were read in a thesis, which can differ from the journal version. No separate author decision is recorded for S52 and S125. "Learners judge AI output" is blank for both: the two agents did not agree on S52, and S125 was not coded for it in this table.
6. **Lexical rules.** Cited titles and keywords were matched by wording. The parser of reference entries is heuristic.

## What cannot be rebuilt from this repository alone

| Item | Why | What was done |
|---|---|---|
| 223 records, 11,382 reference entries, 748 raw keyword terms, the flags in `bibliometrics/` | Licensed exports | `scripts/text_rules.py` was run on the original Scopus export on 1 January 2027. It gave the published counts and the same flags and keyword sets for all 223 records |
| 125 sources, keyword counts for writing, speaking, reading and listening (87, 20, 11, 8), 150 DOI matches and 173 distinct Web of Science records | Licensed exports | Recounted on the original exports on 1 January 2027, same values |
| 1,486 quotations located on their pages | Quotations and full texts are not public | Not repeated for this release |
| Origin of the main questionnaire (adapted 28, developed 9, adopted 7, unclear 3) | Kept only as totals | Not checked here |
| Keyword merge with 25 terms and 108 links (interval 10 to 18) | An alternative run whose merge list is not in this release | Not checked here |
| 131 advanced and 30 unclear records, 48 records excluded first and referred later, 85 early-access dates, 39 records shared by the October exploratory map and the final Scopus map, 44 records with a metacognitive title under the broad rule, 19 records found only through `regulat*` | Working files or licensed exports | Not checked here |
| Statistics quoted from single studies | They belong to the articles | Follow the page numbers in `synthesis/claims.csv` |

## Known discrepancies

1. **Strategies and scores: 11 or 12.** Twelve study units relate a strategy to a score. We located no source for the score in S42, so the article counts 11. Counting the broad total in S196 as a strategy measure would also give 12, and the group-comparison count would fall from 19 to 18.
2. **Recorded judgement of AI output: 11 or 12.** Twelve units on the "judges AI output" list also have a metacognitive strategy with recorded evidence. In S102 the recorded evidence concerns another strategy. The article counts 11. Both lists are in `synthesis/theme_membership.csv` and `strategy_evidence.csv`.
3. **S108.** The working ledger named S108 in the text of two claims on questionnaire items (RQ1-14, RQ1-15) but left it out of the ID column. It was added here, which gives the seven questionnaires that the article reports. S42 and S66, where AI checks the learner, were moved to the qualifying IDs of RQ1-14, and the two ID columns of RQ1-15 were exchanged, so that supporting IDs now show questionnaires with such an item. Three other statements (RQ2-16, RQ2-17, RQ2-24) were reworded for this release. S02 was removed from RQ2-17, and remarks on its model reporting, exposure and covariates were removed from RQ2-16 and RQ2-17. The article reports inconsistent covariate descriptions for S02.
4. **Two null models.** The Python and R versions use different algorithms. The mean simulated degree of "self-regulated learning" is 14.95 and 14.91. Both central 95% intervals run from 11 to 19, and the observed degree is 19.
5. **Interval for the last kappa.** The article gives .26 to 1.00. The exact bootstrap distribution gives .26 when resamples with undefined kappa count as zero and .27 when they are dropped. A simulated bootstrap can land on either side of a step and gave .32 in one run.
6. **S16** was first excluded for insufficient strategy data (E4). It was recoded as retracted after the journal announced the retraction. It stays in the Scopus map, and Table 2 shows the counts with and without it.
7. **Mixed samples are not treated in one way everywhere.** S223 was excluded because results for university learners were not separate. S176 stayed in the core although its recruitment criteria allowed recent graduates, and its results are not separate either. The scenario "without mixed exposure and enrolment examples" shows the effect of leaving out S176 and S02.
8. **S89 and S222** report the same numbers of participants and journal entries but name different countries. They count as one unit. This is an AI inference from the reported figures and not a finding about the authors. `reports.csv` gives each location as stated in the report. The country counts treat the location of the pair as unresolved.
9. **Protocol deviations** are listed in `protocol/PROTOCOL_AS_CONDUCTED.md`.
10. **Figure 2** in `outputs/` is the file used in the article, drawn on macOS. A rerun on Linux gives the same marks and numbers with a slightly different font. Figure 1 rerun on Linux with Liberation Sans is identical to the article's figure, pixel for pixel.
