"""Reach as a network property (reach/PLAN.md, D86).

Run from research/package-vortex:
    python3 reach/study.py --check
    python3 reach/study.py --data DIR      # DIR holds noarch- and linux-64-repodata.json.bz2 (the D74 download)
Writes reach/results/{snapshots.csv, results.json, report.txt}. Needs numpy and scipy.
"""
from __future__ import annotations

import bisect
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse, stats
from scipy.sparse import csgraph

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyse import YEAR, is_base, load  # noqa: E402

RESULTS = HERE / "results"
DATES = [dt.datetime(y, m, 1, tzinfo=dt.timezone.utc).timestamp() for y in range(2018, 2027) for m in (1, 7)]
SAMPLE, BATCH = 2000, 250
# Change after the first run (D86): dated builds start in late 2017, so a two-year window of them exists
# only from about 2020. The live-node sensitivity therefore uses the 12 dates from 2021-01-01 on.
LIVE_FROM = dt.datetime(2021, 1, 1, tzinfo=dt.timezone.utc).timestamp()


def prepare(recs):
    """name -> (sorted timestamps, deps per timestamped build in that order, deps of untimed builds or None)."""
    out = {}
    for name, rs in recs.items():
        if is_base(name):
            continue
        timed = sorted(((t, d) for t, _, d in rs if t is not None), key=lambda x: x[0])
        untimed = [d for t, _, d in rs if t is None]
        out[name] = ([t for t, _ in timed], [d for _, d in timed], frozenset().union(*untimed) if untimed else None)
    return out


def snapshot(prep, t, live_only=False):
    """Nodes present at t and links from the latest build at or before t."""
    deps = {}
    for name, (ts, ds, untimed) in prep.items():
        i = bisect.bisect_right(ts, t)
        if i:
            if live_only and ts[i - 1] < t - 2 * YEAR:
                continue
            deps[name] = ds[i - 1]
        elif untimed is not None and not live_only:
            deps[name] = untimed
    names = sorted(deps)
    idx = {n: k for k, n in enumerate(names)}
    rows, cols = [], []
    for n, d in deps.items():
        for m in d:
            if m != n and m in idx:
                rows.append(idx[n])
                cols.append(idx[m])
    pairs = set(zip(rows, cols))
    r = np.fromiter((a for a, _ in pairs), int, len(pairs))
    c = np.fromiter((b for _, b in pairs), int, len(pairs))
    g = sparse.csr_matrix((np.ones(len(pairs)), (r, c)), shape=(len(names), len(names)))
    return names, g


def reach_efficiency(g, rng):
    n = g.shape[0]
    src = rng.choice(n, min(SAMPLE, n), replace=False)
    und = ((g + g.T) > 0).astype(float)
    reach, eff = [], []
    for k in range(0, len(src), BATCH):
        b = src[k:k + BATCH]
        d = csgraph.shortest_path(g, directed=True, unweighted=True, indices=b)
        reach += list(np.isfinite(d).sum(axis=1) - 1)
        d = csgraph.shortest_path(und, directed=False, unweighted=True, indices=b)
        with np.errstate(divide="ignore"):
            inv = np.where(np.isfinite(d) & (d > 0), 1.0 / d, 0.0)
        eff += list(inv.sum(axis=1) / (n - 1))
    return float(np.mean(reach)), float(np.median(reach)), float(np.mean(eff))


def slope(x, y):
    r = stats.linregress(x, y)
    t = stats.t.ppf(0.975, len(x) - 2)
    return dict(slope=float(r.slope), lo=float(r.slope - t * r.stderr), hi=float(r.slope + t * r.stderr))


def verdict(s, at):
    return "holds" if s["lo"] > at else "against" if s["hi"] < at else "unresolved"


