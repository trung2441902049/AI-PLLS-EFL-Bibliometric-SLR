"""Figure 1, record selection and full-text assessment. Every number comes from outputs/figure1_selection_counts.csv.

Run after scripts/tables.py. Needs matplotlib. The article used Liberation Sans; another font changes the look, not the counts.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from common import OUT, read

n = {r["step"].strip(): int(r["count"]) for r in read("outputs/figure1_selection_counts.csv")}
have = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next((f for f in ("Liberation Sans", "Arial", "Helvetica") if f in have), "DejaVu Sans")
INK, TEAL, GREY = "#142F42", "#00685E", "#536B7A"
fig = plt.figure(figsize=(7.6, 6.75))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 100)
ax.set_ylim(12.5, 104.5)
ax.axis("off")


def box(x, y, w, h, title, lines, main=False):
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, fc="#E8F4F1" if main else "#F3F6F8", ec=TEAL if main else "#8DA2AF", lw=1.0))
    gap = 3.5
    top = y + gap * len(lines) / 2
    ax.text(x, top, title, ha="center", va="center", weight="bold", size=11.6, color=TEAL if main else INK)
    for k, s in enumerate(lines, 1):
        ax.text(x, top - gap * k, s, ha="center", va="center", size=10.6, color=INK)


def arrow(x, y, X, Y):
    ax.annotate("", (X, Y), (x, y), arrowprops=dict(arrowstyle="->", color=GREY, lw=1.2, shrinkA=0, shrinkB=0))


scopus, wos = n["Scopus records exported"], n["Web of Science records exported, unique"]
doi, bib = n["Duplicates removed by DOI"], n["Duplicates removed by bibliographic comparison"]
box(25, 97, 49, 13, f"{scopus + wos} database records", (f"Scopus {scopus}", f"Web of Science {wos}"), True)
box(76, 97, 47, 13, f"{doi + bib} duplicates removed", (f"{doi} by DOI", f"{bib} by bibliographic comparison"))
arrow(25, 90.5, 25, 85.5)
arrow(49.5, 97, 52.5, 97)
box(25, 80.5, 49, 10, f"{n['Records screened']} records screened", ("Two reviewers overlapped on 75",), True)
box(76, 80.5, 47, 10, f"{n['Records excluded at title and abstract']} records excluded", ("Title and abstract screening",))
arrow(25, 75.5, 25, 68.5)
arrow(49.5, 80.5, 52.5, 80.5)
box(25, 62, 49, 13, f"{n['Reports sought and retrieved']} reports retrieved", ("All full texts obtained", "No retrieval failures remained"), True)
human, late = n["read by human readers"], n["Reports assessed later"]
box(76, 62, 47, 20, f"{late} reports assessed later",
    (f"{human} read by human readers", f"{late - human} read by AI agents", f"{n['included']} included, {n['excluded']} excluded",
     f"({n['excluded later, E4']} strategy data, {n['excluded later, E3']} teachers, {n['excluded later, E2']} mixed)"))
arrow(25, 55.5, 25, 47.5)
arrow(49.5, 62, 52.5, 62)
box(25, 41, 49, 13, f"{n['Reports in the main review']} reports in the main review", ("One AI extraction and a second", "AI check per report"), True)
box(76, 41, 47, 17, f"{n['Proposed exclusions (AI proposals)']} proposed exclusions",
    (f"{n['proposed exclusion, E4']} lacked strategy data", f"{n['proposed exclusion, E2']} had ineligible populations", f"{n['proposed exclusion, E5']} lacked learner use of AI"))
arrow(49.5, 41, 52.5, 41)
ax.plot([25, 25], [34.5, 30.4], color=GREY, lw=1.2)
arrow(25, 30.5, 25, 27.6)
ax.plot([25, 76], [30.4, 30.4], color=GREY, lw=1.2)
arrow(76, 30.4, 76, 27.6)
box(25, 20.5, 49, 14, f"{n['Reports in the core analysis']} reports in the core analysis",
    (f"{n['Study units in the core analysis']} study units after linking", "one potentially overlapping pair"), True)
box(76, 20.5, 47, 14, f"{n['Borderline reports']} borderline reports", ("Reassessed separately", "for sensitivity analysis"))
fig.savefig(OUT / "figure1_selection.png", dpi=400, facecolor="white", metadata={"Software": None})
print("wrote outputs/figure1_selection.png")
