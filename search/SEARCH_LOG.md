# Search log

Final searches: **24 December 2026**, Scopus (Advanced Document Search) and Web of Science Core Collection (editions shown as "All"). The list of indexes behind "All" and the Exact Search setting were not recorded. Times in the working log are approximate.

## Final query, Scopus (224 records)

```text
TITLE-ABS-KEY ( ( "artificial intelligence" OR ai OR genai OR chatgpt OR "large language model*" OR chatbot* OR "intelligent tutoring system*" OR "automated writing evaluation" )
AND ( "English as a foreign language" OR "English as a second language" OR efl OR esl OR "L2 English" OR "English language learn*" OR "English language educat*" )
AND ( ( strateg* W/2 ( learn* OR metacognit* OR cognit* OR memor* OR compensat* OR affectiv* OR writing OR reading OR listening OR speaking OR vocabular* OR regulat* ) ) OR "strategy use" OR "use of strateg*" OR "Strategy Inventory for Language Learning" OR sill ) )
AND PUBYEAR > 2019 AND PUBYEAR < 2027 AND LANGUAGE ( english ) AND ( DOCTYPE ( ar ) OR DOCTYPE ( cp ) )
```

## Final query, Web of Science Core Collection (36 + 144 rows, 173 distinct records)

```text
TS=( ( "artificial intelligence" OR ai OR genai OR chatgpt OR "large language model*" OR chatbot* OR "intelligent tutoring system*" OR "automated writing evaluation" )
AND ( "English as a foreign language" OR "English as a second language" OR efl OR esl OR "L2 English" OR "English language learn*" OR "English language educat*" )
AND ( ( strateg* NEAR/2 ( learn* OR metacognit* OR cognit* OR memor* OR compensat* OR affectiv* OR writing OR reading OR listening OR speaking OR vocabular* OR regulat* ) ) OR "strategy use" OR "use of strateg*" OR "Strategy Inventory for Language Learning" OR sill ) )
AND PY=(2020-2024)
```

A second search used `PY=(2025-2026)`. Each was refined to Article or Proceeding Paper and to English: 37 to 36 rows and 151 to 144 rows. Seven accession numbers occur in both exports.

## Development query, not used for the review

The broad query below gave 919 Scopus records and 643 distinct Web of Science records, 1,015 after DOI matching. The limit set beforehand was 250 distinct records.

```text
TITLE-ABS-KEY ( ( "artificial intelligence" OR ai OR genai OR chatgpt OR gpt* OR "large language model*" OR llm* OR chatbot* OR "conversational agent*" OR "intelligent tutoring" OR "automated writing evaluation" OR "automated feedback" )
AND ( efl OR esl OR "English as a foreign language" OR "English as a second language" OR "English as an additional language" OR "English for academic purposes" OR "English for specific purposes" OR ( english W/3 ( learn* OR student* OR educat* OR teach* OR instruct* OR course* OR major* OR writ* OR read* OR speak* OR listen* OR vocabular* ) ) OR ( l2 W/2 ( english OR learn* OR writ* OR read* OR speak* OR listen* OR vocabular* ) ) )
AND ( ( strateg* W/3 ( learn* OR metacognit* OR cognit* OR memor* OR compensat* OR affectiv* OR social OR writing OR reading OR listening OR speaking OR communicat* OR vocabular* OR regulat* OR prompt* OR revis* ) ) OR "strategy use" OR "strategic use" OR "strategic behavio*" OR "strategic engagement" OR "use of strateg*" OR "Strategy Inventory for Language Learning" OR sill OR "self regulat*" OR srl OR metacognit* OR "self directed learn*" OR "help seeking" OR "feedback seeking" ) )
AND PUBYEAR > 2019 AND PUBYEAR < 2027 AND LANGUAGE ( english ) AND ( DOCTYPE ( ar ) OR DOCTYPE ( cp ) )
```

The Web of Science version used NEAR in place of W, the same terms plus hyphenated variants, and the same filters.

## Duplicates

`identification_counts.csv` gives every count. Web of Science rows were merged by accession number. Records were then matched by DOI (150 matches). Five clusters without a shared DOI were resolved by comparing title, authors, year, venue and abstract (6 excess entries, one of them within Scopus). Record IDs were not renumbered, so the ID series has gaps.

## Known-item check

`known_items.csv` lists 15 benchmark items and four additional test items chosen by the team. The final query retrieved 11 of 15 and none of the four. This shows what the query can miss. It is **not** an estimate of recall. Missed items were not added to the review.

## Repeating the search

Both databases change daily, so a new search will give other counts. `scripts/from_your_own_export.py` applies the published counting rules to your own Scopus export. On the original export it gave the published values (223 records, 11,382 reference entries, 135, 35, 130 and 110 citing records, 748 and 703 keyword terms). That run used licensed data and cannot be repeated from this repository alone.