def run(prep, live_only):
    rng = np.random.default_rng(0)
    rows = []
    for t in DATES:
        if live_only and t < LIVE_FROM:
            continue
        names, g = snapshot(prep, t, live_only)
        mr, md, ef = reach_efficiency(g, rng)
        day = dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat()
        rows.append(dict(date=day, year=round(2018 + (t - DATES[0]) / YEAR, 3), nodes=len(names), links=int(g.nnz),
                         links_per_node=round(g.nnz / len(names), 4), mean_reach=round(mr, 3), median_reach=md,
                         efficiency=round(ef, 6)))
        print(day, len(names), g.nnz, round(mr, 2), round(ef, 5), flush=True)
    lnN = np.log([r["nodes"] for r in rows])
    out = dict(N1=slope(lnN, np.log([r["links"] for r in rows])),
               N2=slope(lnN, np.log([r["mean_reach"] for r in rows])),
               N3=slope([r["year"] for r in rows], [r["efficiency"] for r in rows]),
               reach_growth_per_year=slope([r["year"] for r in rows], np.log([r["mean_reach"] for r in rows])),
               links_per_node_growth_per_year=slope([r["year"] for r in rows], np.log([r["links_per_node"] for r in rows])),
               nodes_growth_per_year=slope([r["year"] for r in rows], lnN))
    out["N1"]["verdict"] = verdict(out["N1"], 1.0)
    out["N2"]["verdict"] = verdict(out["N2"], 0.0)
    out["N3"]["verdict"] = verdict(out["N3"], 0.0)
    return rows, out


def main(data_dir: Path):
    prep = prepare(load(data_dir))
    RESULTS.mkdir(exist_ok=True)
    res, lines = {}, []
    for key, live in (("all_nodes", False), ("live_nodes", True)):
        rows, out = run(prep, live)
        res[key] = out
        with open(RESULTS / f"snapshots_{key}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        for k in ("N1", "N2", "N3"):
            s = out[k]
            lines.append(f"{k} {key} {s['verdict']} (slope {s['slope']:.4f}, {s['lo']:.4f} to {s['hi']:.4f})")
        for k in ("reach_growth_per_year", "links_per_node_growth_per_year", "nodes_growth_per_year"):
            s = out[k]
            lines.append(f"   {k} {key}: {s['slope']:.4f} ({s['lo']:.4f} to {s['hi']:.4f})")
    (RESULTS / "results.json").write_text(json.dumps(res, indent=1))
    (RESULTS / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def check():
    # a -> b -> c, d -> c; base package dropped; e appears later
    recs = {"a": [(1.0, "1", frozenset({"b", "python"}))], "b": [(1.0, "1", frozenset({"c"}))],
            "c": [(None, "1", frozenset())], "d": [(1.0, "1", frozenset({"c"})), (5.0, "2", frozenset({"a"}))],
            "e": [(9.0, "1", frozenset({"a"}))], "python": [(None, "1", frozenset())]}
    prep = prepare(recs)
    names, g = snapshot(prep, 2.0)
    assert names == ["a", "b", "c", "d"] and g.nnz == 3
    names, g = snapshot(prep, 6.0)
    assert g.nnz == 3 and g[names.index("d"), names.index("a")] == 1
    assert len(snapshot(prep, 10.0)[0]) == 5
    d = csgraph.shortest_path(g, directed=True, unweighted=True)
    assert (np.isfinite(d).sum(axis=1) - 1).tolist() == [2, 1, 0, 3]
    global SAMPLE
    old, SAMPLE = SAMPLE, 10
    mr, md, ef = reach_efficiency(g, np.random.default_rng(0))
    SAMPLE = old
    assert abs(mr - 1.5) < 1e-12
    # path graph of 4 nodes, undirected: efficiency = (1+1/2+1/3)*2+(1+1+1/2)*2 / (4*3)
    assert abs(ef - ((1 + 0.5 + 1 / 3) * 2 + (1 + 1 + 0.5) * 2) / 12) < 1e-12
    s = slope(np.log([10, 20, 40]), np.log([10, 40, 160]))
    assert abs(s["slope"] - 2) < 1e-9
    return "checks passed"


if __name__ == "__main__":
    if "--check" in sys.argv:
        print(check())
    if "--data" in sys.argv:
        main(Path(sys.argv[sys.argv.index("--data") + 1]))
