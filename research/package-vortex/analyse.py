"""Does a real reuse ecosystem show the vortex's R? Analysis for PLAN.md (D74).

Run:  python3 analyse.py --check                 tests on a toy channel with known answers
      python3 analyse.py --data DIR              main analysis and sensitivities; DIR holds
                                                 noarch-repodata.json.bz2 and linux-64-repodata.json.bz2
Writes results/results.json, results/cohort_R.csv, results/halfyear.csv, results/report.txt and
results/data_manifest.json (input hashes). Needs numpy and scipy.
"""
from __future__ import annotations

import bz2
import csv
import datetime as dt
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
YEAR = 365.25 * 86400
START_TS = dt.datetime(2018, 1, 1, tzinfo=dt.timezone.utc).timestamp()
MAIN_COHORTS = (2019, 2020, 2021, 2022, 2023)
BASE = {"python", "python_abi", "pypy", "r-base", "perl", "nodejs", "openjdk", "ruby", "julia", "lua", "go",
        "rust", "tk", "tzdata", "ca-certificates", "pip", "setuptools", "wheel", "libgcc", "libgcc-ng",
        "libstdcxx", "libstdcxx-ng", "libgfortran", "libgfortran-ng", "libgfortran5", "libgomp", "libzlib",
        "ucrt", "vc", "vs2015_runtime", "vc14_runtime"}


def is_base(name: str) -> bool:
    return name in BASE or name.startswith("_") or name.startswith("pypy3.")


def to_seconds(ts):
    if not ts:
        return None
    return ts / 1000.0 if ts > 1e11 else float(ts)


# ---------------------------------------------------------------- loading
def load(data_dir: Path, subdirs=("noarch", "linux-64")):
    """name -> list of (timestamp or None, version, frozenset(dep names))."""
    recs = defaultdict(list)
    for sub in subdirs:
        d = json.loads(bz2.decompress((data_dir / f"{sub}-repodata.json.bz2").read_bytes()))
        for r in {**d.get("packages", {}), **d.get("packages.conda", {})}.values():
            deps = frozenset(x.split()[0] for x in r.get("depends", []) if x and not x.startswith("__"))
            recs[r["name"]].append((to_seconds(r.get("timestamp")), r.get("version"), deps))
        del d
    return recs


# ---------------------------------------------------------------- the ledger of births
def build(recs, now, deps_rule="30days", base_rule=True, credit_rule="fraction"):
    """Return per-package facts: t0, stock flag, parents, credits received, maintained, depth."""
    universe = set(recs)
    info = {}
    for name, rs in recs.items():
        ts = [t for t, _, _ in rs if t is not None]
        t0 = min(ts) if ts else None
        stock = (t0 is None) or any(t is None for t, _, _ in rs) or t0 < START_TS
        if deps_rule == "30days" and t0 is not None:
            deps = set().union(*[d for t, _, d in rs if t is not None and t <= t0 + 30 * 86400])
        elif t0 is not None:  # all builds of the first version
            v0 = min(((t, v) for t, v, _ in rs if t is not None))[1]
            deps = set().union(*[d for t, v, d in rs if v == v0])
        else:
            deps = set()
        last = max(ts) if ts else None
        info[name] = dict(t0=t0, stock=stock, deps=(deps & universe) - {name},
                          maintained=bool(last is not None and last >= now - 2 * YEAR), base=is_base(name))
    excluded = (lambda n: info[n]["base"]) if base_rule else (lambda n: False)
    order = sorted((n for n in info if not info[n]["stock"]), key=lambda n: info[n]["t0"])
    children = defaultdict(list)  # parent -> [(child t0, credit)]
    depth = {n: 1 for n in info if info[n]["stock"]}
    for c in order:
        ic = info[c]
        parents = [p for p in ic["deps"] if not excluded(p) and
                   (info[p]["stock"] or (info[p]["t0"] is not None and info[p]["t0"] < ic["t0"]))]
        ic["parents"] = parents
        if parents:
            share = 1.0 / len(parents) if credit_rule == "fraction" else 1.0
            for p in parents:
                children[p].append((ic["t0"], share))
            depth[c] = 1 + max(depth.get(p, 1) for p in parents)
        else:
            depth[c] = 1
    for n in info:
        info[n]["depth"] = depth.get(n, 1)
        info[n].setdefault("parents", [])
    return info, children


def R_window(info, children, name, years):
    t0 = info[name]["t0"]
    return sum(s for tc, s in children.get(name, []) if t0 < tc <= t0 + years * YEAR)


