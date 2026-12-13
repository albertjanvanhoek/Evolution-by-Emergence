"""Amendment 1 (see AMENDMENT_1.md): near-threshold energy, who pays,
growth exponent, and payoff counted over the whole window.

Run:  python amendment.py            (needs numpy; uses simulate.py unchanged)
      python amendment.py --check    (only the equivalence check)

Writes amendment_results.json and amendment_summary.csv.
"""
from __future__ import annotations

import csv
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # find simulate.py even when the script folder is not on the path

import simulate as sim  # noqa: E402
MULTIPLIERS = [1.05, 1.15, 1.3, 1.6, 2.0]
EXPONENTS = [4.0 / 3.0, 1.0, 0.8]
PAYOFF_MULTIPLIERS = [1.15, 1.6, 2.0]
PAYOFF_EXPONENTS = [4.0 / 3.0, 1.0]
T_TRAIN = 120.0
T_ADAPT = 40.0
TAU = 1.0
WARMUP = 10.0
GRAPHS = {"S1": 5, "S2": 5, "S3": 5, "L1": 3}  # graph -> number of seeds


def e_star(spec: sim.GraphSpec) -> float:
    """Survival threshold 2 d sqrt(u delta) of the graph's fixed job."""
    d = len(sim.shortest_path_edges(spec.n_nodes, spec.edges, *spec.fixed_job))
    return 2.0 * d * math.sqrt(sim.U_DEFAULT * sim.DELTA_DEFAULT)


def run_tracked(spec, pairs, e_in, t_total, exp_flow, u_cost, seed,
                init_cond=None, init_balance=None, stochastic_order=False,
                jitter_init=False, tau_switch=TAU):
    """Same dynamics as simulate.run_dynamics, with extra bookkeeping.

    Adds: energy earned, upkeep spent, energy discarded at the cap, share of
    time (after WARMUP) at the cap and at zero, mean resistance served.
    """
    rng = np.random.default_rng(seed)
    m_edges = len(spec.edges)
    if init_cond is None:
        cond = np.full(m_edges, sim.C_INIT, dtype=float)
        if jitter_init:
            cond *= rng.uniform(0.9, 1.1, size=m_edges)
    else:
        cond = init_cond.copy()
    balance = spec.b_init if init_balance is None else float(init_balance)
    n_steps = int(round(t_total / sim.DT))
    switch_steps = max(1, int(round(tau_switch / sim.DT)))
    pair_idx = 0
    if stochastic_order and len(pairs) > 1:
        pair_idx = int(rng.integers(0, len(pairs)))

    earned = upkeep = discarded = 0.0
    steps_cap = steps_zero = steps_counted = 0
    r_served = []
    for step in range(n_steps):
        if step > 0 and step % switch_steps == 0 and len(pairs) > 1:
            if stochastic_order:
                pair_idx = int(rng.integers(0, len(pairs)))
            else:
                pair_idx = (pair_idx + 1) % len(pairs)
        src, snk = pairs[pair_idx]
        r_eff, flows = sim.solve_flow(spec.n_nodes, spec.edges, cond, src, snk)
        earn_rate = max(0.0, e_in - r_eff) if math.isfinite(r_eff) else 0.0
        r_served.append(r_eff)
        phi = balance / (sim.B_REF + balance) if balance > 0.0 else 0.0
        r_req = phi * sim.ALPHA * (np.abs(flows) ** exp_flow)

        earned += earn_rate * sim.DT
        if u_cost > 0.0:
            u_req_step = u_cost * float(np.sum(r_req)) * sim.DT
            b_avail = balance + earn_rate * sim.DT
            if u_req_step > b_avail and u_req_step > 0.0:
                r_actual = r_req * max(0.0, b_avail / u_req_step)
                spend = b_avail
                balance = 0.0
            else:
                r_actual = r_req
                spend = u_req_step
                after = b_avail - spend
                discarded += max(0.0, after - spec.b_max)
                balance = min(spec.b_max, after)
        else:
            r_actual = r_req
            spend = 0.0
            after = balance + earn_rate * sim.DT
            discarded += max(0.0, after - spec.b_max)
            balance = min(spec.b_max, after)
        upkeep += spend
        cond = cond + (r_actual - sim.DELTA_DEFAULT * cond) * sim.DT
        cond[cond < sim.C_DEAD] = 0.0

        if (step + 1) * sim.DT > WARMUP:
            steps_counted += 1
            steps_cap += balance >= spec.b_max - 1e-9
            steps_zero += balance <= 1e-12

    earn_end = []
    for s, t in pairs:
        r_eff, _ = sim.solve_flow(spec.n_nodes, spec.edges, cond, s, t)
        earn_end.append(max(0.0, e_in - r_eff) if math.isfinite(r_eff) else 0.0)
    m_tot = float(np.sum(cond))
    loops, _ = sim.count_loops(spec.n_nodes, spec.edges, cond, sim.C_LOOP)
    finite = [r for r in r_served if math.isfinite(r)]
    return {
        "cond": cond,
        "m_tot": m_tot,
        "loops": loops,
        "survived": bool(m_tot > 1e-2 and np.mean(earn_end) > 0.0),
        "earned": earned,
        "upkeep": upkeep,
        "net_energy": earned - upkeep,
        "discarded": discarded,
        "share_cap": steps_cap / steps_counted if steps_counted else float("nan"),
        "share_zero": steps_zero / steps_counted if steps_counted else float("nan"),
        "share_served": len(finite) / len(r_served),
        "mean_R_served": float(np.mean(finite)) if finite else float("inf"),
        "final_R": sim.solve_flow(spec.n_nodes, spec.edges, cond, *pairs[0])[0] if len(pairs) == 1 else float("nan"),
    }


