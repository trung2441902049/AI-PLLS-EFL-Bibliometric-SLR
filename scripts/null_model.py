"""Fixed-margin null model for the author-keyword network (Python, 5,000 networks). Source of Figure 2.

Four chains of 1,250 networks. Checkerboard swaps on the 223 x 703 binary matrix: 100 attempted swaps per nonzero
entry before the first draw and 10 per entry between draws. Keywords per record and records per keyword stay fixed.
Seeds and matrix order are fixed, so the output is the same on every run with the same NumPy generator.
Usage: python scripts/null_model.py [--networks 5000] [--procs 4]
"""
import argparse, csv, json, pathlib, platform, time
from multiprocessing import Pool
import numpy as np
THR, NREC = 5, 223
def matrix(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8"))); terms = sorted({r["term_code"] for r in rows}); ix = {t: i for i, t in enumerate(terms)}
    M = np.zeros((NREC, len(terms)), np.int32)
    for r in rows: M[int(r["record_code"])-1, ix[r["term_code"]]] = 1
    return terms, M
def degree_strength(M, keep):
    S = M[:, keep]; C = S.T @ S; np.fill_diagonal(C, 0); return (C > 0).sum(1), C.sum(1), C
def chain(job):
    path, c, n = job; terms, M0 = matrix(path); keep = np.where(M0.sum(0) >= THR)[0]
    er, et = (x.tolist() for x in np.nonzero(M0)); E = len(er); S = [set() for _ in range(len(M0))]
    for r, t in zip(er, et): S[r].add(t)
    rng = np.random.default_rng([20261231, 1, 0, c, THR]); acc = tot = 0        # constants kept from the published run
    def sweep(m):
        nonlocal acc, tot; tot += m
        for i, j in zip(rng.integers(E, size=m).tolist(), rng.integers(E, size=m).tolist()):
            r1, t1, r2, t2 = er[i], et[i], er[j], et[j]
            if t1 == t2 or r1 == r2 or t2 in S[r1] or t1 in S[r2]: continue
            S[r1].remove(t1); S[r1].add(t2); S[r2].remove(t2); S[r2].add(t1); et[i], et[j] = t2, t1; acc += 1
    sweep(100*E); D, W, L = [], [], []
    for _ in range(n):
        sweep(10*E); M = np.zeros(M0.shape, np.int32); M[er, et] = 1; d, s, C = degree_strength(M, keep); D.append(d); W.append(s); L.append(int((np.triu(C) > 0).sum()))
    assert (M.sum(0) == M0.sum(0)).all() and (M.sum(1) == M0.sum(1)).all()      # both margins preserved
    return np.array(D), np.array(W), np.array(L), acc/tot
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=str(pathlib.Path(__file__).resolve().parent.parent)); ap.add_argument("--networks", type=int, default=5000); ap.add_argument("--procs", type=int, default=4); a = ap.parse_args()
    t0 = time.time(); root = pathlib.Path(a.root); path = str(root/"bibliometrics/keyword_incidence.csv"); out = root/"outputs"; out.mkdir(exist_ok=True)
    terms, M0 = matrix(path); keep = np.where(M0.sum(0) >= THR)[0]; lab = {r["term_code"]: r["term"] for r in csv.DictReader(open(root/"bibliometrics/keyword_labels.csv", encoding="utf-8"))}; names = [lab[terms[i]] for i in keep]; od, os_, C = degree_strength(M0, keep); f = M0.sum(0)[keep]
    with Pool(a.procs) as p: R = p.map(chain, [(path, c, a.networks//4) for c in range(4)], chunksize=1)
    D, W, L = (np.concatenate([r[k] for r in R]) for k in range(3)); n = len(D); rows = []
    for metric, o, X in (("degree", od, D), ("strength", os_, W)):
        for i, k in enumerate(names):
            x = X[:, i]; lo, hi = np.percentile(x, [2.5, 97.5]); p = min(1, 2*min((1+(x >= o[i]).sum())/(n+1), (1+(x <= o[i]).sum())/(n+1)))
            rows.append([metric, k, int(f[i]), int(o[i]), round(x.mean(), 4), lo, hi, round((o[i]-x.mean())/x.std(ddof=1), 4), round(p, 5), n])
    with open(out/"null_model_python.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["metric", "term", "records", "observed", "null_mean", "null_2.5", "null_97.5", "z", "p_two_sided_unadjusted", "n_networks"]); w.writerows(rows)
    info = dict(records=NREC, terms=len(terms), incidence=int(M0.sum()), nodes=len(names), links=int((np.triu(C) > 0).sum()), links_weight_ge2=int((np.triu(C) >= 2).sum()), null_links_mean=float(L.mean()), null_links_95=np.percentile(L, [2.5, 97.5]).tolist(),
                networks=n, share_swaps_accepted=float(np.mean([r[3] for r in R])), seconds=round(time.time()-t0), python=platform.python_version(), numpy=np.__version__)
    json.dump(info, open(out/"null_model_python_run.json", "w"), indent=1, sort_keys=True); print(json.dumps(info)); print([r for r in rows if r[1].startswith("self-regulated learning")])
