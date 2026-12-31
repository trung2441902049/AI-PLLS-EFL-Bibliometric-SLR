"""Compare counts recomputed from the public tables with the counts printed in the article.

A mismatch is reported as a mismatch. Nothing is adjusted. These checks address counts only: they do not show that an
eligibility decision or a coded entry is right. Run after tables.py and null_model.py: python scripts/checks.py
"""
import sys
from collections import Counter
from common import OUT, Data, read, write

d = Data()
v = {}
ex = Counter(r["exclusion_code"] for r in d.screening if r["exclusion_code"])
st = Counter(r["status"] for r in d.reports.values())
v["records screened"] = len(d.screening)
v["advanced or unclear and sent to full text"] = sum(r["referred_to_full_text"] == "1" for r in d.screening)
v["excluded at title and abstract"] = sum(ex.values())
for label, c in (("excluded for insufficient strategy data", "E4"), ("excluded for population", "E2"), ("excluded as non-empirical", "E1"),
                 ("excluded for no learner use of AI", "E5"), ("excluded as teacher-only", "E3"), ("excluded as retracted", "RET")):
    v[label] = ex[c]
v["late reports"], v["late reports included"], v["late reports excluded"] = len(d.late), st["Late, included"], st["Late, excluded"]
pairs = read("fulltext/overlap_checks.csv")
v["report pairs checked for shared samples"] = len(pairs)
v["probable shared samples"] = sum(r["AI_judgement"] == "same_sample_likely" for r in pairs)

flags = read("bibliometrics/record_flags.csv")
v["records in the Scopus map"] = len(flags)
types = Counter(r["document_type"] for r in flags)
v["articles"], v["conference papers"] = types["Article"], len(flags) - types["Article"]
v["records of 2025 and 2026"] = sum(r["year"] in ("2025", "2026") for r in flags)
v["records with author keywords"] = sum(r["has_author_keywords"] == "1" for r in flags)
inc = {}
for r in read("bibliometrics/keyword_incidence.csv"):
    inc.setdefault(r["term_code"], set()).add(r["record_code"])
names = {r["term_code"]: r["term"] for r in read("bibliometrics/keyword_labels.csv")}
net = {names[t]: s for t, s in inc.items() if len(s) >= 5}
links = [len(net[a] & net[b]) for a in net for b in net if a < b and net[a] & net[b]]
degree = lambda t: sum(bool(net[t] & s) for u, s in net.items() if u != t)
v["distinct terms after merging"], v["network terms"], v["network links"] = len(inc), len(net), len(links)
v["links in two or more records"] = sum(x >= 2 for x in links)
v["degree of self-regulated learning"], v["records with self-regulated learning"] = degree("self-regulated learning"), len(net["self-regulated learning"])
v["degree of L2 writing"] = degree("l2 writing")
null = [r for r in read("outputs/null_model_python.csv") if r["metric"] == "degree"]
v["terms outside the simulated range"] = sum(not float(r["null_2.5"]) <= float(r["observed"]) <= float(r["null_97.5"]) for r in null)
sr = lambda r: r["cites_title_self_regulation"] == "1"
ls = lambda r: r["cites_title_language_learning_strategies"] == "1"
v["cite both self-regulation and the narrow phrase"] = sum(sr(r) and ls(r) for r in flags)
v["cite self-regulation alone"] = sum(sr(r) and not ls(r) for r in flags)
v["cite the narrow phrase alone"] = sum(ls(r) and not sr(r) for r in flags)
v["cite neither"] = sum(not sr(r) and not ls(r) for r in flags)

ta = read("bibliometrics/title_abstract_flags.csv")
S = lambda k: sum(int(r[k]) for r in ta)
v["personalisation in the title"], v["personalisation in title or abstract"] = S("title_personalisation"), S("title_or_abstract_personalisation")
v["of these also self-regulation"] = sum(r["title_or_abstract_personalisation"] == "1" == r["title_or_abstract_self_regulation"] for r in ta)
v["expanded rule in the title"], v["expanded rule in title or abstract"] = S("title_personalisation_expanded"), S("title_or_abstract_personalisation_expanded")
v["SILL in title or abstract"] = S("title_or_abstract_sill")

