#!/usr/bin/env python3
"""Task 6: a minimal dynamic vortex on the derived costs of BRIDGE.md.

Deterministic: no randomness, ties broken by coordinates. No third-party
packages or network access. Runs in well under a second per configuration.

World: a strip of grid sites. Field A on the left, field B on the right, a gap
between them. Label A has value only inside field A, label B only inside field
B; a site holding both has value only in the gap (a combination).
Costs (proved in BRIDGE.md, wire-buying model): copying one label to z costs
d(z, holders); combining both at z costs d(z, H_A) + d(z, H_B).
Loop per period: income from held sites, minus upkeep, gives slack L; a share
beta of slack goes into a fund; the fund buys steps in order of payback
(cost / value per period); what it cannot afford is saved.
Ablation: combined sites are not kept as sources (they still yield value but
later steps cannot draw on them), and pay no source upkeep.
"""

from __future__ import annotations

import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

Point = tuple[int, int]
ROWS = 3
FIELD_W = 4


@dataclass
class Config:
    gap: int = 6            # number of gap columns; field edges are gap+1 apart
    beta: float = 0.5       # share of slack put into the fund each period
    v1: float = 0.2         # value per period of a label inside its own field
    v2: float = 1.0         # value per period of a combination in the gap
    h1: float = 0.02        # upkeep per held single label per period
    h2: float = 0.02        # upkeep per held combination per period
    h_src: float = 0.05     # extra upkeep per combination kept as a source
    reuse: bool = True      # False: ablation, combinations are not sources
    periods: int = 150
    rule: str = "payback"   # "payback" or "cheapest": which affordable step first
    storage: bool = True    # False: unspent fund expires at the end of each period
    max_payback: float | None = None  # if set, steps with a longer payback are never bought
    retention: str = "fixed"  # "fixed" (kept iff reuse) or "decide" (online)
    decide_horizon: int = 10  # periods of upkeep a kept source must earn back
    start_full: bool = False  # start with both fields fully held (isolates the leap)


@dataclass
class State:
    held_a: set = field(default_factory=set)
    held_b: set = field(default_factory=set)
    combos: set = field(default_factory=set)
    kept: set = field(default_factory=set)
    released: set = field(default_factory=set)
    fund: float = 0.0


def geometry(cfg: Config):
    a = [(x, y) for x in range(FIELD_W) for y in range(ROWS)]
    g = [(x, y) for x in range(FIELD_W, FIELD_W + cfg.gap) for y in range(ROWS)]
    b0 = FIELD_W + cfg.gap
    b = [(x, y) for x in range(b0, b0 + FIELD_W) for y in range(ROWS)]
    return a, g, b


def dist(u: Point, v: Point) -> float:
    return math.hypot(u[0] - v[0], u[1] - v[1])


def d_set(z: Point, holders) -> float:
    return min(dist(z, h) for h in holders)


def sources(st: State, cfg: Config):
    if cfg.retention == "decide":
        extra = st.kept
    else:
        extra = st.combos if cfg.reuse else set()
    return st.held_a | extra, st.held_b | extra


def source_saving(c, st: State, cfg: Config, g) -> float:
    """One-off savings on unvisited gap targets if c stays a source (declared heuristic)."""
    src_a, src_b = sources(st, cfg)
    wa, wb = (src_a - {c}) | set(), (src_b - {c}) | set()
    wa = wa if wa else src_a
    wb = wb if wb else src_b
    total = 0.0
    for z in g:
        if z in st.combos:
            continue
        with_c = d_set(z, src_a | {c}) + d_set(z, src_b | {c})
        without = d_set(z, wa) + d_set(z, wb)
        total += max(0.0, without - with_c)
    return total


def candidates(st: State, cfg: Config, a, g, b):
    src_a, src_b = sources(st, cfg)
    out = []
    for z in a:
        if z not in st.held_a:
            out.append((d_set(z, src_a) / cfg.v1, d_set(z, src_a), z, "step_A"))
    for z in b:
        if z not in st.held_b:
            out.append((d_set(z, src_b) / cfg.v1, d_set(z, src_b), z, "step_B"))
    for z in g:
        if z not in st.combos:
            cost = d_set(z, src_a) + d_set(z, src_b)
            out.append((cost / cfg.v2, cost, z, "combine"))
    if cfg.max_payback is not None:
        out = [c for c in out if c[0] <= cfg.max_payback + 1e-12]
    if cfg.rule == "cheapest":
        out.sort(key=lambda c: (round(c[1], 12), round(c[0], 12), c[2]))
    else:
        out.sort(key=lambda c: (round(c[0], 12), round(c[1], 12), c[2]))
    return out