def equivalence_check(specs) -> list[str]:
    """run_tracked with the original exponent must reproduce simulate.run_dynamics."""
    out = []
    for name in ("S1", "L1"):
        spec = specs[name]
        for pairs, kw in (([spec.fixed_job], dict(seed=0, jitter_init=True)),
                          (spec.train_pairs, dict(seed=100, jitter_init=True, stochastic_order=True))):
            a = sim.run_dynamics(spec, pairs, e_in=1.3 * e_star(spec), t_total=30.0, tau_switch=TAU, **kw)
            b = run_tracked(spec, pairs, 1.3 * e_star(spec), 30.0, sim.EXP_FLOW, sim.U_DEFAULT, **kw)
            ok = np.allclose(a["cond"], b["cond"], rtol=0, atol=1e-12) and math.isclose(a["total_upkeep_spent"], b["upkeep"], abs_tol=1e-9)
            out.append(f"{name} {'fixed' if len(pairs) == 1 else 'changing'}: {'match' if ok else 'MISMATCH'}")
            if not ok:
                raise SystemExit("run_tracked does not reproduce run_dynamics: " + "; ".join(out))
    return out


def held_out(spec, cond, m_tot):
    h = sim.evaluate_held_out(spec.n_nodes, spec.edges, cond, spec.held_pairs)
    ctrl = sim.make_controls(spec, m_tot, cond)["ctrl_a_act"]
    hc = sim.evaluate_held_out(spec.n_nodes, spec.edges, ctrl, spec.held_pairs)
    return h["connected_frac"], h["mean_conductance"], hc["mean_conductance"]


def strip(res):
    return {k: v for k, v in res.items() if k != "cond"}


