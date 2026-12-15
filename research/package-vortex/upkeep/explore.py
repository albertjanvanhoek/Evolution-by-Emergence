"""Exploratory, written after the D79 run: do automated rebuilds explain the link?

conda-forge rebuilds packages when a dependency they use changes (migrations). A package
with many dependents may also have many dependencies of its own. This repeats T1 and T2
with one more control: the number of a package's own non-base dependencies before the window.
Run from research/package-vortex:
    EBE_DOWNLOAD_TS=1797340577 python3 upkeep/explore.py --data DIR
Writes upkeep/results/explore.json.
"""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from analyse import YEAR, build, load  # noqa: E402
from test_dependents import ols_hc1, table  # noqa: E402


def fit_with(rows, outcome, extra):
    y = np.log1p(np.array([r[outcome] for r in rows], float))
    X = np.column_stack([np.log1p(np.array([r["dependents"] for r in rows], float)),
                         np.log(np.array([r["age"] for r in rows])),
                         np.log1p(np.array([r["past_rate"] for r in rows])),
                         np.array([r["r_pkg"] for r in rows], float),
                         np.array([r["noarch"] for r in rows], float),
                         np.log1p(np.array([r[extra] for r in rows], float))])
    beta, se = ols_hc1(y, X)
    return dict(beta_dep=float(beta[1]), lo=float(beta[1] - 1.96 * se[1]), hi=float(beta[1] + 1.96 * se[1]),
                beta_own_deps=float(beta[6]))


def main():
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    noarch_only = set(load(data, ("noarch",))) - set(load(data, ("linux-64",)))
    info, children = build(recs, now, credit_rule="unit")
    w0 = now - 2 * YEAR
    rows, _ = table(recs, info, children, defaultdict(list), now, noarch_only, defaultdict(int))
    own = {}
    for r in rows:
        deps = set().union(*[d for t, _, d in recs[r["name"]] if t is not None and t < w0]) & set(recs)
        own[r["name"]] = sum(1 for p in deps - {r["name"]} if not info[p]["base"])
    for r in rows:
        r["own_deps"] = own[r["name"]]
    res = dict(note="exploratory, after the run",
               T1=fit_with(rows, "builds", "own_deps"), T2=fit_with(rows, "new_versions", "own_deps"))
    (HERE / "results" / "explore.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