def run(cfg: Config) -> dict:
    a, g, b = geometry(cfg)
    st = State(held_a={(0, 1)}, held_b={(FIELD_W + cfg.gap + FIELD_W - 1, 1)})
    if cfg.start_full:
        st.held_a, st.held_b = set(a), set(b)
    events = []
    slack_series = []
    kept_series = []
    for t in range(cfg.periods):
        if cfg.retention == "decide":
            for c in sorted(st.kept):
                if source_saving(c, st, cfg, g) <= cfg.h_src * cfg.decide_horizon + 1e-12:
                    st.kept.discard(c)
                    st.released.add(c)
                    events.append({"t": t, "kind": "release", "site": list(c), "cost": 0.0})
        kept_series.append(len(st.kept))
        income = cfg.v1 * (len(st.held_a) + len(st.held_b)) + cfg.v2 * len(st.combos)
        upkeep = cfg.h1 * (len(st.held_a) + len(st.held_b)) + cfg.h2 * len(st.combos)
        if cfg.retention == "decide":
            upkeep += cfg.h_src * len(st.kept)
        elif cfg.reuse:
            upkeep += cfg.h_src * len(st.combos)
        slack = income - upkeep
        slack_series.append(round(slack, 9))
        if not cfg.storage:
            st.fund = 0.0
        st.fund += cfg.beta * slack
        while True:
            cands = candidates(st, cfg, a, g, b)
            if not cands:
                break
            if cfg.rule == "cheapest":
                affordable = [c for c in cands if c[1] <= st.fund + 1e-12]
                if not affordable:
                    break
                payback, cost, z, kind = affordable[0]
            else:
                payback, cost, z, kind = cands[0]
                if cost > st.fund + 1e-12:
                    break  # save for the best-payback step
            st.fund -= cost
            if kind == "step_A":
                st.held_a.add(z)
            elif kind == "step_B":
                st.held_b.add(z)
            else:
                st.combos.add(z)
                if cfg.retention == "decide" and source_saving(z, st, cfg, g) > cfg.h_src * cfg.decide_horizon + 1e-12:
                    st.kept.add(z)
            events.append({"t": t, "kind": kind, "site": list(z), "cost": round(cost, 9)})
    return {"events": events, "slack": slack_series, "final_combos": len(st.combos),
            "gap_sites": len(g), "kept_series": kept_series, "kept_at_end": len(st.kept)}


def summarize(cfg: Config, res: dict) -> dict:
    ev = [e for e in res["events"] if e["kind"] != "release"]
    steps = [e for e in ev if e["kind"] != "combine"]
    combos = [e for e in ev if e["kind"] == "combine"]
    t_fields_full = max(e["t"] for e in steps) if steps else (0 if cfg.start_full else None)
    first = combos[0] if combos else None
    distance_between = cfg.gap + 1
    out = {
        "gap_columns": cfg.gap,
        "distance_between_fields": distance_between,
        "fields_full_at": t_fields_full,
        "first_combination_at": first["t"] if first else None,
        "first_combination_cost": first["cost"] if first else None,
        "wait_after_fields_full": (first["t"] - t_fields_full) if first and t_fields_full is not None else None,
        "combos_in_5_periods_after_first": sum(1 for e in combos if first and first["t"] <= e["t"] < first["t"] + 5),
        "combos_in_10_periods_after_first": sum(1 for e in combos if first and first["t"] <= e["t"] < first["t"] + 10),
        "gap_full_at": (max(e["t"] for e in combos) if len(combos) == res["gap_sites"] else None),
        "combos_by_end": res["final_combos"],
        "gap_sites": res["gap_sites"],
        "largest_later_combo_cost": max((e["cost"] for e in combos[1:]), default=None),
        "total_spent": round(sum(e["cost"] for e in ev), 6),
    }
    return out