def year_of(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).year


def cohort_members(info, year):
    return [n for n, i in info.items() if not i["stock"] and not i["base"] and year_of(i["t0"]) == year]


def boot_ci(x, reps=2000, seed=0):
    x = np.asarray(x, dtype=float)
    if len(x) == 0:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    means = x[rng.integers(0, len(x), size=(reps, len(x)))].mean(axis=1)
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def cohort_R(info, children, years=3, cohorts=MAIN_COHORTS, subset=None):
    out = {}
    for c in cohorts:
        m = [n for n in cohort_members(info, c) if subset is None or subset(n)]
        r = np.array([R_window(info, children, n, years) for n in m])
        lo, hi = boot_ci(r)
        out[c] = dict(n=len(m), mean=float(r.mean()) if len(r) else float("nan"), lo=lo, hi=hi,
                      median=float(np.median(r)) if len(r) else float("nan"),
                      share_zero=float((r == 0).mean()) if len(r) else float("nan"),
                      max=float(r.max()) if len(r) else float("nan"))
    return out


def halfyears(info, now, first=2019, last=2026):
    """Per-capita offspring rate per half-year (births with at least one parent / stock at start)."""
    births = [i["t0"] for i in info.values() if not i["stock"] and not i["base"] and i["parents"]]
    immig = [i["t0"] for i in info.values() if not i["stock"] and not i["base"] and not i["parents"]]
    alive_from = sorted(i["t0"] if not i["stock"] else -np.inf for i in info.values() if not i["base"])
    rows = []
    for y in range(first, last + 1):
        for h in (1, 2):
            a = dt.datetime(y, 1 if h == 1 else 7, 1, tzinfo=dt.timezone.utc).timestamp()
            b = dt.datetime(y if h == 1 else y + 1, 7 if h == 1 else 1, 1, tzinfo=dt.timezone.utc).timestamp()
            b_obs = min(b, now)
            if b_obs <= a:
                continue
            stock = int(np.searchsorted(alive_from, a, side="left"))
            nb = sum(1 for t in births if a <= t < b_obs)
            ni = sum(1 for t in immig if a <= t < b_obs)
            scale = (b - a) / (b_obs - a)
            rows.append(dict(half=f"{y}H{h}", stock=stock, births=nb, immigrants=ni, observed_share=(b_obs - a) / (b - a),
                             rate=nb * scale / stock if stock else float("nan")))
    return rows


def spearman_less(x, y):
    r = stats.spearmanr(x, y, alternative="less")
    return float(r.statistic), float(r.pvalue)


# ---------------------------------------------------------------- tests on a toy channel
def checks():
    now = dt.datetime(2026, 12, 15, tzinfo=dt.timezone.utc).timestamp()
    t = lambda y, m=1: dt.datetime(y, m, 1, tzinfo=dt.timezone.utc).timestamp()  # noqa: E731
    recs = {
        "old": [(None, "1", frozenset({"python"}))],                     # initial stock
        "a": [(t(2019), "1", frozenset({"python"}))],                     # immigrant 2019
        "b": [(t(2019, 6), "1", frozenset({"a", "python"}))],             # child of a
        "c": [(t(2020), "1", frozenset({"a", "old", "numpy-missing"}))],  # child of a and old (1/2 each)
        "d": [(t(2023), "1", frozenset({"a"})), (t(2025), "2", frozenset({"a"}))],  # child of a after 3 years
        "python": [(None, "3", frozenset())],
        "e": [(t(2020, 3), "1", frozenset({"b"}))],                       # grandchild: depth 3
    }
    info, ch = build(recs, now)
    assert info["old"]["stock"] and not info["a"]["stock"]
    assert info["a"]["parents"] == [] and sorted(info["c"]["parents"]) == ["a", "old"]
    assert abs(R_window(info, ch, "a", 3) - 1.5) < 1e-12        # b (1) + c (1/2); d is after 3 years
    assert abs(R_window(info, ch, "a", 5) - 2.5) < 1e-12        # plus d
    assert info["e"]["depth"] == 3 and info["b"]["depth"] == 2 and info["a"]["depth"] == 1
    assert info["d"]["maintained"] and not info["b"]["maintained"]
    info1, ch1 = build(recs, now, base_rule=False)
    assert sorted(info1["a"]["parents"]) == ["python"]          # without base exclusion python is a parent
    info2, ch2 = build(recs, now, credit_rule="unit")
    assert abs(R_window(info2, ch2, "a", 3) - 2.0) < 1e-12
    hy = {r["half"]: r for r in halfyears(info, now)}
    assert hy["2019H1"]["immigrants"] == 1 and hy["2019H1"]["births"] == 1 and hy["2019H2"]["births"] == 0  # b: 1 June
    assert hy["2019H1"]["stock"] == 1 and hy["2019H2"]["stock"] == 3 and hy["2020H1"]["births"] == 2  # old; old, a, b
    return "toy channel: stock, parents, fractional and unit credit, windows, depth, maintenance, half-years all as expected"


