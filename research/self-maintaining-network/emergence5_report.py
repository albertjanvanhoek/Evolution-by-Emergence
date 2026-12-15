"""Tables for RESULTS_AMENDMENT_5.md from emergence5_results.json (numpy only).

Run:  python3 emergence5_report.py
Writes emergence5_summary.csv (one row per growth run) and emergence5_report.txt.
Predictions G1, G2, G3', G4 and A1' are those of AMENDMENT_5.md, Addendum 4.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT: list[str] = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def verdict(ok):
    return "HELD" if ok else "FAILED"


def main():
    res = json.loads((HERE / "emergence5_results.json").read_text())
    runs = res["runs"]
    say("Checks:", "; ".join(res["checks"]))
    say("Environment:", res["environment"], "| grid", res["grid"], "| T", res["T"])
    say(f"Largest over all {len(runs)} runs: unfunded loss {max(r['shortfall'] for r in runs):.2e}, "
        f"identity gap {max(r['max_identity_gap'] for r in runs):.2e}, books residual {max(r['books_residual'] for r in runs):.2e}")

    rows = []
    for r in runs:
        ns = r["need_stats"]
        rows.append(dict(test=r["test"], v=r["v"], life=r["life"], aim=r["aim"], seed=r["seed"],
                         functioning=bool(r["functioning"][0]), kept_50=r["kept_at"]["50"],
                         kept_100=r["kept_at"]["100"], kept_150=r["kept_at"]["150"],
                         creach_150=r["reach_at"]["150"], goes_on=r["goes_on"],
                         needs_created=ns["created"], needs_met=ns["met"], needs_faded=ns["faded"],
                         needs_opened=ns["opened"], theta=r["theta"], R_hat=r["R_hat"],
                         contracts=r["contracts"][0], final_B=r["final_B"][0]))
    with open(HERE / "emergence5_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for x in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()})

    G = [x for x in rows if x["test"] == "G"]
    vs = sorted({x["v"] for x in G})
    lives = sorted({x["life"] for x in G})

    def cell(v, life, test="G", aim=False):
        return [x for x in rows if x["test"] == test and x["v"] == v and x["life"] == life and x["aim"] == aim]

    def fn(c):
        return [x for x in c if x["functioning"]]

    say("\n=== G: growth to time 150 (20 seeds per cell) ===")
    say("  v     L      functioning  goes on (share of functioning)  kept sites 50/100/150 (median, functioning)  range at 150   theta   R_hat")
    share = {}
    for v in vs:
        for life in lives:
            c = cell(v, life)
            f_ = fn(c)
            go = sum(x["goes_on"] for x in f_)
            share[(v, life)] = go / len(f_) if f_ else float("nan")
            med = lambda k: np.median([x[k] for x in f_]) if f_ else float("nan")  # noqa: E731
            th = [x["theta"] for x in f_ if x["theta"] is not None]
            rh = [x["R_hat"] for x in f_ if x["R_hat"] is not None]
            rng = (min(x["kept_150"] for x in f_), max(x["kept_150"] for x in f_)) if f_ else (0, 0)
            say(f"  {v:<5} {life:<6} {len(f_):>3} of {len(c):<3}   {go:>3} ({share[(v, life)]:.2f})"
                f"                     {med('kept_50'):>5.0f} {med('kept_100'):>5.0f} {med('kept_150'):>5.0f}"
                f"                       {rng[0]:>4}-{rng[1]:<4}    {np.median(th) if th else float('nan'):.3f}   "
                f"{np.median(rh) if rh else float('nan'):.3f}")
    dead = [x for x in G if not x["functioning"]]
    say(f"  not functioning at 150: {len(dead)} of {len(G)} runs; seeds: {sorted({x['seed'] for x in dead})}")

    say("\n=== Predictions (AMENDMENT_5.md, Addendum 4) ===")
    g1 = all(not any(x["goes_on"] for x in fn(cell(0.0, L))) for L in lives)
    say(f"G1 (v = 0: none goes on): {verdict(g1)} -- true by construction (Addendum 2)")
    say(f"   (connected reach at 150, v = 0, median {np.median([x['creach_150'] for x in fn([y for y in G if y['v'] == 0.0])]):.0f}: "
        "inflated by thin exploration links, Addendum 2)")
    g2_cells = {(v, L): share[(v, L)] for v in (0.5, 1.0) for L in lives}
    g2 = all(not (s_ > 0.05) for s_ in g2_cells.values())
    say(f"G2 (v = 0.5 and 1: at most 5% go on, every L): {verdict(g2)}; shares "
        + ", ".join(f"v={v} L={L:g}: {s_:.2f}" for (v, L), s_ in g2_cells.items()))
    g3a = share[(2.0, 100.0)] >= share[(1.5, 25.0)]
    g3b = share[(1.5, 25.0)] <= share[(1.5, 50.0)] <= share[(1.5, 100.0)]
    say(f"G3' (share at (2,100) >= (1.5,25): {g3a}; at v = 1.5 non-decreasing in L: {g3b}): {verdict(g3a and g3b)}")
    f_all = [x for x in G if x["functioning"] and x["R_hat"] is not None]
    agree = [(x["R_hat"] > 1) == x["goes_on"] for x in f_all]
    say(f"G4 (R_hat > 1 agrees with goes on in >= 85% of functioning runs): {verdict(np.mean(agree) >= 0.85)}; "
        f"agreement {np.mean(agree):.3f} over {len(agree)} runs")
    tab = {(a, b): sum(1 for x in f_all if (x['R_hat'] > 1) == a and x['goes_on'] == b) for a in (True, False) for b in (True, False)}
    say(f"   R_hat > 1 and goes on {tab[(True, True)]}; R_hat > 1 and stops {tab[(True, False)]}; "
        f"R_hat <= 1 and goes on {tab[(False, True)]}; R_hat <= 1 and stops {tab[(False, False)]}")
    say(f"   functioning runs without a resolved need (excluded): {len([x for x in G if x['functioning'] and x['R_hat'] is None])}")
    say("   R_hat (median) by v, all L: " + ", ".join(
        f"v={v}: {np.median([x['R_hat'] for x in f_all if x['v'] == v]):.3f}" for v in vs if any(x['v'] == v for x in f_all)))

    say("\n=== A: aimed search (L = 50), paired with random search on the same seeds ===")
    aim_share = {}
    for v in (1.0, 1.5):
        a = {x["seed"]: x for x in cell(v, 50.0, "A", True)}
        g = {x["seed"]: x for x in cell(v, 50.0)}
        fa, fg = fn(a.values()), fn(g.values())
        aim_share[v] = (np.mean([x["goes_on"] for x in fa]) if fa else 0.0, np.mean([x["goes_on"] for x in fg]) if fg else 0.0)
        say(f"  v = {v}: goes on, aimed {sum(x['goes_on'] for x in fa)} of {len(fa)}, random {sum(x['goes_on'] for x in fg)} of {len(fg)}; "
            f"median kept sites at 150, aimed {np.median([x['kept_150'] for x in fa]) if fa else float('nan'):.0f}, "
            f"random {np.median([x['kept_150'] for x in fg]) if fg else float('nan'):.0f}")
        d = [a[s_]["kept_150"] - g[s_]["kept_150"] for s_ in a if s_ in g and a[s_]["functioning"] and g[s_]["functioning"]]
        say(f"     paired kept sites at 150 (aimed - random, both functioning): higher {sum(1 for x in d if x > 0)}, "
            f"lower {sum(1 for x in d if x < 0)}, tied {sum(1 for x in d if x == 0)}; median {np.median(d) if d else float('nan'):+.0f}")
    a1 = aim_share[1.5][0] >= aim_share[1.5][1] and aim_share[1.0][0] <= 0.05
    say(f"A1' (aimed >= random at v = 1.5: {aim_share[1.5][0]:.2f} vs {aim_share[1.5][1]:.2f}; at v = 1 at most 5% go on: "
        f"{aim_share[1.0][0]:.2f}): {verdict(a1)}")

    text = "\n".join(OUT)
    (HERE / "emergence5_report.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
