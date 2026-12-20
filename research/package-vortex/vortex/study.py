"""The vortex study (vortex/PLAN.md, D82): leverage, new combinations, uptake speed, lasting.

Run from research/package-vortex:
    python3 vortex/study.py --check
    EBE_DOWNLOAD_TS=1797340577 python3 vortex/study.py --data DIR
Writes vortex/results/{results.json, cohorts.csv, report.txt}. Needs numpy, scipy.
"""
from __future__ import annotations

import bz2
import csv
import json
import math
import os
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "emergence"))
from analyse import YEAR, build, load, to_seconds, year_of  # noqa: E402
from study import artifacts  # noqa: E402  (emergence/study.py)

DAY = 86400.0


def load_sizes(data):
    """name -> list of (ts, size, format, subdir)."""
    out = defaultdict(list)
    for sub in ("noarch", "linux-64"):
        d = json.loads(bz2.decompress((data / f"{sub}-repodata.json.bz2").read_bytes()))
        for key, fmt in (("packages", "tarbz2"), ("packages.conda", "conda")):
            for r in d.get(key, {}).values():
                out[r["name"]].append((to_seconds(r.get("timestamp")), r.get("size") or 0, fmt, sub))
        del d
    return out


def closure(start, graph):
    seen, stack = set(), list(start)
    while stack:
        p = stack.pop()
        if p in seen:
            continue
        seen.add(p)
        stack.extend(graph.get(p, ()))
    return seen