def snapshot_transfer(cfg_gap: int, h_src: float, horizon: int, gross: float) -> dict:
    """Transfer test of the vortex plan: state right after the first combination,
    held-out targets = gap sites not yet combined, same gross budget,
    B+ = gross - source upkeep over the horizon for the kept site, B- = gross."""
    cfg = Config(gap=cfg_gap, h_src=h_src)
    a, g, b = geometry(cfg)
    res = run(cfg)
    first = next(e for e in res["events"] if e["kind"] == "combine")
    c = tuple(first["site"])
    held_a, held_b = set(a), set(b)
    targets = [z for z in g if z != c]

    def reach(sources_a, sources_b, combos_as_sources, budget):
        sa, sb, done, spent = set(sources_a), set(sources_b), [], 0.0
        remaining = list(targets)
        while remaining:
            costs = sorted((d_set(z, sa) + d_set(z, sb), z) for z in remaining)
            cost, z = costs[0]
            if spent + cost > budget + 1e-12:
                break
            spent += cost
            done.append(z)
            remaining.remove(z)
            if combos_as_sources:
                sa.add(z); sb.add(z)
        return len(done)

    b_plus = gross - h_src * horizon
    kept = reach(held_a | {c}, held_b | {c}, True, b_plus)
    ablated = reach(held_a, held_b, False, gross)
    return {"gap": cfg_gap, "h_src": h_src, "horizon": horizon, "gross_budget": gross,
            "budget_kept": round(b_plus, 9), "held_out_targets": len(targets),
            "reached_kept": kept, "reached_ablated": ablated}


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def main() -> None:
    results: dict = {}

    base = Config()
    res = run(base)
    s = summarize(base, res)
    results["baseline"] = {"config": base.__dict__, "summary": s,
                           "events": res["events"]}
    require(s["first_combination_cost"] >= s["distance_between_fields"] - 1e-9,
            "the first combination must cost at least the distance between fields (BRIDGE.md)")

    # Waiting time against the distance between fields.
    by_gap = []
    for gap in [2, 4, 6, 8, 10, 12]:
        cfg = Config(gap=gap)
        by_gap.append(summarize(cfg, run(cfg)))
    results["by_distance"] = by_gap

    # Waiting time against the share of slack invested.
    by_beta = []
    for beta in [0.25, 0.5, 1.0]:
        cfg = Config(beta=beta)
        sm = summarize(cfg, run(cfg))
        sm["beta"] = beta
        by_beta.append(sm)
    results["by_beta"] = by_beta

    # Kept versus ablated combinations, across source upkeep, same gross budget rule.
    transfer = []
    KEYS = ["first_combination_at", "combos_in_10_periods_after_first", "gap_full_at", "combos_by_end", "largest_later_combo_cost"]
    for h_src in [0.0, 0.05, 0.5, 1.5]:
        kept = Config(h_src=h_src)
        ablated = Config(h_src=h_src, reuse=False)
        sk, sa = summarize(kept, run(kept)), summarize(ablated, run(ablated))
        transfer.append({"h_src": h_src,
                         "kept": {k: sk[k] for k in KEYS},
                         "ablated": {k: sa[k] for k in KEYS}})
    results["kept_vs_ablated"] = transfer

    # Step 1 of DYNAMICS.md section 4: other spending rules.
    rules = []
    for name, kw in [
        ("payback first, saves", dict()),
        ("cheapest first, saves", dict(rule="cheapest")),
        ("payback first, no storage", dict(storage=False)),
        ("cheapest first, no storage", dict(rule="cheapest", storage=False)),
        ("fields full at start, saves", dict(start_full=True)),
        ("fields full at start, no storage", dict(start_full=True, storage=False)),
        ("fields full at start, no storage, beta 1", dict(start_full=True, storage=False, beta=1.0)),
        ("payback first, saves, horizon 5", dict(max_payback=5.0)),
        ("payback first, saves, horizon 10", dict(max_payback=10.0)),
    ]:
        row = {"rule": name}
        for gap in [2, 6, 12]:
            sm = summarize(Config(gap=gap, **kw), run(Config(gap=gap, **kw)))
            row[f"D={gap + 1}"] = {k: sm[k] for k in ["fields_full_at", "first_combination_at", "first_combination_cost", "gap_full_at", "combos_by_end", "total_spent"]}
        rules.append(row)
    results["spending_rules"] = rules

    # Step 2: the process decides online which combined sites to keep as sources.
    decide = []
    for h_src in [0.0, 0.05, 0.5, 1.5]:
        cfg = Config(h_src=h_src, retention="decide")
        res_d = run(cfg)
        sm = summarize(cfg, res_d)
        fixed_kept = summarize(Config(h_src=h_src), run(Config(h_src=h_src)))
        fixed_abl = summarize(Config(h_src=h_src, reuse=False), run(Config(h_src=h_src, reuse=False)))
        decide.append({"h_src": h_src,
                       "decide": {"gap_full_at": sm["gap_full_at"], "combos_by_end": sm["combos_by_end"],
                                  "peak_kept_sources": max(res_d["kept_series"]), "kept_at_end": res_d["kept_at_end"],
                                  "releases": sum(1 for e in res_d["events"] if e["kind"] == "release")},
                       "fixed_kept_gap_full_at": fixed_kept["gap_full_at"],
                       "fixed_ablated_gap_full_at": fixed_abl["gap_full_at"]})
    results["decided_retention"] = decide

    snapshot = []
    for h_src in [0.0, 0.05, 0.5, 1.0]:
        snapshot.append(snapshot_transfer(6, h_src, horizon=20, gross=20.0))
    results["snapshot_transfer"] = snapshot

    # Regression checks on this run's outcomes (simulation results, not theorems).
    by_rule = {r["rule"]: r for r in rules}
    for key in ["D=3", "D=7", "D=13"]:
        require(by_rule["payback first, saves"][key]["combos_by_end"] > 0, "with storage every distance is bridged")
        require(by_rule["cheapest first, saves"][key]["combos_by_end"] > 0, "cheapest-first with storage also bridges")
        require(by_rule["payback first, no storage"][key]["total_spent"] == 0, "from one seed, nothing grows without storage here")
        require(by_rule["fields full at start, saves"][key]["combos_by_end"] > 0, "full fields with storage bridge every distance")
        require(by_rule["fields full at start, no storage"][key]["combos_by_end"] == 0, "full fields without storage never leap here")
    require(by_rule["fields full at start, no storage, beta 1"]["D=3"]["combos_by_end"] > 0, "enough per-period slack leaps without storage")
    require(by_rule["fields full at start, no storage, beta 1"]["D=13"]["combos_by_end"] == 0, "but not across a wide gap")
    require(by_rule["payback first, saves, horizon 5"]["D=7"]["combos_by_end"] == 0, "a short horizon blocks the leap")
    for r in decide:
        require(r["decide"]["gap_full_at"] is not None and r["decide"]["kept_at_end"] == 0, "decided retention fills the gap and ends with no sources")
        best_fixed = min(x for x in [r["fixed_kept_gap_full_at"], r["fixed_ablated_gap_full_at"]] if x is not None)
        require(r["decide"]["gap_full_at"] <= best_fixed + 2, "decided retention should be about as good as the better fixed choice")
    for r in by_gap:
        require(r["first_combination_cost"] >= r["distance_between_fields"] - 1e-9, "leap bound")
    later = [r for r in by_gap if r["wait_after_fields_full"] is not None and r["wait_after_fields_full"] >= 0]
    require(all(x["wait_after_fields_full"] <= y["wait_after_fields_full"] for x, y in zip(later, later[1:])),
            "wait after the fields are full should not fall as fields lie further apart")
    require(all(x["wait_after_fields_full"] >= y["wait_after_fields_full"] for x, y in zip(by_beta, by_beta[1:])),
            "wait should not grow as more slack is invested")
    small, large = transfer[0], transfer[-1]
    require(small["kept"]["gap_full_at"] < small["ablated"]["gap_full_at"], "kept bridge should fill the gap sooner at low upkeep")
    require(large["kept"]["combos_by_end"] < large["ablated"]["combos_by_end"], "high upkeep should make keeping a burden")
    require(snapshot[0]["reached_kept"] > snapshot[0]["reached_ablated"], "transfer at zero source upkeep")
    require(snapshot[-1]["reached_kept"] < snapshot[-1]["reached_ablated"], "transfer fails at high source upkeep")

    out = Path(__file__).resolve().parent.parent / "results" / "vortex_dynamics.json"
    text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        out.write_text(text)
    elif out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; rerun with --write deliberately")
    summary = {k: v for k, v in results.items() if k != "baseline"}
    summary["baseline_summary"] = results["baseline"]["summary"]
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