# ---------------------------------------------------------------- main
def manifest(data_dir: Path):
    out = {}
    for f in sorted(data_dir.glob("*-repodata.json.bz2")):
        out[f.name] = dict(sha256=hashlib.sha256(f.read_bytes()).hexdigest(), bytes=f.stat().st_size)
    return out


def analyse(data_dir: Path, now: float):
    res = {}
    recs = load(data_dir)
    info, ch = build(recs, now)
    new = [n for n, i in info.items() if not i["stock"] and not i["base"]]
    res["counts"] = dict(packages=len(info), base=sum(i["base"] for i in info.values()),
                         initial_stock=sum(i["stock"] and not i["base"] for i in info.values()), new=len(new))
    # descriptive: immigrant share by year
    by_year = defaultdict(lambda: [0, 0])
    for n in new:
        y = year_of(info[n]["t0"])
        by_year[y][0 if info[n]["parents"] else 1] += 1
    res["new_by_year"] = {y: dict(children=v[0], immigrants=v[1], immigrant_share=v[1] / sum(v)) for y, v in sorted(by_year.items())}
    # main cohort R
    res["cohort_R3"] = cohort_R(info, ch, 3, (2018,) + MAIN_COHORTS)
    # V1
    main = [res["cohort_R3"][c] for c in MAIN_COHORTS]
    v1_for = sum(c["hi"] >= 1 for c in main)
    v1_against = sum(c["hi"] < 1 for c in main)
    res["V1"] = dict(cohorts_not_excluding_1=v1_for, cohorts_wholly_below_1=v1_against,
                     verdict="HELD" if v1_for >= 3 else ("FAILED" if v1_against >= 3 else "INCONCLUSIVE"))
    # V2
    hy = halfyears(info, now)
    rho, p = spearman_less([r["stock"] for r in hy], [r["rate"] for r in hy])
    res["halfyears"] = hy
    res["V2"] = dict(rho=rho, p_one_sided=p, n=len(hy), verdict="HELD" if (rho < 0 and p < 0.05) else "FAILED")
    # V3
    v3 = {}
    for c in MAIN_COHORTS:
        m = cohort_members(info, c)
        r = [R_window(info, ch, n, 3) for n in m]
        d = [info[n]["depth"] for n in m]
        s = stats.spearmanr(d, r)
        v3[c] = dict(rho=float(s.statistic), p=float(s.pvalue), depth_counts=dict(Counter(d)),
                     mean_R_by_depth={k: float(np.mean([ri for ri, di in zip(r, d) if di == k])) for k in sorted(set(d))})
    neg = sum(v["rho"] < 0 and v["p"] < 0.05 for v in v3.values())
    nonneg = sum(v["rho"] >= 0 for v in v3.values())
    res["V3"] = dict(by_cohort=v3, cohorts_nonnegative=nonneg, cohorts_negative_significant=neg,
                     verdict="HELD" if nonneg >= 3 else ("FAILED" if neg >= 3 else "INCONCLUSIVE"))
    # V4
    v4 = {}
    for c in MAIN_COHORTS:
        m = cohort_members(info, c)
        has = [n for n in m if R_window(info, ch, n, 3) > 0]
        none = [n for n in m if R_window(info, ch, n, 3) == 0]
        a = np.mean([info[n]["maintained"] for n in has]) if has else float("nan")
        b = np.mean([info[n]["maintained"] for n in none]) if none else float("nan")
        table = [[sum(info[n]["maintained"] for n in has), len(has) - sum(info[n]["maintained"] for n in has)],
                 [sum(info[n]["maintained"] for n in none), len(none) - sum(info[n]["maintained"] for n in none)]]
        v4[c] = dict(with_child=len(has), without=len(none), maintained_with=float(a), maintained_without=float(b),
                     fisher_p=float(stats.fisher_exact(table)[1]))
    higher = sum(v["maintained_with"] > v["maintained_without"] for v in v4.values())
    res["V4"] = dict(by_cohort=v4, cohorts_higher=higher,
                     verdict="HELD" if higher == 5 else ("FAILED" if (5 - higher) >= 3 else "NOT HELD AS STATED"))
    # descriptive: concentration of credit 2019-2026
    tot = Counter()
    for p, lst in ch.items():
        for tc, s in lst:
            if tc >= dt.datetime(2019, 1, 1, tzinfo=dt.timezone.utc).timestamp():
                tot[p] += s
    vals = np.array(sorted(tot.values(), reverse=True))
    k = max(1, int(round(0.01 * len(vals))))
    res["concentration"] = dict(parents_with_credit=len(vals), total_credit=float(vals.sum()),
                                top1pct_share=float(vals[:k].sum() / vals.sum()),
                                top10=[(n, round(v, 1)) for n, v in tot.most_common(10)])
    # sensitivities
    sens = {}
    for label, kw in (("S1_no_base_exclusion", dict(base_rule=False)), ("S2_unit_credit", dict(credit_rule="unit")),
                      ("S6_first_version_deps", dict(deps_rule="first_version"))):
        i2, c2 = build(recs, now, **kw)
        hy2 = halfyears(i2, now)
        sens[label] = dict(cohort_R3={c: v["mean"] for c, v in cohort_R(i2, c2, 3).items()},
                           V2_rho=spearman_less([r["stock"] for r in hy2], [r["rate"] for r in hy2]))
    sens["S3_W5"] = {c: v["mean"] for c, v in cohort_R(info, ch, 5, (2019, 2020, 2021)).items()}
    sens["S5_r_packages"] = {c: dict(n=v["n"], mean=v["mean"]) for c, v in cohort_R(info, ch, 3, subset=lambda n: n.startswith("r-")).items()}
    sens["S5_other_packages"] = {c: dict(n=v["n"], mean=v["mean"]) for c, v in cohort_R(info, ch, 3, subset=lambda n: not n.startswith("r-")).items()}
    del recs
    for sub in ("noarch", "linux-64"):
        r3 = load(data_dir, (sub,))
        i3, c3 = build(r3, now)
        hy3 = halfyears(i3, now)
        sens[f"S4_{sub}_only"] = dict(cohort_R3={c: v["mean"] for c, v in cohort_R(i3, c3, 3).items()},
                                       V2_rho=spearman_less([r["stock"] for r in hy3], [r["rate"] for r in hy3]))
        del r3
    res["sensitivity"] = sens
    return res


