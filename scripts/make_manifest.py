"""Write MANIFEST.csv (path, bytes, SHA-256) for every file except the manifest itself, or verify it with --check."""
import csv
import hashlib
import sys
from common import ROOT

path = ROOT / "MANIFEST.csv"
files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p != path and not {"__pycache__", ".git"} & set(p.parts))
rows = [[p.relative_to(ROOT).as_posix(), p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()] for p in files]
if "--check" in sys.argv:
    old = {r["path"]: r["sha256"] for r in csv.DictReader(open(path, encoding="utf-8"))}
    new = {r[0]: r[2] for r in rows}
    diff = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    print("%d files, %d differ" % (len(new), len(diff)), *diff, sep="\n")
    sys.exit(bool(diff))
with open(path, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["path", "bytes", "sha256"])
    w.writerows(rows)
print(len(rows), "files listed")
