"""Drifting-world test of D77 (drift/DESIGN.md). Uses #181's machine unchanged.

From research/learning-capacity:  python3 -B -m drift.run [OUTDIR]   (default drift/data)
Standard library only.
"""
from __future__ import annotations

import csv
import json
import sys
from hashlib import sha256
from itertools import combinations
from math import sqrt
from pathlib import Path

from machine import DESIGNED, HARVEST, PAIRS, Machine, renew

SEEDS = 4096
WARM, POST = 20, 60
MUS = (0.0, 0.02, 0.05, 0.1, 0.2)
WIDTHS = (6, 4, 12)
PRIMARY_W, PRIMARY_MU = 6, 0.05
ARMS = ("keep", "erase", "freeze", "singles", "designer")
BLOCKS = {"early": range(1, 21), "late": range(41, 61)}
INDEX = {p: i for i, p in enumerate(PAIRS)}


def uniform(key, n):
    retry = 0
    while True:
        x = int.from_bytes(sha256(f"{key}/{retry}".encode("utf-8")).digest(), "big")
        if x < (1 << 256) // n * n:
            return x % n
        retry += 1


def moves(key, mu):
    x = int.from_bytes(sha256(key.encode("utf-8")).digest()[:8], "big")
    return x < mu * 2 ** 64


def world(w, mu, seed):
    """Regions and plates for rounds 1..WARM+POST. Same for every arm."""
    subsets = list(combinations(range(12), w))
    base = f"D77/{w}/{mu}/{seed}"
    region = subsets[uniform(f"{base}/region/1", len(subsets))]
    regions, plates = [], []
    for r in range(1, WARM + POST + 1):
        if r > 1 and moves(f"{base}/move/{r}", mu):
            region = subsets[uniform(f"{base}/region/{r}", len(subsets))]
        pairs = list(combinations(region, 2))
        plates.append(INDEX[pairs[uniform(f"{base}/plate/{r}", len(pairs))]])
        regions.append(frozenset(region))
    return regions, plates


def step(state, plate, fixed, ledger):
    state, found, bill, _ = renew(state, plate, fixed=fixed)
    assert state is not None and bill.intake == HARVEST
    for k in ("core", "copies", "trials", "issue", "unused"):
        ledger[k] += getattr(bill, k)
    return state, int(found is not None)


def history(w, mu, seed):
    regions, plates = world(w, mu, seed)
    state = Machine()
    ledger = dict(core=0, copies=0, trials=0, issue=0, unused=0)
    for r in range(WARM):
        state, _ = step(state, plates[r], False, ledger)
    starts = {"keep": (state, False), "erase": (Machine(state.generation, ()), False),
              "freeze": (state, True), "singles": (Machine(state.generation, ()), True),
              "designer": (Machine(state.generation, DESIGNED), True)}
    out = {}
    for arm, (s, fixed) in starts.items():
        ledger = dict(core=0, copies=0, trials=0, issue=0, unused=0)
        solved, relevant, held = [], 0, 0
        for t in range(1, POST + 1):
            r = WARM + t - 1
            s, ok = step(s, plates[r], fixed, ledger)
            solved.append(ok)
            if t in BLOCKS["late"]:
                held += len(s.menu)
                relevant += sum(1 for i in s.menu if set(PAIRS[i]) <= regions[r])
        assert sum(ledger.values()) == POST * HARVEST
        out[arm] = dict(solved=solved, relevant=relevant, held=held, ledger=ledger)
    out["menu_at_fork"] = len(state.menu)
    return out


def block_sum(solved, block):
    return sum(solved[t - 1] for t in BLOCKS[block])


def interval(diffs):
    n = len(diffs)
    mean = sum(diffs) / n
    var = sum((d - mean) ** 2 for d in diffs) / (n - 1)
    se = sqrt(var / n)
    return mean, mean - 1.96 * se, mean + 1.96 * se


def setting(w, mu, seeds=SEEDS):
    hs = [history(w, mu, s) for s in range(seeds)]
    rows, diffs = [], []
    for block in BLOCKS:
        size = len(BLOCKS[block])
        per = {arm: [block_sum(h[arm]["solved"], block) / size for h in hs] for arm in ARMS}
        for arm in ARMS:
            rows.append(dict(w=w, mu=mu, arm=arm, block=block, mean_per_round=sum(per[arm]) / seeds))
        for arm in ARMS[1:]:
            m, lo, hi = interval([a - b for a, b in zip(per["keep"], per[arm])])
            diffs.append(dict(w=w, mu=mu, vs=arm, block=block, n=seeds, delta=m, lo=lo, hi=hi))
    extra = {arm: dict(relevant_share=(sum(h[arm]["relevant"] for h in hs) /
                                       max(1, sum(h[arm]["held"] for h in hs))),
                       **{k: sum(h[arm]["ledger"][k] for h in hs) / seeds
                          for k in ("core", "copies", "trials", "issue", "unused")})
             for arm in ARMS}
    fork_menu = sum(h["menu_at_fork"] for h in hs) / seeds
    return rows, diffs, dict(w=w, mu=mu, per_arm=extra, mean_menu_at_fork=fork_menu)


def verdicts(diffs):
    def get(vs, mu):
        return next(d for d in diffs if d["w"] == PRIMARY_W and d["mu"] == mu
                    and d["vs"] == vs and d["block"] == "late")
    erase = [get("erase", mu) for mu in MUS]
    d1 = ("holds" if all(-0.02 < d["lo"] and d["hi"] < 0.02 for d in erase) else
          "against" if any(abs(d["delta"]) >= 0.02 for d in erase) else "unresolved")
    freeze = [get("freeze", mu) for mu in MUS[1:]]
    d2 = ("holds" if all(d["lo"] > 0 for d in freeze) else
          "against" if any(d["delta"] <= 0 for d in freeze) else "unresolved")
    f = [get("freeze", mu)["delta"] for mu in MUS[:4]]
    d3 = "holds" if all(b > a for a, b in zip(f, f[1:])) else "against"
    dz = get("designer", PRIMARY_MU)
    d4 = "holds" if dz["lo"] > 0 else "against" if dz["hi"] < 0 else "unresolved"
    return dict(D1=dict(verdict=d1, late_keep_minus_erase=[d["delta"] for d in erase]),
                D2=dict(verdict=d2, late_keep_minus_freeze=[d["delta"] for d in freeze],
                        lower=[d["lo"] for d in freeze]),
                D3=dict(verdict=d3, late_keep_minus_freeze_mu_0_to_0_1=f,
                        at_0_2=get("freeze", 0.2)["delta"]),
                D4=dict(verdict=d4, delta=dz["delta"], lo=dz["lo"], hi=dz["hi"]))


def write(path, rows):
    with open(path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        for r in rows:
            wr.writerow({k: (f"{v:.10g}" if isinstance(v, float) else v) for k, v in r.items()})


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data"
    out.mkdir(parents=True, exist_ok=True)
    rows, diffs, extras = [], [], []
    for w in WIDTHS:
        for mu in MUS:
            r, d, e = setting(w, mu)
            rows += r
            diffs += d
            extras.append(e)
    v = verdicts(diffs)
    write(out / "means.csv", rows)
    write(out / "differences.csv", diffs)
    (out / "results.json").write_text(json.dumps(dict(verdicts=v, settings=extras), indent=1))
    lines = [f"{k}: {x['verdict']}" for k, x in v.items()]
    lines.append(json.dumps(v))
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