def ols_hc1(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    inv = np.linalg.inv(X.T @ X)
    b = inv @ X.T @ y
    e = y - X @ b
    n, k = X.shape
    cov = inv @ ((X * e[:, None] ** 2).T @ X) @ inv * n / (n - k)
    se = np.sqrt(np.diag(cov))
    return dict(slope=float(b[1]), lo=float(b[1] - 1.96 * se[1]), hi=float(b[1] + 1.96 * se[1]), n=int(n))


def novelty(order, parents, seed_sets):
    """order: [(t0, name)] of new packages; parents[name]: parent set; seed_sets: initial stock dependency sets."""
    seen = set()
    for s in seed_sets:
        seen.update(combinations(sorted(s), 2))
    rows = []
    for t0, n in order:
        ps = sorted(parents[n])
        pairs = list(combinations(ps, 2))
        if len(ps) >= 2:
            new = sum(1 for pr in pairs if pr not in seen)
            rows.append(dict(name=n, year=year_of(t0), parents=len(ps), pairs=len(pairs), novel_pairs=new))
        seen.update(pairs)
    return rows


def check():
    g = {"a": {"b"}, "b": {"c"}, "c": {"a"}, "d": set()}
    assert closure({"a"}, g) == {"a", "b", "c"} and closure({"d"}, g) == {"d"}
    rows = novelty([(1.6e9, "x"), (1.7e9, "y")], {"x": {"a", "b"}, "y": {"a", "b", "c"}}, [{"a", "d"}])
    assert rows[0]["novel_pairs"] == 1 and rows[1]["novel_pairs"] == 2, rows
    return "toy: closure with a cycle and novel pairs counted as specified"


def main():
    if "--check" in sys.argv:
        print(check())
        return
    print(check())
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    sizes = load_sizes(data)
    info, children = build(recs, now, credit_rule="unit")
    art = artifacts(info)
    graph = {n: {d for d in i["deps"] if not info[d]["base"]} for n, i in info.items() if not i["base"]}
    new = [n for n, i in info.items() if not i["stock"] and not i["base"] and n not in art and i["t0"] is not None]
    res = dict(new_packages=len(new), artifacts=len(art))
    cohort = defaultdict(lambda: defaultdict(list))

    # ---- 1. leverage
    yl, ys, X = [], [], []
    for n in new:
        i = info[n]
        y = year_of(i["t0"])
        if not 2019 <= y <= 2026:
            continue
        first = [r for r in sizes[n] if r[0] is not None and r[0] <= i["t0"] + 30 * DAY and r[1] > 0]
        if not first:
            continue
        firstb = min(first, key=lambda r: r[0])
        own = float(np.median([r[1] for r in first]))
        stands = len(closure(graph.get(n, set()), graph) - {n})
        yl.append(math.log1p(stands))
        ys.append(math.log(own))
        X.append([i["t0"] / YEAR + 1970, int(firstb[3] == "noarch"), int(n.startswith("r-")), int(firstb[2] == "conda")])
        cohort[y]["stands_on"].append(stands)
        cohort[y]["own_kb"].append(own / 1024)
    X = np.array(X, float)
    lev = ols_hc1(np.array(yl), X)
    own = ols_hc1(np.array(ys), X)
    E = ("holds" if lev["lo"] > 0 and own["lo"] <= 0 else
         "against" if lev["hi"] < 0 or own["lo"] > 0 else "unresolved")
    res["E"] = dict(stands_on_slope=lev, own_size_slope=own, verdict=E)

    # ---- 2. new combinations
    order = sorted((info[n]["t0"], n) for n, i in info.items()
                   if not i["stock"] and not i["base"] and i["t0"] is not None)
    seed = [graph.get(n, set()) for n, i in info.items() if i["stock"] and not i["base"]]
    rows = novelty(order, {n: set(info[n]["parents"]) for _, n in order}, seed)
    for r in rows:
        if 2019 <= r["year"] <= 2026:
            cohort[r["year"]]["novel"].append(int(r["novel_pairs"] > 0))
            cohort[r["year"]]["pair_share"].append((r["novel_pairs"], r["pairs"]))
            if r["parents"] <= 3:
                cohort[r["year"]]["novel_2_3"].append(int(r["novel_pairs"] > 0))

    def pooled(years, key):
        v = [x for y in years for x in cohort[y][key]]
        return sum(v) / len(v), len(v)
    early, ne = pooled(range(2019, 2022), "novel")
    late, nl = pooled(range(2024, 2027), "novel")
    se = math.sqrt(early * (1 - early) / ne + late * (1 - late) / nl)
    diff = late - early
    P = "holds" if diff - 1.96 * se > 0 else "against" if diff + 1.96 * se < 0 else "unresolved"
    res["P"] = dict(early_2019_2021=early, n_early=ne, late_2024_2026=late, n_late=nl,
                    difference=diff, lo=diff - 1.96 * se, hi=diff + 1.96 * se, verdict=P)

    # ---- 3. faster uptake
    times, years = [], []
    for n in new:
        i = info[n]
        y = year_of(i["t0"])
        if not 2019 <= y <= 2023 or i["t0"] + 3 * YEAR > now:
            continue
        kids = sorted(tc for tc, _ in children.get(n, []))
        reached = len(kids) >= 10 and kids[9] - i["t0"] <= 3 * YEAR
        cohort[y]["reach10"].append(int(reached))
        if reached:
            times.append((kids[9] - i["t0"]) / YEAR)
            years.append(y)
            cohort[y]["t10"].append((kids[9] - i["t0"]) / YEAR)
    sp = stats.spearmanr(years, times)
    rho = float(sp.statistic)
    p_less = float(stats.spearmanr(years, times, alternative="less").pvalue)
    p_greater = float(stats.spearmanr(years, times, alternative="greater").pvalue)
    F = "holds" if rho < 0 and p_less < 0.05 else "against" if rho > 0 and p_greater < 0.05 else "unresolved"
    res["F"] = dict(n=len(times), spearman=rho, p_less=p_less, p_greater=p_greater, verdict=F)

    # ---- 4. lasting
    y4, X4 = [], []
    for n in new:
        i = info[n]
        y = year_of(i["t0"])
        if not 2019 <= y <= 2023 or i["t0"] + 3 * YEAR > now:
            continue
        ts = [t for t, _, _ in recs[n] if t is not None]
        alive = int(any(i["t0"] + 2 * YEAR <= t < i["t0"] + 3 * YEAR for t in ts))
        dep2 = sum(1 for tc, _ in children.get(n, []) if tc <= i["t0"] + 2 * YEAR)
        firstb = min((r for r in sizes[n] if r[0] is not None), key=lambda r: r[0], default=None)
        y4.append(alive)
        X4.append([i["t0"] / YEAR + 1970, int(firstb is not None and firstb[3] == "noarch"), int(n.startswith("r-")),
                   math.log1p(len(graph.get(n, ()))), math.log1p(dep2)])
        cohort[y]["alive3"].append(alive)
    last = ols_hc1(np.array(y4, float), np.array(X4, float))
    B = "holds" if last["lo"] > 0 else "against" if last["hi"] < 0 else "unresolved"
    res["B"] = dict(year_slope=last, verdict=B)

    # ---- outputs
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    table = []
    for y in range(2019, 2027):
        c = cohort[y]
        ps = c["pair_share"]
        table.append(dict(
            year=y,
            median_stands_on=float(np.median(c["stands_on"])) if c["stands_on"] else "",
            median_own_kb=round(float(np.median(c["own_kb"])), 1) if c["own_kb"] else "",
            novel_share=round(float(np.mean(c["novel"])), 4) if c["novel"] else "",
            novel_share_2_3_parents=round(float(np.mean(c["novel_2_3"])), 4) if c["novel_2_3"] else "",
            novel_pair_share=round(sum(a for a, _ in ps) / sum(b for _, b in ps), 4) if ps else "",
            reach10_within_3y=round(float(np.mean(c["reach10"])), 4) if c["reach10"] else "",
            median_years_to_10=round(float(np.median(c["t10"])), 3) if c["t10"] else "",
            alive_in_year3=round(float(np.mean(c["alive3"])), 4) if c["alive3"] else "",
            n_leverage=len(c["stands_on"]), n_novelty=len(c["novel"]), n_lasting=len(c["alive3"])))
    with open(out / "cohorts.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    (out / "results.json").write_text(json.dumps(res, indent=1))
    lines = [f"E {E}, P {P}, F {F}, B {B}"] + [f"{k}: {json.dumps(res[k])}" for k in ("E", "P", "F", "B")]
    lines += ["cohorts:"] + [json.dumps(t) for t in table]
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
