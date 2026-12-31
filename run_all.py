"""Rebuild every output from the public tables. Usage: python run_all.py [--skip-r]

Needs Python 3.10 or later with NumPy and Matplotlib (requirements.txt). R 4 is used when Rscript is on the path.
Without R, Figure 2 and the independent null-model check are skipped and the supplied copies stay in outputs/.
"""
import pathlib
import shutil
import subprocess
import sys

root = pathlib.Path(__file__).resolve().parent
steps = [[sys.executable, "scripts/%s.py" % s] for s in ("tables", "agreement", "null_model", "checks", "figure1")]
if "--skip-r" not in sys.argv:
    r = shutil.which("Rscript")
    if r:
        steps += [[r, "scripts/figure2.R"], [r, "scripts/null_model_check.R"]]
    else:
        print("Rscript not found: figure2.R and null_model_check.R skipped")
for s in steps:
    print("\n>>", " ".join(pathlib.Path(x).name if i == 0 else x for i, x in enumerate(s)), flush=True)
    subprocess.run(s, cwd=root, check=True)
print("\nAll steps finished.")
