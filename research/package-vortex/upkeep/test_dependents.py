"""Is upkeep and improvement aimed at what others depend on? (upkeep/PLAN.md, D79)

Run from research/package-vortex:
    python3 upkeep/test_dependents.py --check
    EBE_DOWNLOAD_TS=1797340577 python3 upkeep/test_dependents.py --data DIR
Writes upkeep/results/{results.json, bins.csv, report.txt}. Needs numpy.
"""
from __future__ import annotations

import csv
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyse import YEAR, build, load  # noqa: E402

BINS = ((0, 0, "0"), (1, 1, "1"), (2, 4, "2-4"), (5, 19, "5-19"), (20, 10**9, "20+"))


def ols_hc1(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    meat = (X * e[:, None] ** 2).T @ X
    cov = XtX_inv @ meat @ XtX_inv * n / (n - k)
    return beta, np.sqrt(np.diag(cov))


def table(recs, info, children, frac_children, now, noarch_only, all_build_deps):
    w0 = now - 2 * YEAR
    rows, skipped = [], 0
    for name, i in info.items():
        if i["base"]:
            continue
        if i["t0"] is None:
            skipped += 1
            continue
        if i["t0"] >= w0:
            continue
        rs = recs[name]
        in_w = [(t, v) for t, v, _ in rs if t is not None and t >= w0]
        before = [(t, v) for t, v, _ in rs if t is not None and t < w0]
        old_versions = {v for _, v in before}
        new_versions = {v for _, v in in_w if v not in old_versions}
        age = (w0 - i["t0"]) / YEAR
        rows.append(dict(
            name=name,
            dependents=sum(1 for tc, _ in children.get(name, []) if tc < w0),
            dependents_frac=sum(s for tc, s in frac_children.get(name, []) if tc < w0),
            dependents_all=all_build_deps.get(name, 0),
            builds=len(in_w), new_versions=len(new_versions),
            age=max(age, 1e-3), past_rate=len(before) / max(age, 0.25),
            r_pkg=int(name.startswith("r-")), noarch=int(name in noarch_only)))
    return rows, skipped


def fit(rows, outcome, dep_key="dependents", control_past=True):
    y = np.log1p(np.array([r[outcome] for r in rows], float))
    cols = [np.log1p(np.array([r[dep_key] for r in rows], float)),
            np.log(np.array([r["age"] for r in rows])),
            np.array([r["r_pkg"] for r in rows], float),
            np.array([r["noarch"] for r in rows], float)]
    if control_past:
        cols.insert(2, np.log1p(np.array([r["past_rate"] for r in rows])))
    beta, se = ols_hc1(y, np.column_stack(cols))
    b, s = float(beta[1]), float(se[1])
    return dict(n=len(rows), beta_dep=b, se=s, lo=b - 1.96 * s, hi=b + 1.96 * s)


def verdict(f):
    if f["lo"] > 0:
        return "holds"
    if f["hi"] < 0 or f["beta_dep"] <= 0:
        return "against"
    return "unresolved"


def bins(rows):
    out = []
    for lo, hi, label in BINS:
        sel = [r for r in rows if lo <= r["dependents"] <= hi]
        if not sel:
            continue
        out.append(dict(dependents=label, packages=len(sel),
                        mean_builds=sum(r["builds"] for r in sel) / len(sel),
                        mean_new_versions=sum(r["new_versions"] for r in sel) / len(sel),
                        share_any_build=sum(r["builds"] > 0 for r in sel) / len(sel),
                        mean_past_rate=sum(r["past_rate"] for r in sel) / len(sel)))
    return out


def check():
    rng = np.random.default_rng(3)
    n = 4000
    dep = rng.poisson(2, n)
    past = rng.gamma(2, 3, n)
    age = rng.uniform(1, 8, n)
    builds = np.round(np.expm1(0.3 * np.log1p(dep) + 0.8 * np.log1p(past) + rng.normal(0, 0.3, n))).clip(0)
    rows = [dict(dependents=int(d), past_rate=float(p), age=float(a), builds=float(b), new_versions=0.0,
                 r_pkg=int(i % 3 == 0), noarch=int(i % 2)) for i, (d, p, a, b) in enumerate(zip(dep, past, age, builds))]
    f = fit(rows, "builds")
    assert 0.2 < f["beta_dep"] < 0.4 and verdict(f) == "holds", f
    # No effect of dependents: the control must absorb the confound.
    builds0 = np.round(np.expm1(0.8 * np.log1p(past) + rng.normal(0, 0.3, n))).clip(0)
    dep0 = rng.poisson(1 + past / 3)
    rows0 = [dict(r, dependents=int(d), builds=float(b)) for r, d, b in zip(rows, dep0, builds0)]
    f0 = fit(rows0, "builds")
    assert abs(f0["beta_dep"]) < 0.05, f0
    assert fit(rows0, "builds", control_past=False)["beta_dep"] > 0.1
    return "toy data: effect recovered, confound absorbed by the past-activity control"


def main():
    if "--check" in sys.argv:
        print(check())
        return
    print(check())
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    names_noarch = set(load(data, ("noarch",)))
    names_linux = set(load(data, ("linux-64",)))
    noarch_only = names_noarch - names_linux
    info_u, children_u = build(recs, now, credit_rule="unit")
    _, children_f = build(recs, now, credit_rule="fraction")
    w0 = now - 2 * YEAR
    all_dep = defaultdict(int)  # S-d: dependents over all builds before W
    for c, rs in recs.items():
        ic = info_u[c]
        if ic["base"] or ic["t0"] is None or ic["t0"] >= w0:
            continue
        deps = set().union(*[d for t, _, d in rs if t is not None and t < w0]) & set(recs)
        for p in deps - {c}:
            if not info_u[p]["base"]:
                all_dep[p] += 1
    rows, skipped = table(recs, info_u, children_u, children_f, now, noarch_only, all_dep)
    res = dict(packages=len(rows), skipped_no_timestamp=skipped)
    res["T1"] = fit(rows, "builds")
    res["T2"] = fit(rows, "new_versions")
    res["verdicts"] = dict(T1=verdict(res["T1"]), T2=verdict(res["T2"]))
    res["without_past_control"] = dict(T1=fit(rows, "builds", control_past=False),
                                       T2=fit(rows, "new_versions", control_past=False))
    alive = [r for r in rows if r["builds"] > 0]
    top = sorted(r["dependents"] for r in rows)[int(0.99 * len(rows))]
    trimmed = [r for r in rows if r["dependents"] < top]
    res["sensitivity"] = {
        "S-a alive only": dict(T1=fit(alive, "builds"), T2=fit(alive, "new_versions")),
        "S-b fractional dependents": dict(T1=fit(rows, "builds", "dependents_frac"),
                                          T2=fit(rows, "new_versions", "dependents_frac")),
        "S-c without top 1%": dict(T1=fit(trimmed, "builds"), T2=fit(trimmed, "new_versions"), cutoff=top),
        "S-d dependents over all builds": dict(T1=fit(rows, "builds", "dependents_all"),
                                               T2=fit(rows, "new_versions", "dependents_all")),
    }
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    b = bins(rows)
    with open(out / "bins.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(b[0]))
        w.writeheader()
        for r in b:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    (out / "results.json").write_text(json.dumps(res, indent=1))
    lines = [f"packages {len(rows)}, skipped (no timestamp) {skipped}",
             f"T1 upkeep: {res['verdicts']['T1']} {json.dumps(res['T1'])}",
             f"T2 improvement: {res['verdicts']['T2']} {json.dumps(res['T2'])}",
             "without past-activity control: " + json.dumps(res["without_past_control"]),
             "sensitivity: " + json.dumps(res["sensitivity"]),
             "bins: " + json.dumps(b)]
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
