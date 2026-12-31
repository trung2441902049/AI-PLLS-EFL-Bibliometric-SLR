"""Rebuild the counts in Tables 1 to 5 of the article and the selection counts of Figure 1.

Narrative cells of the article's tables (typical actions, main limits) are not data and are not produced here.
Run: python scripts/tables.py
"""
from collections import Counter
from common import ACCOUNTS, GROUPS, RECORDED, Data, read, write


def table1(d):
    rows = []
    for label, key in (("Scopus only", ("1", "0")), ("Both databases", ("1", "1")), ("Web of Science only", ("0", "1")), ("Total", None)):
        g = [r for r in d.screening if key is None or (r["in_scopus"], r["in_web_of_science"]) == key]
        ref = [r for r in g if r["referred_to_full_text"] == "1"]
        rows.append([label, len(g), len(g) - len(ref), len(ref), sum(r["id"] in d.reports for r in ref)])
    return ["database_coverage", "screened", "excluded", "sought", "retrieved"], rows


def table2(d):
    flags = read("bibliometrics/record_flags.csv")
    kept = [r for r in flags if r["retracted_after_search"] == "0"]
    names = {"cites_title_self_regulation": "Self-regulation or SRL",
             "cites_title_language_learning_strategies": "Language learning strategy or strategies",
             "cites_title_broad_strategy_rule": "Broad strategy rule",
             "cites_title_broad_rule_without_metacognitive": "Broad rule without metacognitive titles"}
    rows = []
    for col, label in names.items():
        row = [label]
        for g in (flags, kept):
            n = sum(int(r[col]) for r in g)
            row += [n, len(g), round(100 * n / len(g), 1)]
        rows.append(row)
    return ["rule_for_cited_titles", "records", "of", "percent", "records_without_retracted", "of_without_retracted", "percent_without_retracted"], rows


def table3(d):
    s = [d.study[i] for i in d.core]
    rows = []
    add = lambda head, counter: rows.extend([head, k, v] for k, v in sorted(counter.items(), key=lambda x: (-x[1], x[0])))
    compare = {"quasi_experiment", "randomised_experiment", "class_randomised_experiment"}
    named = {"qualitative": "qualitative", "mixed_methods_descriptive": "descriptive mixed methods", "cross_sectional_survey": "cross-sectional survey"}
    add("Design", Counter("comparison of conditions" if r["design"] in compare else named.get(r["design"], "other") for r in s))
    add("Comparison of conditions", Counter({"randomised_experiment": "individuals randomised", "class_randomised_experiment": "classes randomised",
                                             "quasi_experiment": "not randomised"}[r["design"]] for r in s if r["design"] in compare))
    add("Level of study", Counter(r["level"] for r in s))
    add("Language focus (may overlap)", Counter(x for r in s for x in r["skills"].split("|")))
    add("AI tool as coded (may overlap)", Counter(x for r in s for x in r["AI_types"].split("|")))
    add("Country (may overlap)", Counter(x for i in d.core - {"S89"} for x in d.reports[i]["study_location"].split("; ") if x not in ("", "not reported")))
    rows.append(["Country (may overlap)", "unresolved (S89 and S222, counted once)", 1])
    rows.append(["Delayed or AI-free measure", "delayed measure", sum(r["delayed"] == "yes" for r in s)])
    rows.append(["Delayed or AI-free measure", "writing test without AI", sum(r["no_AI"] == "yes" for r in s)])
    rows.append(["Delayed or AI-free measure", "either", len(d.follow_up() & d.core)])
    return ["characteristic", "value", "studies"], rows


def table4(d):
    rows = [[g, len(d.group(g) & d.core)] + [len(d.group(g, s) & d.core) for s in ({"questionnaire"}, ACCOUNTS, RECORDED)] for g in GROUPS]
    rows += [[g, len(d.group(g) & d.core), "", "", ""] for g in ("communication", "memory", "compensation", "other")]
    return ["strategy_group", "studies", "questionnaire", "accounts", "recorded"], rows