def main():
    if "--check" in sys.argv:
        print(checks())
        return
    data_dir = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ.get("EBE_DOWNLOAD_TS", "0")) or max(f.stat().st_mtime for f in data_dir.glob("*-repodata.json.bz2"))
    print(checks(), flush=True)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    (out / "data_manifest.json").write_text(json.dumps(dict(
        source="https://conda.anaconda.org/conda-forge/{noarch,linux-64}/repodata.json.bz2",
        download_utc=dt.datetime.fromtimestamp(now, dt.timezone.utc).isoformat(), files=manifest(data_dir)), indent=1))
    res = analyse(data_dir, now)
    res["download_utc"] = dt.datetime.fromtimestamp(now, dt.timezone.utc).isoformat()
    (out / "results.json").write_text(json.dumps(res, indent=1, default=str))
    with open(out / "cohort_R.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cohort", "n", "mean_R3", "ci_lo", "ci_hi", "median", "share_zero", "max"])
        for c, v in res["cohort_R3"].items():
            w.writerow([c, v["n"], round(v["mean"], 4), round(v["lo"], 4), round(v["hi"], 4), v["median"], round(v["share_zero"], 4), v["max"]])
    with open(out / "halfyear.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res["halfyears"][0]))
        w.writeheader()
        w.writerows(res["halfyears"])
    lines = [f"download {res['download_utc']}; counts {res['counts']}"]
    for k in ("V1", "V2", "V3", "V4"):
        v = {kk: vv for kk, vv in res[k].items() if kk != "by_cohort"}
        lines.append(f"{k}: {v}")
    lines.append("cohort R3: " + json.dumps({c: {k: round(x, 3) if isinstance(x, float) else x for k, x in v.items()} for c, v in res["cohort_R3"].items()}))
    lines.append("concentration: " + json.dumps(res["concentration"]))
    lines.append("sensitivity: " + json.dumps(res["sensitivity"], default=str))
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