c, T = d.core, lambda k: len(d.themes[k] & d.core)
v["issue date 2026"] = sum(d.reports[i]["year"] == "2026" for i in c)
v["setting in China"] = sum("China" in d.reports[i]["study_location"].split("; ") for i in c)
v["writing"] = sum("writing" in d.study[i]["skills"].split("|") for i in c)
for label, t in (("judge AI output", "judges_AI_output"), ("judge AI output with recorded evidence", "judges_AI_output_recorded_evidence"),
                 ("check with a source beyond the tool", "checks_with_source_beyond_tool"), ("accept output with little scrutiny", "takes_over_output_with_little_scrutiny"),
                 ("shape prompts", "shapes_prompts"), ("plan or attempt before AI", "plans_drafts_or_attempts_before_AI"), ("limit or avoid AI", "limits_or_avoids_AI"),
                 ("edit AI text to avoid detection", "edits_AI_text_to_avoid_detection"), ("closed questionnaires", "closed_questionnaire_measures_strategies"),
                 ("questionnaire items name AI", "questionnaire_items_name_AI"), ("results by subscale", "questionnaire_results_by_subscale"),
                 ("results by item", "questionnaire_results_by_item"), ("results as total or composite only", "questionnaire_results_total_or_composite_only"),
                 ("factor or measurement-model evidence", "factor_or_measurement_model_evidence"),
                 ("questionnaires with items or results on checking AI output", "questionnaire_items_on_checking_AI_output"),
                 ("selective and uncritical uptake in the same task", "selective_and_uncritical_uptake_in_same_task")):
    v[label] = T(t)
v["accept with little scrutiny and also judge"] = len(d.themes["takes_over_output_with_little_scrutiny"] & d.themes["judges_AI_output"] & c)
tl = Counter(d.study[i]["tailoring"] for i in c)
v["tailoring: no data located"], v["tailoring: learner directs"], v["tailoring: system adapts"] = tl["none_located"], tl["learner_directs"], tl["system_adapts"]
hum = [r for r in d.late.values() if r["assessed_by"] == "human reader" and r["final_decision"] == "Include"]
v["human-read reports included"] = len(hum)
v["human-read reports with metacognitive strategies"] = sum(r["metacognitive_strategies"] == "1" for r in hum)
v["human-read reports with learners judging AI output"] = sum(r["learners_judge_AI_output"] == "1" for r in hum)
v["human-read reports with tests without AI"] = sum(r["unaided_language_measure"] == "1" for r in hum)
v["recorded behaviour reported"] = len({r["id"] for r in d.outcomes if r["source"] == "observed_behaviour"} & c)

M, A = d.group("metacognitive"), d.assessed()
a_, b_ = ({r["id"] for r in d.border if r[k] == "INCLUDE"} for k in ("agent_A", "agent_B"))
sets = {"core": c, "core and both readers": c | (a_ & b_), "core and either reader": c | a_ | b_, "core and all 18": c | {r["id"] for r in d.border},
        "pair counted twice": d.core_reports, "pair omitted": c - {"S89"}, "without mixed exposure and enrolment examples": c - {"S02", "S176"},
        "without machine translation": {i for i in c if "machine_translation" not in d.study[i]["AI_types"].split("|")}}
scen = []
for name, ids in sets.items():
    v[name + ": metacognitive"], v[name + ": units"], v[name + ": assessed"] = len(ids & M), len(ids), len(ids & A)
inc_late = [r for r in d.late.values() if r["final_decision"] == "Include"]
v["core and late reports: metacognitive"] = v["core: metacognitive"] + sum(r["metacognitive_strategies"] == "1" for r in inc_late)
v["core and late reports: units"] = len(c) + len(inc_late)
v["core and late reports: assessed"] = v["core: assessed"] + sum(r["strategy_related_to_assessed_outcome"] == "1" for r in inc_late)
for name in list(sets) + ["core and late reports"]:
    m, u, s = (v[name + k] for k in (": metacognitive", ": units", ": assessed"))
    scen.append([name, u, m, round(100 * m / u, 1), s, round(100 * s / u, 1)])
write("sensitivity_scenarios.csv", ["scenario", "study_units", "metacognitive", "percent", "strategy_related_to_assessed_outcome", "percent_assessed"], scen)

rows, bad = [], 0
for r in read("scripts/reported_values.csv"):
    got = v.get(r["item"])
    ok = got == int(r["reported"])
    bad += not ok
    rows.append([r["section"], r["item"], r["reported"], got, "match" if ok else "MISMATCH"])
write("number_checks.csv", ["article_section", "item", "reported", "recomputed", "result"], rows)
print("%d of %d reported counts recomputed exactly" % (len(rows) - bad, len(rows)))
for r in rows:
    if r[-1] != "match":
        print(r)
sys.exit(1 if bad else 0)
