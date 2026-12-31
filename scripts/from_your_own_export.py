"""Optional. Recreate the record-level counts from YOUR OWN Scopus export of the query in search/SEARCH_LOG.md.

The exports are licensed and are not in this repository. This script prints counts only and writes nothing.
Usage: python scripts/from_your_own_export.py --scopus export.csv [--drop-eid EID ...]
The export needs the columns Title, Year, Author Keywords, References and EID. An export made later will differ,
because both databases change. The published run removed one duplicate Scopus record by hand (224 to 223).
"""
import argparse
import collections
import csv
import text_rules as T

ap = argparse.ArgumentParser()
ap.add_argument("--scopus", required=True)
ap.add_argument("--drop-eid", nargs="*", default=[])
a = ap.parse_args()
csv.field_size_limit(10**9)
rows = [r for r in csv.DictReader(open(a.scopus, encoding="utf-8-sig")) if r["EID"] not in set(a.drop_eid)]
print("records", len(rows))
print("by year", dict(sorted(collections.Counter(r["Year"] for r in rows).items())))
total, sums = 0, collections.Counter()
for r in rows:
    n, flags = T.cited_title_flags(r["References"])
    total += n
    sums.update(flags)
print("reference entries", total)
print("citing records", dict(sums))
merged, label, freq = T.merge_keywords([T.split_keywords(r["Author Keywords"]) for r in rows])
terms = collections.Counter(k for r in merged for k in r)
print("records with author keywords", sum(bool(r) for r in merged), "| terms before", len(freq), "after", len(terms),
      "| in 5 or more records", sum(v >= 5 for v in terms.values()))
