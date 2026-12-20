"""Tables for RESULTS_AMENDMENT_4.md from emergence4_results.json (numpy only).

Run:  python3 emergence4_report.py
Writes emergence4_summary.csv (one row per run) and emergence4_report.txt (the text below).
Every contrast is paired: same seed, same world history. Contrasts are those frozen in AMENDMENT_4.md.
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


def series(r, key, agg=sum):
    t = np.array([s["t"] for s in r["series"]], dtype=float)
    v = np.array([agg(s[key]) for s in r["series"]], dtype=float)
    return t, v


def window_mean(r, key, a=200.0, b=400.0):
    t, v = series(r, key)
    m = (t >= a) & (t < b)
    return float(v[m].mean()) if m.any() else np.nan


def at_time(r, key, when):
    t, v = series(r, key)
    i = int(np.argmin(np.abs(t - when)))
    return float(v[i]), float(t[i])


def season_ratios(r):
    """Per lean season: lowest conductance inside it over the last level before it."""
    t, c = series(r, "conductance")
    out = []
    for a, b in r["seasons"]:
        before = np.where(t < a)[0]
        inside = (t >= a) & (t < b)
        if len(before) == 0 or not inside.any() or b > t[-1]:
            continue
        pre = c[before[-1]]
        if pre <= 1.0:
            continue
        out.append(float(c[inside].min() / pre))
    return out


def paired(rows, metric, a, b, sel=lambda x: True):
    idx = {(x["arm"], x["seed"]): x[metric] for x in rows if sel(x)}
    d = []
    for (arm, seed), v in idx.items():
        if arm != a or (b, seed) not in idx:
            continue
        w = idx[(b, seed)]
        if v is None or w is None or np.isnan(v) or np.isnan(w):
            continue
        d.append(v - w)
    d = np.array(d)
    if len(d) == 0:
        return "no pairs"
    return (f"median {np.median(d):+.3f}; {a} higher in {int((d > 1e-9).sum())}, lower in "
            f"{int((d < -1e-9).sum())}, tied in {int((np.abs(d) <= 1e-9).sum())} of {len(d)}")


def main():
    res = json.loads((HERE / "emergence4_results.json").read_text())
    runs, vortex = res["runs"], res["vortex"]
    say("Checks:", "; ".join(res["checks"]))
    say("Environment:", res["environment"])

    fp = {}
    for r in runs:
        fp.setdefault((r["test"], r["world"], r["seed"]), set()).add((r["world_fingerprint"], r["arrivals"]))
    say("World history identical across arms within every test, world and seed:", all(len(v) == 1 for v in fp.values()))
    say(f"Largest over all {len(runs)} runs: unfunded loss {max(r['shortfall'] for r in runs):.2e}, "
        f"identity gap {max(r['max_identity_gap'] for r in runs):.2e}, books residual {max(r['books_residual'] for r in runs):.2e}")

    rows = []
    for r in runs:
        fb = np.array(r["final_B"], dtype=float)
        sr = season_ratios(r) if r["test"] == "R3_one" else []
        c240, t240 = at_time(r, "conductance", 240.0) if r["test"] == "R3_durability" else (np.nan, np.nan)
        _, reach = series(r, "reach", agg=max)
        others = np.delete(fb, r["seat"]).sum() if len(fb) > 1 else np.nan
        rows.append(dict(
            test=r["test"], world=r["world"], arm=r["arm"], seed=r["seed"], seat=r["seat"],
            functioning=int(sum(r["functioning"])), solvent=int(sum(r["solvent"])), owns_links=int(sum(r["owns_links"])),
            volume=window_mean(r, "volume"), savings=window_mean(r, "B"), final_savings=float(fb.sum()),
            seat_savings=float(fb[r["seat"]]), others_savings=float(others),
            season_ratio=float(np.mean(sr)) if sr else np.nan, n_seasons=len(sr),
            cond_240=c240, t_240=t240, peak_reach=float(reach.max()) if len(reach) else 0.0,
            top_share=float(fb.max() / fb.sum()) if len(fb) > 1 and fb.sum() > 1.0 else np.nan,
            unpaid_debt=r["unpaid_debt"]))
    with open(HERE / "emergence4_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for x in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()})

    def table(test, world, arms, cols):
        say(f"\n{test}, {world} (medians over seeds; functioning = total over seeds)")
        say("  arm".ljust(18) + "".join(c.rjust(14) for c in cols))
        for a in arms:
            g = [x for x in rows if x["test"] == test and x["world"] == world and x["arm"] == a]
            cells = []
            for c in cols:
                v = np.array([x[c] for x in g], dtype=float)
                if c == "functioning":
                    k = 4 if test == "R3_four" else 1
                    cells.append(f"{int(v.sum()):>8d} of {len(v) * k:>3d}")
                else:
                    cells.append(f"{np.nanmedian(v):14.2f}" if np.isfinite(v).any() else "           n/a")
            say(("  " + a).ljust(18) + "".join(cells))

    sel = lambda test, world: (lambda x: x["test"] == test and x["world"] == world)  # noqa: E731

    say("\n=== R3: one network, memory against none ===")
    for world in ("pi=3.0", "pi=4.0"):
        table("R3_one", world, ["memory", "no_memory"], ["functioning", "volume", "savings", "season_ratio"])
        for m in ("functioning", "volume", "savings", "season_ratio"):
            say(f"    paired {m}: {paired(rows, m, 'memory', 'no_memory', sel('R3_one', world))}")

    say("\n=== R3: durability (grow to 200, stop exploring, lean season 210-240) ===")
    table("R3_durability", "pi=3.0", ["memory", "no_memory"], ["functioning", "cond_240", "final_savings"])
    say(f"    paired conductance at 240: {paired(rows, 'cond_240', 'memory', 'no_memory', sel('R3_durability', 'pi=3.0'))}")
    tt = sorted({x['t_240'] for x in rows if x['test'] == 'R3_durability'})
    say(f"    (sample time used for 240: {tt})")

    say("\n=== R3: four networks, six arms ===")
    arms = ["main", "no_memory", "no_policing", "honest_open", "honest_policed", "solo"]
    table("R3_four", "pi=3.0", arms, ["functioning", "volume", "savings", "top_share", "unpaid_debt"])
    s4 = sel("R3_four", "pi=3.0")
    say("  Primary contrast 1, honest open against solo:")
    for m in ("functioning", "volume", "savings"):
        say(f"    {m}: {paired(rows, m, 'honest_open', 'solo', s4)}")
    say("  Primary contrast 2, memory against none (four networks, main against no_memory):")
    for m in ("functioning", "volume", "savings"):
        say(f"    {m}: {paired(rows, m, 'main', 'no_memory', s4)}")
    say("  Primary contrast 3, free rider (its seat's savings at 400 against the same seat in honest open):")
    say(f"    with policing (main): {paired(rows, 'seat_savings', 'main', 'honest_open', s4)}")
    say(f"    without policing:     {paired(rows, 'seat_savings', 'no_policing', 'honest_open', s4)}")
    say("    the other three networks' combined savings at 400 against honest open:")
    say(f"    with policing (main): {paired(rows, 'others_savings', 'main', 'honest_open', s4)}")
    say(f"    without policing:     {paired(rows, 'others_savings', 'no_policing', 'honest_open', s4)}")
    say("  Primary contrast 4, honest policed against honest open (should be nearly identical):")
    for m in ("functioning", "volume", "savings"):
        say(f"    {m}: {paired(rows, m, 'honest_policed', 'honest_open', s4)}")
    ts = [x for x in rows if x["test"] == "R3_four" and not np.isnan(x["top_share"])]
    say(f"  Concentration: richest network holds more than half the savings in "
        f"{sum(1 for x in ts if x['top_share'] > 0.5)} of {len(ts)} runs with savings left")

    say("\n=== R2: sanity checks on one network ===")
    cols = ["functioning", "volume", "savings", "peak_reach"]
    table("R2_rule", "pi=3.0", ["efficient", "first_run"], cols)
    for m in cols:
        say(f"    paired {m}: {paired(rows, m, 'efficient', 'first_run', sel('R2_rule', 'pi=3.0'))}")
    table("R2_eta", "pi=3.0", ["eta=0.0", "eta=0.05", "eta=0.2", "eta=0.5"], cols)
    for a in ("eta=0.05", "eta=0.2", "eta=0.5"):
        say(f"    {a} against eta=0.0, functioning: {paired(rows, 'functioning', a, 'eta=0.0', sel('R2_eta', 'pi=3.0'))}")
        say(f"    {a} against eta=0.0, peak reach:  {paired(rows, 'peak_reach', a, 'eta=0.0', sel('R2_eta', 'pi=3.0'))}")
    for world in ("pi=2.2", "pi=3.0", "pi=4.0"):
        table("R2_pi", world, ["memory"], cols)

    say("\n=== Vortex test (clone at 30; spend half the balance above reserve on links, or keep it) ===")
    for pi in (3.0, 4.0):
        v = [x for x in vortex if x["pi"] == pi]
        e = [x for x in v if x["enrolled"]]
        say(f"\n  pi = {pi}: enrolled {len(e)} of {len(v)} seeds")
        if not e:
            continue
        sp = np.array([x["branches"]["spend"]["spent"] for x in e])
        tr = np.array([x["tranche"] for x in e])
        say(f"    tranche median {np.median(tr):.2f}; actually spent median {np.median(sp):.2f}; "
            f"pairs with nothing spent: {int((sp <= 0).sum())}")
        for lag in ("t+20", "t+40"):
            hs = np.array([x["branches"]["spend"][lag]["held_connected"] for x in e])
            hk = np.array([x["branches"]["keep"][lag]["held_connected"] for x in e])
            gs = np.array([x["branches"]["spend"][lag]["held_conductance"] for x in e])
            gk = np.array([x["branches"]["keep"][lag]["held_conductance"] for x in e])
            fs = sum(x["branches"]["spend"][lag]["functioning"] for x in e)
            fk = sum(x["branches"]["keep"][lag]["functioning"] for x in e)
            bs = np.array([x["branches"]["spend"][lag]["balance"] for x in e])
            bk = np.array([x["branches"]["keep"][lag]["balance"] for x in e])
            say(f"    {lag}: held pairs reached, spend more in {int((hs > hk + 1e-12).sum())}, equal in "
                f"{int((np.abs(hs - hk) <= 1e-12).sum())}, fewer in {int((hs < hk - 1e-12).sum())}; "
                f"median reach {np.median(hs):.3f} vs {np.median(hk):.3f}; median held conductance "
                f"{np.median(gs):.4f} vs {np.median(gk):.4f}; functioning {fs} vs {fk}; median balance "
                f"{np.median(bs):.1f} vs {np.median(bk):.1f}")
        extra = np.array([x["extra_net_income"] for x in e])
        pb = sum(x["paid_back"] for x in e)
        pb_tr = int((extra >= tr).sum())
        sr = sum(x["second_round"] for x in e)
        cr = sum(x["criterion"] for x in e)
        cr_tr = sum(1 for x in e if x["extra_net_income"] >= x["tranche"] and x["second_round"])
        ex2s = np.array([x["branches"]["spend"]["explore_window2"] for x in e])
        ex2k = np.array([x["branches"]["keep"]["explore_window2"] for x in e])
        say(f"    extra net income by t+40 (spend minus keep): median {np.median(extra):+.2f}, "
            f"range {extra.min():+.2f} to {extra.max():+.2f}")
        say(f"    (b) paid back (extra >= amount spent): {pb} of {len(e)}; against the full tranche: {pb_tr} of {len(e)}")
        say(f"    second-window exploration, spend >= keep: {sr} of {len(e)} "
            f"(medians {np.median(ex2s):.2f} vs {np.median(ex2k):.2f}; strictly more in {int((ex2s > ex2k + 1e-12).sum())})")
        say(f"    full criterion: {cr} of {len(e)} (with the tranche as the bar: {cr_tr} of {len(e)})")
    e = [x for x in vortex if x["enrolled"]]
    say(f"\n  Both pay levels: criterion met in {sum(x['criterion'] for x in e)} of {len(e)} enrolled pairs; "
        f"paid back in {sum(x['paid_back'] for x in e)} of {len(e)}")
    hs = sum(1 for x in e if x["branches"]["spend"]["t+20"]["held_connected"] > x["branches"]["keep"]["t+20"]["held_connected"] + 1e-12)
    say(f"  (a) spend reaches more held pairs at t+20 in {hs} of {len(e)}")

    text = "\n".join(OUT)
    (HERE / "emergence4_report.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