def main() -> None:
    t0 = time.time()
    specs = sim.make_specs()
    checks = equivalence_check(specs)
    print("Equivalence check:", "; ".join(checks), flush=True)
    if "--check" in sys.argv:
        return

    scan, payoff = [], []
    for name, n_seeds in GRAPHS.items():
        spec = specs[name]
        estar = e_star(spec)
        print(f"{name}: E* = {estar:.2f}", flush=True)
        for m in MULTIPLIERS:
            e_in = m * estar
            for k in EXPONENTS:
                for arm, u in (("paid", sim.U_DEFAULT), ("free", 0.0)):
                    for job in ("fixed", "changing"):
                        for s in range(n_seeds):
                            if job == "fixed":
                                res = run_tracked(spec, [spec.fixed_job], e_in, T_TRAIN, k, u, seed=s, jitter_init=True)
                            else:
                                res = run_tracked(spec, spec.train_pairs, e_in, T_TRAIN, k, u, seed=100 + s,
                                                  jitter_init=True, stochastic_order=True)
                            conn, g, g_ctrl = held_out(spec, res["cond"], res["m_tot"])
                            scan.append({"graph": name, "m": m, "E": e_in, "k": k, "arm": arm, "job": job, "seed": s,
                                         "held_conn": conn, "held_G": g, "ctrl_act_G": g_ctrl, **strip(res)})
                            # Part D: payoff after training in the changing world (paid arm only)
                            if (job == "changing" and arm == "paid" and m in PAYOFF_MULTIPLIERS
                                    and any(math.isclose(k, x) for x in PAYOFF_EXPONENTS)):
                                sp = spec.shift_pairs[0]
                                starts = {"retained": res["cond"],
                                          "fresh": np.full(len(spec.edges), sim.C_INIT)}
                                if res["m_tot"] > 1e-2:
                                    starts["fresh_same_material"] = np.full(len(spec.edges), res["m_tot"] / len(spec.edges))
                                for start, init in starts.items():
                                    p = run_tracked(spec, [sp], e_in, T_ADAPT, k, sim.U_DEFAULT, seed=s,
                                                    init_cond=init, init_balance=spec.b_test)
                                    payoff.append({"graph": name, "m": m, "E": e_in, "k": k, "seed": s,
                                                   "shift": f"{sp[0]}-{sp[1]}", "start": start,
                                                   "trained_m_tot": res["m_tot"], **strip(p)})
        print(f"  done at {time.time() - t0:.0f} s", flush=True)

    out = {"amendment": "AMENDMENT_1.md", "equivalence_check": checks,
           "settings": {"multipliers": MULTIPLIERS, "exponents": EXPONENTS, "t_train": T_TRAIN, "t_adapt": T_ADAPT,
                        "tau_switch": TAU, "warmup": WARMUP, "seeds": GRAPHS},
           "scan": scan, "payoff": payoff, "elapsed_seconds": round(time.time() - t0, 1)}

    def clean(x):
        if isinstance(x, float) and not math.isfinite(x):
            return str(x)
        if isinstance(x, (np.floating,)):
            return clean(float(x))
        if isinstance(x, (np.integer,)):
            return int(x)
        if isinstance(x, (np.bool_,)):
            return bool(x)
        if isinstance(x, dict):
            return {k: clean(v) for k, v in x.items()}
        if isinstance(x, list):
            return [clean(v) for v in x]
        return x

    (HERE / "amendment_results.json").write_text(json.dumps(clean(out), indent=1))

    # Summary table: one row per graph, m, k, job, arm
    keys = ["survived", "loops", "held_conn", "held_G", "ctrl_act_G", "m_tot", "share_cap", "share_zero"]
    groups = {}
    for r in scan:
        groups.setdefault((r["graph"], r["m"], round(r["k"], 4), r["job"], r["arm"]), []).append(r)
    with open(HERE / "amendment_summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["graph", "m", "k", "job", "arm", "n"] + [f"{k}_{s}" for k in keys for s in ("mean", "sd")])
        for (g, m, k, job, arm), rows in sorted(groups.items()):
            vals = []
            for key in keys:
                x = np.array([float(r[key]) for r in rows])
                vals += [round(float(np.mean(x)), 4), round(float(np.std(x)), 4)]
            w.writerow([g, m, k, job, arm, len(rows)] + vals)
    print(f"Done in {time.time() - t0:.1f} s.")


if __name__ == "__main__":
    main()
