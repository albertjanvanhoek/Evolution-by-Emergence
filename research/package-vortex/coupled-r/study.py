"""The coupled R: one loop, one unit (coupled-r/PLAN.md, D85).

Run from research/package-vortex:
    python3 coupled-r/study.py --check
    python3 coupled-r/study.py --fetch      # about 1,500 PMC count queries, paced; writes data/k.json
    python3 coupled-r/study.py --analyse    # reads data/k.json and the D83 and D84 data; writes results/
The fetch uses the standard library; the analysis needs numpy.
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PV = HERE.parent
DATA, RESULTS = HERE / "data", HERE / "results"
COHORTS = range(2018, 2023)
PACE = 0.4


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(PV))
    spec.loader.exec_module(m)
    return m


_LIT = None


def esearch(term):
    global _LIT
    if _LIT is None:
        _LIT = _load("lit_study", PV / "literature" / "study.py")
    return _LIT.esearch(term)


def sample():
    d = json.loads((PV / "return-flow" / "data" / "pypi.json").read_text())
    return [r for r in d["sample"] if r["status"] == 200 and r["cohort"] in COHORTS]


def term(r):
    y = r["cohort"]
    return f'"{r["pypi"]}"[body] AND python[body] AND {y}:{y + 3}[pdat]'


def distinct(name):
    n = name.lower()
    return bool(re.search(r"[-_0-9]", n)) or "py" in n or len(n) >= 9


def q_by_year():
    pmc = json.loads((PV / "return-flow" / "data" / "pmc.json").read_text())
    lit = json.loads((PV / "literature" / "data" / "counts.json").read_text())
    ret = {r["year"]: r["count"] for r in pmc["counts"] if r["item"] == "return" and r["domain"] == "all"}
    use = {r["year"]: r["count"] for r in lit["counts"] if r["item"] == "any" and r["domain"] == "all"}
    return {y: ret[y] / use[y] for y in COHORTS}


def fetch():
    DATA.mkdir(exist_ok=True)
    out = []
    rows = sample()
    for i, r in enumerate(rows, 1):
        out.append(dict(name=r["name"], pypi=r["pypi"], cohort=r["cohort"], term=term(r), k=esearch(term(r))))
        time.sleep(PACE)
        if i % 250 == 0:
            print(f"{i}/{len(rows)}", flush=True)
    raw = json.dumps(dict(source="eutils esearch db=pmc", fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                          counts=out), indent=1).encode("utf-8")
    (DATA / "k.json").write_bytes(raw)
    (DATA / "k.sha256").write_text(hashlib.sha256(raw).hexdigest() + "  k.json\n")
    print("saved", len(out), "counts")


def ols_hc1(y, X):
    import numpy as np
    X = np.column_stack([np.ones(len(y)), X])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    cov = XtX_inv @ ((X * e[:, None] ** 2).T @ X) @ XtX_inv * n / (n - k)
    return beta, np.sqrt(np.diag(cov))


def verdict(lo, hi, at=0.0):
    return "holds" if lo > at else "against" if hi < at else "unresolved"


def r_c(rows, q, which, reps=2000, seed=0):
    """Mean over the chosen tools of k * q(cohort), with a bootstrap within cohorts."""
    import numpy as np
    rng = np.random.default_rng(seed)
    groups = {y: np.array([r["k"] for r in rows if r["cohort"] == y and which(r)], float) for y in COHORTS}
    groups = {y: g for y, g in groups.items() if len(g)}
    def stat(gs):
        tot = sum(len(g) for g in gs.values())
        return sum((g * q[y]).sum() for y, g in gs.items()) / tot
    est = stat(groups)
    boots = [stat({y: rng.choice(g, len(g)) for y, g in groups.items()}) for _ in range(reps)]
    lo, hi = np.percentile(boots, [2.5, 97.5])
    per = {y: dict(n=len(g), mean_k=round(float(g.mean()), 3), median_k=float(np.median(g)),
                   q=round(q[y], 5), R=round(float(g.mean() * q[y]), 4)) for y, g in groups.items()}
    return dict(R=float(est), lo=float(lo), hi=float(hi), n=sum(len(g) for g in groups.values()), by_cohort=per)


def c1(rows):
    import numpy as np
    f = np.array([bool(r["hits"]) for r in rows], float)
    yrs = np.array([r["cohort"] for r in rows])
    dummies = np.column_stack([(yrs == y).astype(float) for y in sorted(set(yrs))[1:]])
    y = np.log1p([r["k"] for r in rows])
    beta, s = ols_hc1(y, np.column_stack([f, dummies]))
    k = np.array([r["k"] for r in rows], float)
    out = dict(coef=float(beta[1]), lo=float(beta[1] - 1.96 * s[1]), hi=float(beta[1] + 1.96 * s[1]), n=len(rows),
               mean_k_science=round(float(k[f == 1].mean()), 3), mean_k_other=round(float(k[f == 0].mean()), 3),
               median_k_science=float(np.median(k[f == 1])), median_k_other=float(np.median(k[f == 0])),
               share_used_science=round(float((k[f == 1] > 0).mean()), 4), share_used_other=round(float((k[f == 0] > 0).mean()), 4))
    out["verdict"] = verdict(out["lo"], out["hi"])
    return out


def merged():
    flags = {r["name"]: r for r in sample()}
    k = json.loads((DATA / "k.json").read_text())["counts"]
    return [dict(**flags[x["name"]], k=x["k"]) for x in k]


def analyse():
    rows = merged()
    q = q_by_year()
    res = {"q": {y: round(v, 5) for y, v in q.items()}}
    for key, keep in (("all_names", lambda r: True), ("distinct_names", lambda r: distinct(r["pypi"]))):
        rs = [r for r in rows if keep(r)]
        res[f"C1_{key}"] = c1(rs)
        c2 = r_c(rs, q, lambda r: bool(r["hits"]))
        c2["verdict"] = verdict(c2["lo"], c2["hi"], at=1.0)
        res[f"C2_{key}"] = c2
        res[f"R_all_tools_{key}"] = r_c(rs, q, lambda r: True)
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "results.json").write_text(json.dumps(res, indent=1))
    with open(RESULTS / "k_by_package.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["name", "pypi", "cohort", "cites_paper", "distinct_name", "k", "dependents_2y"])
        for r in rows:
            w.writerow([r["name"], r["pypi"], r["cohort"], int(bool(r["hits"])), int(distinct(r["pypi"])), r["k"], r["dependents_2y"]])
    lines = []
    for key in ("all_names", "distinct_names"):
        a, b, c = res[f"C1_{key}"], res[f"C2_{key}"], res[f"R_all_tools_{key}"]
        lines.append(f"C1 {key} {a['verdict']} (coef {a['coef']:.3f}, {a['lo']:.3f} to {a['hi']:.3f}; n {a['n']}); "
                     f"mean k {a['mean_k_science']} vs {a['mean_k_other']}; median {a['median_k_science']} vs {a['median_k_other']}; "
                     f"used at all {a['share_used_science']} vs {a['share_used_other']}")
        lines.append(f"C2 {key} {b['verdict']} (R_c {b['R']:.3f}, {b['lo']:.3f} to {b['hi']:.3f}; n {b['n']}); "
                     f"all tools R {c['R']:.3f} ({c['lo']:.3f} to {c['hi']:.3f})")
        lines.append(f"   by cohort (science-born): {json.dumps(b['by_cohort'])}")
    lines.append(f"q: {json.dumps(res['q'])}")
    (RESULTS / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def check():
    import numpy as np
    assert distinct("pytorch-metric-learning") and distinct("km3pipe") and distinct("recordlinkage")
    assert not distinct("album") and not distinct("watchme") and distinct("aggregate")  # 9 letters: distinct by the rule
    assert term(dict(pypi="scanpy", cohort=2018)) == '"scanpy"[body] AND python[body] AND 2018:2021[pdat]'
    rows = [dict(cohort=y, k=k, hits=[1]) for y in COHORTS for k in (10, 30)]
    q = {y: 0.05 for y in COHORTS}
    out = r_c(rows, q, lambda r: True, reps=200)
    assert abs(out["R"] - 1.0) < 1e-9 and out["lo"] <= 1.0 <= out["hi"]
    assert verdict(1.2, 1.5, at=1.0) == "holds" and verdict(0.2, 0.5, at=1.0) == "against"
    rng = np.random.default_rng(0)
    x = rng.normal(size=3000)
    b, s = ols_hc1(0.4 * x + rng.normal(size=3000), x[:, None])
    assert abs(b[1] - 0.4) < 4 * s[1]
    return "checks passed"


if __name__ == "__main__":
    if "--check" in sys.argv:
        print(check())
    if "--fetch" in sys.argv:
        fetch()
    if "--analyse" in sys.argv:
        analyse()
