"""Exploratory, written after the D78 fit: how much of the work on the commons is upkeep?

For each half-year, the share of builds that went to packages already present at its start
(rebuilds and new versions of existing packages) rather than to packages born in it.
Run from research/package-vortex:
    EBE_DOWNLOAD_TS=1797340577 python3 rsi/explore.py --data DIR
Writes rsi/results/upkeep.csv.
"""
import csv
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from analyse import build, halfyears, load  # noqa: E402
from fit import bounds  # noqa: E402


def main():
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    info, _ = build(recs, now)
    rows = []
    for r in halfyears(info, now):
        a, b = bounds(r["half"])
        b_obs = min(b, now)
        old = new = 0
        for name, rs in recs.items():
            i = info[name]
            if i["base"]:
                continue
            k = sum(1 for t, _, _ in rs if t is not None and a <= t < b_obs)
            if i["stock"] or (i["t0"] is not None and i["t0"] < a):
                old += k
            else:
                new += k
        rows.append(dict(half=r["half"], builds_existing=old, builds_new=new,
                         upkeep_share=round(old / (old + new), 4)))
    out = HERE / "results" / "upkeep.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
