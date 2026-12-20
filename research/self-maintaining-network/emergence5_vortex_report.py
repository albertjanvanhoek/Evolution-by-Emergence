"""Tables for the vortex run of Amendment 5 (Addendum 5) from emergence5_vortex_results.json.

Run:  python3 emergence5_vortex_report.py   -> prints; writes emergence5_vortex_report.txt
Predictions V1 and V2 and the "too small" rule are those of AMENDMENT_5.md, Addendum 5.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT: list[str] = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def main():
    res = json.loads((HERE / "emergence5_vortex_results.json").read_text())
    vx = res["vortex"]
    say(f"kappa {res['kappa']}, clone at {res['t_c']}, lags {res['lags']}, environment {res['environment']}")
    frac = {}
    for v in (0.0, 2.0):
        allp = [x for x in vx if x["v"] == v]
        e = [x for x in allp if x["enrolled"]]
        fn = sum(x["functioning"] for x in allp)
        say(f"\n=== v = {v}: functioning at clone {fn} of {len(allp)}; enrolled {len(e)} ===")
        reasons = dict(not_functioning=sum(not x["functioning"] for x in allp if not x["enrolled"]),
                       small_tranche=sum(x["functioning"] and x["tranche"] < 120 for x in allp if not x["enrolled"]),
                       few_free_edges=sum(x["functioning"] and x["tranche"] >= 120 and x["free_edges"] < 10 for x in allp if not x["enrolled"]))
        say(f"  not enrolled: {reasons}")
        if not e:
            frac[v] = (float("nan"), float("nan"), 0)
            continue
        sp = np.array([x["branches"]["spend"]["spent"] for x in e])
        nl = np.array([x["branches"]["spend"]["n_links"] for x in e])
        tr = np.array([x["tranche"] for x in e])
        say(f"  at clone: kept sites median {np.median([x['kept_at_tc'] for x in e]):.0f}; free edges median "
            f"{np.median([x['free_edges'] for x in e]):.0f}; tranche median {np.median(tr):.0f}; links bought median "
            f"{np.median(nl):.0f} (range {nl.min()}-{nl.max()}); spent median {np.median(sp):.0f}")
        for lag in ("t+20", "t+40"):
            ks = np.array([x["branches"]["spend"][lag]["kept"] for x in e])
            kk = np.array([x["branches"]["keep"][lag]["kept"] for x in e])
            ni = np.array([x["branches"]["spend"][lag]["net_income"] - x["branches"]["keep"][lag]["net_income"] for x in e])
            nm = np.array([x["branches"]["spend"][lag]["needs_met"] - x["branches"]["keep"][lag]["needs_met"] for x in e])
            fs = sum(x["branches"]["spend"][lag]["functioning"] for x in e)
            fk = sum(x["branches"]["keep"][lag]["functioning"] for x in e)
            say(f"  {lag}: kept sites spend more in {int((ks > kk).sum())}, equal {int((ks == kk).sum())}, fewer "
                f"{int((ks < kk).sum())} (medians {np.median(ks):.0f} vs {np.median(kk):.0f}, median difference "
                f"{np.median(ks - kk):+.0f}); extra net income median {np.median(ni):+.0f} (range {ni.min():+.0f} to "
                f"{ni.max():+.0f}); extra needs met median {np.median(nm):+.0f}; functioning {fs} vs {fk}")
        reuse = [x["branches"]["spend"]["reuse"] for x in e]
        say(f"  reuse of bought links by t+40: median contracts per link {np.median([r['median'] for r in reuse]):.1f}; "
            f"share of links used at least once (median over pairs) {np.median([r['share_used'] for r in reuse]):.2f}; "
            f"distinct contracts over bought links, median {np.median([r['distinct_contracts'] for r in reuse]):.0f}")
        ex = np.array([x["extra_net_income"] for x in e])
        ratio = ex / sp
        w2s = np.array([x["branches"]["spend"]["explore_window2"] for x in e])
        w2k = np.array([x["branches"]["keep"]["explore_window2"] for x in e])
        say(f"  payback by t+40: extra net income / amount spent, median {np.median(ratio):.2f} (range {ratio.min():.2f} to {ratio.max():.2f})")
        say(f"  paid back (>= spent) {sum(x['paid_back'] for x in e)} of {len(e)}; against the tranche {sum(x['paid_back_tranche'] for x in e)}")
        say(f"  second-window exploration, spend >= keep {sum(x['second_round'] for x in e)} of {len(e)} "
            f"(medians {np.median(w2s):.0f} vs {np.median(w2k):.0f})")
        say(f"  self-financing criterion {sum(x['criterion'] for x in e)} of {len(e)}")
        frac[v] = (np.mean([x["reach_ahead_40"] for x in e]), np.mean([x["criterion"] for x in e]), len(e))

    say("\n=== Predictions (AMENDMENT_5.md, Addendum 5) ===")
    r2, c2, n2 = frac[2.0]
    r0, c0, n0 = frac[0.0]
    if n2 < 10:
        say(f"Only {n2} pairs enrolled at v = 2: too small to judge (rule in Addendum 5).")
    else:
        v1 = r2 > 0.5 and r0 < 0.5
        v2 = c2 > 0.5 and c0 < 0.5
        say(f"V1 (more kept sites at t+40: v = 2 more than half: {r2:.2f} of {n2}; v = 0 fewer than half: {r0:.2f} of {n0}): "
            f"{'HELD' if v1 else 'FAILED'}")
        say(f"V2 (self-financing criterion: v = 2 more than half: {c2:.2f}; v = 0 fewer than half: {c0:.2f}): "
            f"{'HELD' if v2 else 'FAILED'}")
        say(f"   for cumulative self-financing in this world: {'yes' if c2 > 0.5 else 'no'} (criterion met in {c2:.2f} of pairs at v = 2)")
    text = "\n".join(OUT)
    (HERE / "emergence5_vortex_report.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
