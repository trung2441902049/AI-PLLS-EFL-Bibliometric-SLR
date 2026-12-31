"""Agreement figures reported in the article: two human reviewers at screening, two AI agents at full text.

Run: python scripts/agreement.py
"""
from math import factorial
from common import read, write


def kappa(a, b, c, d):
    n = a + b + c + d
    po = (a + d) / n
    pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n ** 2
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def bootstrap(cells, undefined=0.0):
    """Exact 95% percentile interval of the bootstrap distribution (every resample of n records, weighted by its probability).

    Kappa is undefined when a resample holds one category only. Such resamples (about 1% here) are set to `undefined`.
    """
    n = sum(cells)
    p = [x / n for x in cells]
    dist = []
    for a in range(n + 1):
        for b in range(n + 1 - a):
            for c in range(n + 1 - a - b):
                x = (a, b, c, n - a - b - c)
                w = factorial(n)
                for q, m in zip(p, x):
                    w *= q ** m / factorial(m)
                k = kappa(*x)[1]
                dist.append((undefined if k != k else k, w))
    dist.sort()
    out, cum, targets = [], 0.0, [0.025, 0.975]
    for k, w in dist:
        cum += w
        while targets and cum >= targets[0]:
            out.append(k)
            targets.pop(0)
    return out


rows = []
for r in read("screening/agreement_tables.csv"):
    cells = [int(r[k]) for k in ("both_refer", "first_refers_second_excludes", "first_excludes_second_refers", "both_exclude")]
    po, k = kappa(*cells)
    lo, hi = bootstrap(cells)
    rows.append([r["comparison"], sum(cells), cells[0] + cells[3], round(100 * po), "%.2f" % k, "%.2f" % lo, "%.2f" % hi, r["reported_kappa"]])
write("agreement_screening.csv", ["comparison", "records", "agreed", "percent", "kappa", "bootstrap_2.5", "bootstrap_97.5", "reported_kappa"], rows)
for r in rows:
    print(r)

d = read("fulltext/ai_decisions.csv")
same = lambda r: r["agent_1_decision"] == r["agent_2_blind_decision"]
code = lambda r: same(r) and r["agent_1_code"] == r["agent_2_code"]
s = [r for r in d if r["in_random_sample"] == "1"]
tot = lambda k: sum(int(r[k]) for r in s)
changed = [r["id"] for r in d if r["agent_1_decision"] != r["proposal_after_check"]]
rows = [["reports assessed by both agents", len(d)], ["same decision, all reports", sum(map(same, d))],
        ["reports in the random sample", len(s)], ["same decision, random sample", sum(map(same, s))], ["same decision and code, random sample", sum(map(code, s))],
        ["entries checked, random sample", tot("entries_correct") + tot("entries_minor_error") + tot("entries_major_error")],
        ["entries correct", tot("entries_correct")], ["entries with a minor error", tot("entries_minor_error")], ["entries with a major error", tot("entries_major_error")],
        ["other errors in study details or eligibility", tot("other_study_or_eligibility_errors")], ["entries added by the checker", tot("entries_added")],
        ["proposals changed after the check", len(changed)]]
write("agreement_ai_agents.csv", ["measure", "count"], rows)
for r in rows:
    print(r)
