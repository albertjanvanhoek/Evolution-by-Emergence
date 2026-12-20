"""Emergence, absorption and lock-in on conda-forge (emergence/PLAN.md, D80).

Run from research/package-vortex:
    python3 emergence/study.py --check
    EBE_DOWNLOAD_TS=1797340577 python3 emergence/study.py --data DIR
Writes emergence/results/{results.json, layers.csv, backports.csv, report.txt}. Needs numpy, scipy.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyse import YEAR, build, load, year_of  # noqa: E402

YEARS = tuple(range(2018, 2027))
INFRA_PREFIX = ("lib", "sysroot", "cuda", "clang", "gcc", "gxx", "gfortran", "llvm", "binutils", "kernel-headers")
INFRA_PART = ("_linux-", "_osx-", "_win-")
SUFFIXES = ("-base", "-core", "-cpu", "-gpu")
BACKPORTS = {"dataclasses": 2018.49, "contextvars": 2018.49, "importlib-metadata": 2019.79,
             "importlib_metadata": 2019.79, "backports.zoneinfo": 2020.76, "graphlib-backport": 2020.76,
             "tomli": 2022.81, "exceptiongroup": 2022.81, "async-timeout": 2022.81, "async_timeout": 2022.81}


def normal(name):
    s = name.lower().replace("_", "-")
    for suf in SUFFIXES:
        if s.endswith(suf):
            return s[: -len(suf)]
    return s


def artifacts(info):
    out = {}
    first = {}
    for n, i in sorted(info.items(), key=lambda kv: (kv[1]["t0"] or 0)):
        key = n.lower().replace("_", "-")
        if n.startswith(INFRA_PREFIX) or any(p in n for p in INFRA_PART):
            out[n] = "infrastructure"
        k = normal(n)
        if k in first and first[k] != n and (info[first[k]]["t0"] or 0) < (i["t0"] or 0):
            out.setdefault(n, "split or rename of " + first[k])
        first.setdefault(k, n)
        first.setdefault(key, n)
    return out


def yearly(children, now):
    """new[p][y], links[y] (2026 scaled to a full year), dependents before year start."""
    scale26 = YEAR / (now - dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc).timestamp())
    new = defaultdict(lambda: defaultdict(float))
    links = defaultdict(float)
    for p, kids in children.items():
        for tc, _ in kids:
            y = year_of(tc)
            w = scale26 if y == 2026 else 1.0
            new[p][y] += w
            links[y] += w
    return new, links, scale26


def attraction(p, new, links, raw_new):
    """A_p(y) for years with at least 10 dependents before y. Returns list of (age, year, A)."""
    out, before, total_before = [], 0.0, 0.0
    age0 = None
    for y in YEARS:
        if before >= 10 and total_before > 0 and links[y] > 0:
            if age0 is None:
                age0 = y
            out.append((y - age0, y, (new[p][y] / links[y]) / (before / total_before)))
        before += raw_new[p][y]
        total_before += raw_links_cache[y]
    return out


raw_links_cache = {}


def ols_hc1(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    inv = np.linalg.inv(X.T @ X)
    b = inv @ X.T @ y
    e = y - X @ b
    n, k = X.shape
    cov = inv @ ((X * e[:, None] ** 2).T @ X) @ inv * n / (n - k)
    return b, np.sqrt(np.diag(cov))


def check():
    # Linear preferential attachment gives A = 1 by construction in expectation.
    rng = np.random.default_rng(0)
    deg = np.ones(200)
    for _ in range(5000):
        p = rng.choice(200, p=deg / deg.sum())
        deg[p] += 1
    share_before = deg / deg.sum()
    new = rng.multinomial(2000, share_before)
    A = (new / 2000) / share_before
    assert abs(np.median(A[deg > 30]) - 1) < 0.15, np.median(A[deg > 30])
    assert normal("matplotlib-base") == "matplotlib" and normal("typing_extensions") == "typing-extensions"
    return "toy: linear preferential attachment gives A near 1; name normalisation as specified"


def main():
    if "--check" in sys.argv:
        print(check())
        return
    print(check())
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    noarch_only = set(load(data, ("noarch",))) - set(load(data, ("linux-64",)))
    info, children = build(recs, now, credit_rule="unit")
    art = artifacts(info)
    new, links, scale26 = yearly(children, now)
    raw_new = defaultdict(lambda: defaultdict(float))
    raw_links = defaultdict(float)
    for p, kids in children.items():
        for tc, _ in kids:
            raw_new[p][year_of(tc)] += 1
            raw_links[year_of(tc)] += 1
    raw_links_cache.update(raw_links)
    total_dep = {p: len(k) for p, k in children.items()}
    res = dict(artifacts_filtered=len(art))

    # ---- 1. layers
    layers = [n for n, i in info.items() if not i["stock"] and not i["base"] and n not in art
              and i["t0"] is not None and 2018 <= year_of(i["t0"]) <= 2022 and total_dep.get(n, 0) >= 50]
    rows, age0, pooled = [], [], []
    slopes = []
    for n in sorted(layers):
        series = attraction(n, new, links, raw_new)
        for a, y, A in series:
            rows.append(dict(package=n, born=year_of(info[n]["t0"]), age=a, year=y, A=A,
                             new=new[n][y], dependents_total=total_dep[n]))
            pooled.append((a, A))
        if series:
            age0.append(series[0][2])
        if len(series) >= 3:
            ag = np.array([s[0] for s in series], float)
            slopes.append(float(np.polyfit(ag, [s[2] for s in series], 1)[0]))
    med0 = float(np.median(age0))
    frac0 = float(np.mean(np.array(age0) > 1))
    rho = stats.spearmanr([p[0] for p in pooled], [p[1] for p in pooled], alternative="less")
    neg = float(np.mean(np.array(slopes) < 0))
    L1 = "holds" if (med0 > 1 and frac0 >= 0.6) else "against" if med0 <= 1 else "unresolved"
    L2 = "holds" if (rho.statistic < 0 and rho.pvalue < 0.05 and neg > 0.5) else \
         "against" if rho.statistic >= 0 else "unresolved"
    res["layers"] = dict(n=len(layers), names=sorted(layers), median_A_age0=med0, share_A_age0_above_1=frac0,
                         spearman_age_A=float(rho.statistic), p_one_sided=float(rho.pvalue),
                         share_negative_slopes=neg, layers_with_slope=len(slopes), L1=L1, L2=L2)
    stock_hubs = sorted((n for n, i in info.items() if i["stock"] and not i["base"] and n not in art),
                        key=lambda n: -total_dep.get(n, 0))[:20]
    res["stock_hubs_A_by_year"] = {n: {y: round(A, 3) for _, y, A in attraction(n, new, links, raw_new)}
                                   for n in stock_hubs}

    # ---- 2. absorption
    def decline(p):
        peak = max(new[p][y] for y in YEARS)
        return (new[p][2024] + new[p][2025]) / 2 / peak if peak > 0 else float("nan"), \
            max(YEARS, key=lambda y: new[p][y])
    found = [b for b in BACKPORTS if b in info]
    bp = {b: decline(b) for b in found if total_dep.get(b, 0) > 0}
    latest_peak = max(v[1] for v in bp.values()) if bp else 2018
    others = [n for n, i in info.items() if not i["base"] and n not in art and n not in BACKPORTS
              and total_dep.get(n, 0) >= 20]
    oth = [decline(n)[0] for n in others if decline(n)[1] <= latest_peak]
    bvals = [v[0] for v in bp.values()]
    mw = stats.mannwhitneyu(bvals, oth, alternative="less") if len(bvals) >= 2 else None
    B1 = ("holds" if mw is not None and np.median(bvals) < np.median(oth) and mw.pvalue < 0.05 else
          "against" if (not bvals) or np.median(bvals) >= np.median(oth) else "unresolved")
    res["absorption"] = dict(found=found, missing=[b for b in BACKPORTS if b not in info],
                             backports={b: dict(decline_ratio=v[0], peak_year=v[1], dependents=total_dep.get(b, 0),
                                                intake={y: round(new[b][y], 1) for y in YEARS})
                                        for b, v in bp.items()},
                             comparison_n=len(oth), median_backports=float(np.median(bvals)) if bvals else None,
                             median_others=float(np.median(oth)), mannwhitney_p=float(mw.pvalue) if mw else None,
                             B1=B1)

    # ---- 3. lock-in
    w0 = now - 2 * YEAR
    data_rows = []
    for n, i in info.items():
        if i["base"] or i["t0"] is None or i["t0"] >= w0:
            continue
        ts = [t for t, _, _ in recs[n] if t is not None]
        p1 = sum(1 for t in ts if w0 - 4 * YEAR <= t < w0 - 2 * YEAR)
        p2 = sum(1 for t in ts if w0 - 2 * YEAR <= t < w0)
        alive = int(any(t >= w0 for t in ts))
        dep = sum(1 for tc, _ in children.get(n, []) if tc < w0)
        data_rows.append(dict(fading=int(p1 >= 4 and p2 < 0.5 * p1), alive=alive, dep=dep,
                              age=max((w0 - i["t0"]) / YEAR, 1e-3), recent=p2,
                              r=int(n.startswith("r-")), noarch=int(n in noarch_only)))

    def lpm(sel):
        y = np.array([r["alive"] for r in sel], float)
        X = np.column_stack([np.log1p([r["dep"] for r in sel]), np.log([r["age"] for r in sel]),
                             np.log1p([r["recent"] for r in sel]), [r["r"] for r in sel], [r["noarch"] for r in sel]])
        b, se = ols_hc1(y, X)
        return dict(n=len(sel), beta_dep=float(b[1]), lo=float(b[1] - 1.96 * se[1]), hi=float(b[1] + 1.96 * se[1]),
                    share_alive=float(y.mean()))
    fading = [r for r in data_rows if r["fading"]]
    k = lpm(fading)
    K1 = "holds" if k["lo"] > 0 else "against" if (k["hi"] < 0 or k["beta_dep"] <= 0) else "unresolved"
    res["lockin"] = dict(fading=k, not_fading=lpm([r for r in data_rows if not r["fading"]]), K1=K1)

    out = HERE / "results"
    out.mkdir(exist_ok=True)
    with open(out / "layers.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in r.items()})
    with open(out / "backports.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["package", "absorbed", "dependents", "peak_year", "decline_ratio", *YEARS])
        for b, v in bp.items():
            w.writerow([b, BACKPORTS[b], total_dep.get(b, 0), v[1], round(v[0], 4),
                        *[round(new[b][y], 1) for y in YEARS]])
    (out / "results.json").write_text(json.dumps(res, indent=1, default=float))
    lines = [f"L1 {L1}, L2 {L2}, B1 {B1}, K1 {K1}",
             "layers: " + json.dumps({kk: v for kk, v in res["layers"].items() if kk != "names"}),
             "absorption: " + json.dumps({kk: v for kk, v in res["absorption"].items() if kk != "backports"}),
             "backports: " + json.dumps(res["absorption"]["backports"]),
             "lock-in: " + json.dumps(res["lockin"])]
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
