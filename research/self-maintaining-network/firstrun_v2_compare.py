"""Compare the first run (results_summary.json) with its repair (results_summary_v2.json).

Run:  python3 firstrun_v2_compare.py
Writes firstrun_v2_changes.csv (every number that differs, by its path in the shared part of the
pipeline) and firstrun_v2_compare.txt (the summary printed below). Parts of the pipeline that were
not repaired should come out identical; that is the reproduction check.
"""
from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT: list[str] = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def num(x):
    if isinstance(x, bool):
        return float(x)
    if isinstance(x, (int, float)):
        return float(x)
    if x in ("inf", "-inf", "nan"):
        return float(x)
    return None


def flatten(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flatten(v, f"{path}/{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flatten(v, f"{path}[{i}]")
    else:
        yield path, x


def same(a, b):
    if a is None or b is None:
        return a == b
    if math.isnan(a) and math.isnan(b):
        return True
    if math.isinf(a) or math.isinf(b):
        return a == b
    return abs(a - b) <= 1e-9 * max(1.0, abs(a), abs(b))


def main():
    v1 = json.loads((HERE / "results_summary.json").read_text())
    v2 = json.loads((HERE / "results_summary_v2.json").read_text())
    shared = ["closure", "small_runs", "tau_runs_s1", "l1_runs", "tau_runs_l1", "l2_runs",
              "feedback_probes", "loop_threshold_sensitivity_L1"]
    changes, totals = [], Counter()
    for sec in shared:
        f1 = dict(flatten(v1[sec], sec))
        f2 = dict(flatten(v2[sec], sec))
        for p, a in f1.items():
            if "planner_detail" in p:
                continue
            b = f2.get(p, "<missing>")
            na, nb = num(a), num(b) if b != "<missing>" else None
            if na is None and nb is None:
                if a != b and not (isinstance(a, str) and a.startswith("L2_seed")):
                    changes.append((sec, p, a, b))
                continue
            totals[sec] += 1
            if not same(na, nb):
                changes.append((sec, p, a, b))
    with open(HERE / "firstrun_v2_changes.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["section", "path", "first_run", "repaired"])
        w.writerows(changes)
    by = Counter(c[0] for c in changes)
    say("Numbers compared and changed, by section of the pipeline:")
    for sec in shared:
        say(f"  {sec}: {by.get(sec, 0)} of {totals.get(sec, 0)} changed")
    nonplanner = [c for c in changes if c[0] in ("small_runs", "tau_runs_s1", "l1_runs", "tau_runs_l1")
                  and "arm3" not in c[1]]
    say(f"Changes outside arm 3 on S1, S2, S3 and L1 (should be none: those parts were not repaired): {len(nonplanner)}")
    for c in nonplanner[:10]:
        say("   ", c)

    say("\nLiterature benchmark (8x8 grid): loops above the threshold, first run -> converged")
    for lab in ("steady_single", "moving_sink"):
        for g, r in v2["literature_check"][lab].items():
            o = v1["literature_check"][lab][g]
            say(f"  {lab}, gamma {g}: loops {o['loops']} -> {r['loops_above_threshold']} "
                f"(any positive: {r['loops_any_positive']}); destinations connected {r['destinations_connected']:.3f}, "
                f"above threshold {r['destinations_connected_above_threshold']:.3f}; "
                f"converged {r['converged']} in {r['iterations']} iterations")

    st = v2["s1_steady_states"]
    say(f"\nS1 steady states at the balance cap (k = {st['k']:.4f}): first run listed "
        f"{v1['s1_exhaustive']['distinct_fixed_point_topologies']} supports; repaired: {st['solutions']} solutions, "
        f"{st['stable_solutions']} stable, {st['within_budget_stable']} of the stable within budget at E = {st['e_in']}")
    for r in st["solutions_list"]:
        say(f"  edges {r['edges']}: {r['n_edges']} links, {r['loops']} loops, M = {r['M']:.4f}, R = {r['R']:.4f}, "
            f"energy needed at cap {r['energy_needed']:.4f}, least below cap {r['least_energy_under_cap']:.4f}, {r['stability']} (largest eigenvalue {r['max_real_eigenvalue']:+.4f})")

    c = v2["closure_v2"]
    say(f"\nClosure on S1: static bound 2d*sqrt(u*delta) = {c['static_bound']:.4f}; best stationary energy needed at or below the cap "
        f"{c['best_stationary_energy_needed']:.4f} (stable: {c['best_stable_energy_needed']:.4f}); local rule survives "
        f"from E = {c['local_rule_survival_threshold']} in the 5.90-6.30 scan (highest dead {c['highest_dead']}, lowest alive {c['lowest_alive']})")
    say("  scan: " + ", ".join(f"{r['e_in']:.2f}{'+' if r['survived'] else '-'}" for r in c["scan"]))

    say("\nPlanner (arm 3), first run -> repaired, per graph and energy (fixed job / changing jobs):")
    for sec in ("small_runs", "l1_runs", "l2_runs"):
        for a, b in zip(v1[sec], v2[sec]):
            pf, pc = b["arm3_planner_fixed"], b["arm3_planner_changing"]
            of, oc = a["arm3_planner_fixed"], a["arm3_planner_changing"]
            det = b.get("planner_detail", [])
            lv = [d.get("m_largest_viable") for d in det]
            say(f"  {b['graph']} E={b['e_in']}: feasible {of['feasible']}/{oc['feasible']} -> {pf['feasible']}/{pc['feasible']}; "
                f"material {of['m_tot']}/{oc['m_tot']} -> {pf['m_tot']}/{pc['m_tot']} "
                f"(largest within budget: {lv[:2]}); shape converged {[d['shape_iteration']['converged'] for d in det[:2]]} (final change {[f"{d['shape_iteration']['final_change']:.1e}" for d in det[:2]]})")

    say("\nL2 graphs rebuilt (first run -> repaired):")
    for g in v2["l2_graphs"]:
        ch = g["checks"]
        say(f"  seed {g['seed']}: {ch['n_edges']} edges (max {ch['max_planar_edges']}), crossings {ch['crossings']}, "
            f"min separation {ch['min_separation']:.4f}, components {ch['components']}")
    for a, b in zip(v1["l2_runs"], v2["l2_runs"]):
        f1, f2 = a["arm1_changing"], b["arm1_changing"]
        say(f"  {a['graph']} -> {b['graph']}: arm 1 changing material {f1['m_tot']['mean']} -> {f2['m_tot']['mean']}, "
            f"loops {f1['loops']['mean']} -> {f2['loops']['mean']}, survived {f1['survived']['mean']} -> {f2['survived']['mean']}")

    text = "\n".join(OUT)
    (HERE / "firstrun_v2_compare.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
