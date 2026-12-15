"""Tables for RESULTS_AMENDMENT_5.md from emergence5_results.json (numpy only).

Run:  python3 emergence5_report.py
Writes emergence5_summary.csv (one row per growth run) and emergence5_report.txt.
Predictions G1-G4, V1, V2 and A1 are those frozen in AMENDMENT_5.md.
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
    runs, vortex = res["runs"], res["vortex"]
    half = res["grid"] ** 2 // 2
    say("Checks:", "; ".join(res["checks"]))
    say("Environment:", res["environment"])
    say(f"Largest over all {len(runs)} runs: unfunded loss {max(r['shortfall'] for r in runs):.2e}, "
        f"identity gap {max(r['max_identity_gap'] for r in runs):.2e}, books residual {max(r['books_residual'] for r in runs):.2e}")

    rows = []
    for r in runs:
        ns = r["need_stats"]
        rows.append(dict(test=r["test"], v=r["v"], life=r["life"], aim=r["aim"], seed=r["seed"],
                         functioning=bool(r["functioning"][0]), kept_100=r["kept_at"]["100"],
                         kept_200=r["kept_at"]["200"], kept_300=r["kept_at"]["300"],
                         kept_400=r["kept_at"]["400"], creach_400=r["reach_at"]["400"], goes_on=r["goes_on"],
                         needs_created=ns["created"], needs_met=ns["met"], needs_faded=ns["faded"],
                         theta=r["theta"], R_hat=r["R_hat"], contracts=r["contracts"][0],
                         final_B=r["final_B"][0]))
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

    say("\n=== G: growth (20 seeds per cell) ===")
    say("  v     life  functioning  goes on (of functioning)  median kept sites 100/200/300/400 (functioning)   median theta  median R_hat")
    share = {}
    for v in vs:
        for life in lives:
            c = cell(v, life)
            fn = [x for x in c if x["functioning"]]
            go = sum(x["goes_on"] for x in fn)
            share[(v, life)] = go / len(fn) if fn else float("nan")
            med = lambda k: np.median([x[k] for x in fn]) if fn else float("nan")  # noqa: E731
            th = [x["theta"] for x in fn if x["theta"] is not None]
            rh = [x["R_hat"] for x in fn if x["R_hat"] is not None]
            say(f"  {v:<5} {life:<5} {len(fn):>3} of {len(c):<3}  {go:>3} ({share[(v, life)]:.2f})"
                f"                 {med('kept_100'):>5.0f} {med('kept_200'):>5.0f} {med('kept_300'):>5.0f} {med('kept_400'):>5.0f}"
                f"           {np.median(th) if th else float('nan'):>6.3f}       {np.median(rh) if rh else float('nan'):>6.3f}")

    say("\n=== Predictions ===")
    g1 = all(not any(x["goes_on"] for x in cell(0.0, L) if x["functioning"])
             and (np.median([x["kept_400"] for x in cell(0.0, L) if x["functioning"]]) <= 82
                  if any(x["functioning"] for x in cell(0.0, L)) else True) for L in lives)
    say(f"G1 (v = 0: none goes on; median kept sites at 400 <= 82 in every L): {verdict(g1)} -- true by construction after Addendum 2")
    say(f"   (connected reach at 400, v = 0, median: {np.median([x['creach_400'] for x in G if x['v'] == 0.0 and x['functioning']]):.0f}; inflated by thin exploration links, Addendum 2)")
    g2_cells = {(v, L): share[(v, L)] for v in (0.5, 1.0) for L in lives}
    g2 = all(not (s > 0.05) for s in g2_cells.values())
    say(f"G2 (v = 0.5 and 1: at most 5% of functioning go on, every L): {verdict(g2)}; shares "
        + ", ".join(f"v={v} L={L}: {s:.2f}" for (v, L), s in g2_cells.items()))
    g3a = share[(4.0, 100.0)] > share[(2.0, 25.0)]
    g3b = share[(2.0, 25.0)] <= share[(2.0, 50.0)] <= share[(2.0, 100.0)]
    say(f"G3 (share at (4,100) > (2,25): {g3a}; at v = 2 non-decreasing in L: {g3b}): {verdict(g3a and g3b)}")
    fn_all = [x for x in G if x["functioning"] and x["R_hat"] is not None]
    agree = [(x["R_hat"] > 1) == x["goes_on"] for x in fn_all]
    say(f"G4 (R_hat > 1 agrees with goes on in >= 85% of functioning runs): "
        f"{verdict(np.mean(agree) >= 0.85)}; agreement {np.mean(agree):.3f} over {len(agree)} runs")
    tab = {(a, b): sum(1 for x in fn_all if (x['R_hat'] > 1) == a and x['goes_on'] == b) for a in (True, False) for b in (True, False)}
    say(f"   R_hat > 1 and goes on {tab[(True, True)]}; R_hat > 1, stops {tab[(True, False)]}; "
        f"R_hat <= 1, goes on {tab[(False, True)]}; R_hat <= 1, stops {tab[(False, False)]}")
    nofn = [x for x in G if x["functioning"] and x["R_hat"] is None]
    say(f"   (functioning runs with no resolved need, excluded: {len(nofn)})")

    say("\n=== A: aimed search (exploratory), v in {1, 2}, L = 50 ===")
    for v in (1.0, 2.0):
        a = {x["seed"]: x for x in cell(v, 50.0, "A", True)}
        g = {x["seed"]: x for x in cell(v, 50.0)}
        fa = [x for x in a.values() if x["functioning"]]
        fg = [x for x in g.values() if x["functioning"]]
        say(f"  v = {v}: aimed goes on {sum(x['goes_on'] for x in fa)} of {len(fa)} functioning; random "
            f"{sum(x['goes_on'] for x in fg)} of {len(fg)}; median kept sites at 400 aimed "
            f"{np.median([x['kept_400'] for x in fa]) if fa else float('nan'):.0f}, random "
            f"{np.median([x['kept_400'] for x in fg]) if fg else float('nan'):.0f}")
        d = [a[s]["kept_400"] - g[s]["kept_400"] for s in a if s in g]
        say(f"     paired kept sites at 400 (aimed - random): higher {sum(1 for x in d if x > 0)}, lower "
            f"{sum(1 for x in d if x < 0)}, tied {sum(1 for x in d if x == 0)}")
    a2 = [x for x in cell(2.0, 50.0, "A", True) if x["functioning"]]
    g2_ = [x for x in cell(2.0, 50.0) if x["functioning"]]
    a1 = [x for x in cell(1.0, 50.0, "A", True) if x["functioning"]]
    a_more = (np.mean([x["goes_on"] for x in a2]) if a2 else 0) > (np.mean([x["goes_on"] for x in g2_]) if g2_ else 0)
    a_v1 = (np.mean([x["goes_on"] for x in a1]) if a1 else 0) <= 0.05
    say(f"A1 (aimed > random at v = 2: {a_more}; at v = 1 at most 5% go on: {a_v1}): {verdict(a_more and a_v1)}")

    say("\n=== V: vortex (clone at 50; L = 50; seeds 0-39) ===")
    for v in (0.0, 2.0):
        allp = [x for x in vortex if x["v"] == v]
        e = [x for x in allp if x["enrolled"]]
        say(f"\n  v = {v}: functioning at 50: {sum(x['functioning'] for x in allp)} of {len(allp)}; enrolled {len(e)}")
        if not e:
            continue
        sp = np.array([x["branches"]["spend"]["spent"] for x in e])
        tr = np.array([x["tranche"] for x in e])
        ex = np.array([x["extra_net_income"] for x in e])
        say(f"    tranche median {np.median(tr):.1f}; spent median {np.median(sp):.1f}; links bought median "
            f"{np.median([x['branches']['spend']['n_links'] for x in e]):.0f}")
        for lag in ("t+20", "t+40", "t+100"):
            rs = np.array([x["branches"]["spend"][lag]["kept"] for x in e])
            rk = np.array([x["branches"]["keep"][lag]["kept"] for x in e])
            ns = np.array([x["branches"]["spend"][lag]["net_income"] - x["branches"]["keep"][lag]["net_income"] for x in e])
            nm = np.array([x["branches"]["spend"][lag]["needs_met"] - x["branches"]["keep"][lag]["needs_met"] for x in e])
            say(f"    {lag}: kept sites, spend larger in {int((rs > rk).sum())}, equal {int((rs == rk).sum())}, smaller "
                f"{int((rs < rk).sum())} (medians {np.median(rs):.0f} vs {np.median(rk):.0f}); extra net income median "
                f"{np.median(ns):+.1f}; extra needs met median {np.median(nm):+.1f}")
        reuse = [x["branches"]["spend"]["reuse"] for x in e]
        say(f"    reuse of bought links by t+40: median contracts per link {np.median([r['median'] for r in reuse]):.1f}; "
            f"share of links used at least once (median over pairs) {np.median([r['share_used'] for r in reuse]):.2f}")
        say(f"    paid back (extra >= spent) {sum(x['paid_back'] for x in e)} of {len(e)}; against the tranche "
            f"{sum(x['paid_back_tranche'] for x in e)}; second round {sum(x['second_round'] for x in e)}; "
            f"criterion {sum(x['criterion'] for x in e)} of {len(e)}; extra net income median {np.median(ex):+.1f} "
            f"(range {ex.min():+.1f} to {ex.max():+.1f})")
    def frac(v, key):
        e = [x for x in vortex if x["v"] == v and x["enrolled"]]
        return (sum(x[key] for x in e) / len(e), len(e)) if e else (float("nan"), 0)
    r2, n2 = frac(2.0, "reach_ahead_40")
    r0, n0 = frac(0.0, "reach_ahead_40")
    c2, _ = frac(2.0, "criterion")
    c0, _ = frac(0.0, "criterion")
    if n2 < 10:
        say(f"\nV1, V2: only {n2} pairs enrolled at v = 2: too small to judge (rule in AMENDMENT_5.md)")
    else:
        say(f"\nV1 (reach ahead at t+40: v=2 more than half ({r2:.2f}), v=0 fewer than half ({r0:.2f})): {verdict(r2 > 0.5 and r0 < 0.5)}")
        say(f"V2 (criterion: v=2 more than half ({c2:.2f}), v=0 fewer than half ({c0:.2f})): {verdict(c2 > 0.5 and c0 < 0.5)}")

    text = "\n".join(OUT)
    (HERE / "emergence5_report.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
