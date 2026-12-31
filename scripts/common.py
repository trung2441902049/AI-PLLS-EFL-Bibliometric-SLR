"""Paths and readers shared by the scripts. Standard library only."""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
GROUPS = ["metacognitive", "cognitive", "ai_use", "resource_management", "social", "affective", "motivational"]
ACCOUNTS = {"open_response", "reflective_writing", "interview"}
RECORDED = {"log_or_screen", "observation", "text_analysis", "think_aloud"}


def read(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(OUT / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


class Data:
    """The coded tables, with the 88 core study units as the default denominator."""

    def __init__(self):
        self.screening = read("screening/screening.csv")
        self.reports = {r["id"]: r for r in read("fulltext/reports.csv")}
        self.late = {r["id"]: r for r in read("fulltext/late_reports.csv")}
        self.border = read("fulltext/borderline_reassessment.csv")
        self.study = {r["id"]: r for r in read("synthesis/study_details.csv")}
        self.strategies = read("synthesis/strategy_evidence.csv")
        self.outcomes = read("synthesis/outcome_evidence.csv")
        self.themes = {}
        for r in read("synthesis/theme_membership.csv"):
            self.themes.setdefault(r["theme"], set()).add(r["id"])
        self.core_reports = {i for i, r in self.reports.items() if r["status"] == "Core"}
        self.core = {self.reports[i]["study_unit"] for i in self.core_reports}

    def group(self, name, sources=None):
        return {r["id"] for r in self.strategies if r["group"] == name and (sources is None or r["source"] in sources)}

    def link(self, name, **where):
        return {r["id"] for r in self.outcomes if r["link"] == name and all(r[k] in v for k, v in where.items())}

    def assessed(self):
        """Strategy related to an assessed outcome. S42 is left out: no source for its score was located."""
        return self.link("strategy_assessed_outcome") - {"S42"}

    def follow_up(self):
        return {i for i, r in self.study.items() if "yes" in (r["delayed"], r["no_AI"])}