def table5(d):
    c, L = d.core, d.link
    strat = L("ai_to_strategy") & c
    seen = {r["id"] for r in d.outcomes if r["link"] == "ai_to_strategy" and r["source"] not in ("self_report", "participant_account")}
    ben = L("strategy_perceived_benefit") & c
    rows = [["Strategy and perceived benefit or cost", len(ben), "favourable link in %d, negative or mixed in %d; accounts in %d" % (
                len(L("strategy_perceived_benefit", direction={"positive"}) & c), len(L("strategy_perceived_benefit", direction={"negative", "mixed"}) & c),
                len(L("strategy_perceived_benefit", source={"participant_account"}) & c))],
            ["Strategy and observed behaviour or text", len(L("strategy_behaviour") & c), ""],
            ["Strategy and assessed outcome", len(d.assessed() & c), "%d if S42 is counted, for whose score no source was located" % len(L("strategy_assessed_outcome") & c)],
            ["AI use or condition and strategy use", len(strat), "learners' reports only in %d" % len(strat - seen)],
            ["Strategy instruction and strategy use", len(L("instruction_to_strategy") & c), ""],
            ["AI condition and score without a direct strategy measure linked to the score", len((L("ai_assessed_outcome") - L("strategy_assessed_outcome")) & c), "includes S196, whose broad total was not counted as a strategy measure"],
            ["Delayed measure or writing test without AI", len(d.follow_up() & c), "%d of them relate strategy use to the score" % len(d.follow_up() & c & L("strategy_assessed_outcome"))]]
    return ["relation_examined", "studies", "detail"], rows


def prisma(d):
    st = Counter(r["status"] for r in d.reports.values())
    ex = Counter(r["exclusion_code"] for r in d.screening if r["exclusion_code"])
    fx = Counter(r["code"] for r in d.reports.values() if r["status"] == "Proposed exclusion")
    lx = Counter(r["code"] for r in d.late.values() if r["code"])
    log = {r["item"]: r["count"] for r in read("search/identification_counts.csv")}
    rows = [["Scopus records exported", log["scopus_records"]], ["Web of Science records exported, unique", log["wos_records_unique"]],
            ["Duplicates removed by DOI", log["duplicates_by_doi"]], ["Duplicates removed by bibliographic comparison", log["duplicates_by_bibliographic_comparison"]],
            ["Records screened", len(d.screening)], ["Records excluded at title and abstract", sum(ex.values())]]
    rows += [["  excluded, " + k, v] for k, v in sorted(ex.items())]
    rows += [["Reports sought and retrieved", len(d.reports)], ["Reports in the main review", st["Core"] + st["Borderline"] + st["Proposed exclusion"]],
             ["Proposed exclusions (AI proposals)", st["Proposed exclusion"]]] + [["  proposed exclusion, " + k, v] for k, v in sorted(fx.items())]
    rows += [["Borderline reports", st["Borderline"]], ["Reports in the core analysis", st["Core"]], ["Study units in the core analysis", len(d.core)],
             ["Reports assessed later", len(d.late)], ["  read by human readers", sum(r["assessed_by"] == "human reader" for r in d.late.values())],
             ["  included", st["Late, included"]], ["  excluded", st["Late, excluded"]]] + [["  excluded later, " + k, v] for k, v in sorted(lx.items())]
    return ["step", "count"], rows


if __name__ == "__main__":
    d = Data()
    for name, f in (("table1_database_coverage", table1), ("table2_cited_titles", table2), ("table3_study_characteristics", table3),
                    ("table4_strategy_groups", table4), ("table5_relations", table5), ("figure1_selection_counts", prisma)):
        head, rows = f(d)
        write(name + ".csv", head, rows)
        print("wrote outputs/%s.csv (%d rows)" % (name, len(rows)))
