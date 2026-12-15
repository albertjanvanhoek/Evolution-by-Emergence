"""Run the comparisons frozen in ceiling/DESIGN.md and score predictions C1-C3.

From research/prime-organizations:  python3 -B -m ceiling.run [OUTDIR]
Writes primary.csv, caps.csv, equal.csv, sizes.csv, results.json and report.txt
(default OUTDIR: ceiling/data).
"""
from __future__ import annotations

import csv
import json
import sys
from math import fsum
from pathlib import Path

from ceiling import model as cm

A, B = 1057, 4681
PRIMARY_CAP = 9


def row(name, res, extra):
    s = cm.summary(name, res)
    w15 = s["share_within_15"]
    return dict(arm=name, **extra, inv_N=res["inv_N"],
                composite_share=s["composite_share"],
                share15_A=w15.get(A, 0.0), share15_B=w15.get(B, 0.0),
                share15_ring=w15.get(0, 0.0))


def primary():
    rows = []
    for name in cm.ARMS:
        res = cm.critical(name, PRIMARY_CAP)
        rows.append(row(name, res, dict(regime="-", lam=0.0, H_c=res["H_c"])))
    for name in ("A", "B", "AB", "X"):
        for regime in cm.REGIMES:
            for lam in cm.LAMBDAS[1:]:
                res = cm.critical(name, PRIMARY_CAP, regime, lam)
                rows.append(row(name, res, dict(regime=regime, lam=lam, H_c=res["H_c"])))
    ref = next(r for r in rows if r["arm"] == "R")["inv_N"]
    for r in rows:
        r["N_rel"] = ref / r["inv_N"]
    return rows


def caps():
    rows = []
    for cap in cm.CAPS:
        group = []
        for name in cm.ARMS:
            res = cm.critical(name, cap)
            group.append(row(name, res, dict(cap=cap, regime="-", lam=0.0, H_c=res["H_c"])))
        for lam in cm.LAMBDAS[1:]:
            res = cm.critical("X", cap, "U", lam)
            group.append(row("X", res, dict(cap=cap, regime="U", lam=lam, H_c=res["H_c"])))
        ref = group[0]["inv_N"]
        for r in group:
            r["N_rel"] = ref / r["inv_N"]
        rows.extend(group)
    return rows


def equal():
    rows = []
    for name in cm.ARMS:
        res = cm.critical_equal(name, PRIMARY_CAP)
        rows.append(row(name, res, dict(regime="-", lam=0.0, phi_c=res["phi_c"])))
    for lam in cm.LAMBDAS[1:]:
        res = cm.critical_equal("X", PRIMARY_CAP, regime="U", lam=lam)
        rows.append(row("X", res, dict(regime="U", lam=lam, phi_c=res["phi_c"])))
    ref = rows[0]["inv_N"]
    for r in rows:
        r["N_rel"] = ref / r["inv_N"]
    return rows


def verdicts(rows):
    """Score C1, C2, C3a, C3b on one group of rows (one cap, one ceiling)."""
    base = {r["arm"]: r for r in rows if r["lam"] == 0.0}
    c1 = abs(base["B"]["N_rel"] - base["A"]["N_rel"])          # relative to R already
    c2 = base["AB"]["share15_B"] - base["AB"]["share15_A"]
    c3a = base["X"]["N_rel"] - 1.0
    u = [base["X"]] + sorted((r for r in rows if r["arm"] == "X" and r["regime"] == "U"),
                             key=lambda r: r["lam"])
    nrel = [r["N_rel"] for r in u]
    comp = [r["composite_share"] for r in u]
    c3b = all(b < a for a, b in zip(nrel, nrel[1:])) and all(b < a for a, b in zip(comp, comp[1:]))
    return dict(C1=dict(value=c1, holds=c1 < 0.01), C2=dict(value=c2, holds=c2 > 0),
                C3a=dict(value=c3a, holds=c3a >= 0),
                C3b=dict(N_rel=nrel, composite=comp, holds=c3b))


def simulation_check():
    out = {}
    for name in ("R", "B"):
        h_sim, _ = cm.simulate(name, PRIMARY_CAP, 15.0, generations=4000)
        out[name] = dict(sH_after_4000=h_sim, H_c=cm.critical(name, PRIMARY_CAP)["H_c"])
    return out


def write(path, rows):
    keys = list(rows[0])
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.12g}" if isinstance(v, float) else v) for k, v in r.items()})


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data"
    out.mkdir(parents=True, exist_ok=True)
    p, k, e = primary(), caps(), equal()
    v_primary = verdicts([r for r in p if r["regime"] in ("-", "U")])
    v_caps = {cap: verdicts([r for r in k if r["cap"] == cap]) for cap in cm.CAPS}
    v_equal = verdicts(e)
    robust = {}
    for key in ("C1", "C2", "C3a", "C3b"):
        n_caps = sum(v[key]["holds"] for v in v_caps.values())
        robust[key] = dict(primary=v_primary[key]["holds"], caps_holding=n_caps,
                           equal_ceiling=v_equal[key]["holds"],
                           robust=v_primary[key]["holds"] and n_caps >= 15 and v_equal[key]["holds"])
    sizes = []
    for name in cm.ARMS:
        s = cm.summary(name, cm.critical(name, PRIMARY_CAP))
        sizes.append(dict(arm=name, **{str(n): v for n, v in s["by_size"].items()}))
    order = {}
    for lam in cm.LAMBDAS[1:]:
        n = {r["regime"]: r["N_rel"] for r in p if r["arm"] == "X" and r["lam"] == lam}
        order[str(lam)] = n["F3"] >= n["F"] >= n["U"]
    sim = simulation_check()
    write(out / "primary.csv", p)
    write(out / "caps.csv", k)
    write(out / "equal.csv", e)
    write(out / "sizes.csv", sizes)
    res = dict(primary=v_primary, equal=v_equal, caps={str(c): v for c, v in v_caps.items()},
               robustness=robust, check_F3_F_U_order=order, simulation_check=sim)
    (out / "results.json").write_text(json.dumps(res, indent=1))
    lines = [f"{key}: primary {r['primary']}, caps {r['caps_holding']}/19, equal ceiling {r['equal_ceiling']}, robust {r['robust']}"
             for key, r in robust.items()]
    lines.append("primary values: " + json.dumps({k: {kk: vv for kk, vv in v.items() if kk != 'holds'} for k, v in v_primary.items()}))
    lines.append("check F3 >= F >= U capacity for X: " + json.dumps(order))
    lines.append("simulation check: " + json.dumps(sim))
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
