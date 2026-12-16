"""Run the frozen design. Use --full for per-rule integer counts."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path

from pair import CASES, PRIMARY, World, census
from walk import REGIMES, accessible, adjacency, probabilities, statistics


def save(path, records):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = None
        for record in records:
            if writer is None:
                writer = csv.DictWriter(file, fieldnames=record, lineterminator="\n")
                writer.writeheader()
            writer.writerow({k: format(float(v), ".12g") if isinstance(v, F) else v
                             for k, v in record.items()})


def summary(world, case, h, scores, calm, graph):
    den = case.denominator**h
    peak = max(scores)
    winners = [i for i, n in enumerate(scores) if n == peak]
    periods = Counter(calm[i][0] for i in winners)
    ancestor = world.rules[world.ancestor]
    q = world.q
    best_a = max(scores[i] for i, r in enumerate(world.rules) if r[q:] == ancestor[q:])
    best_b = max(scores[i] for i, r in enumerate(world.rules) if r[:q] == ancestor[:q])
    record = dict(q=q, mode=case.mode, die=case.denominator, rounds=h,
                  rules=len(scores), optima=len(winners),
                  periods=" ".join(f"{p}:{periods[p]}" for p in sorted(periods)),
                  ancestor=F(scores[world.ancestor], den), old=F(scores[world.old], den),
                  only_a=F(best_a, den), only_b=F(best_b, den),
                  best=F(peak, den), oracle=F(world.oracle(case, h), den),
                  both_needed=int(peak > max(best_a, best_b)),
                  all_longer=int(min(periods) > 1), winning_count=peak, histories=den)
    paths = {}
    for regime in ("strict", "ties"):
        nodes, path = accessible(graph, scores, world.ancestor, regime)
        record[regime+"_accessible"] = len(nodes)
        record[regime+"_best"] = F(scores[path[-1]], den)
        record[regime+"_optima"] = sum(i in nodes for i in winners)
        record[regime+"_edits"] = len(path)-1
        paths[regime] = path
    return record, winners, paths


def step_record(world, case, h, scores, calm, regime, path):
    for j, i in enumerate(path):
        change = "start" if not j else ("tie" if scores[i] == scores[path[j-1]] else "gain")
        yield dict(q=world.q, mode=case.mode, die=case.denominator, rounds=h,
                   regime=regime, edit=j, rule=world.label(world.rules[i]), change=change,
                   survival=F(scores[i], case.denominator**h), calm_period=calm[i][0],
                   output=calm[i][1], successes=scores[i])


def winner_rows(world, case, h, scores, winners):
    for i in winners:
        rule = world.rules[i]
        p, w, word = world.calm(world.policy(rule))
        yield dict(rule=world.label(rule), mode=case.mode, die=case.denominator,
                   rounds=h, survival=F(scores[i], case.denominator**h),
                   at_best=int(scores[i] == max(scores)), successes=scores[i],
                   calm_period=p, work=w, word=" ".join(f"{a}/{b}" for a, b in word))


def run(out, full=False):
    out.mkdir(parents=True, exist_ok=True)
    tables, paths, transfers, walks = [], [], [], []
    primary_winners = None
    graphs = {}
    for case in CASES:
        world = World(case.q, case.mode)
        if case.q not in graphs:
            graphs[case.q] = adjacency(world.bases)
        graph = graphs[case.q]
        horizons = (24, 48, 96) if case.mode == "mutual" and case.denominator != 1 else (48,)
        counts, calm = census(world, case, horizons)
        if case == PRIMARY:
            peak = max(counts[48])
            primary_winners = [i for i, n in enumerate(counts[48]) if n == peak]
        for h, scores in counts.items():
            row, winners, ways = summary(world, case, h, scores, calm, graph)
            tables.append(row)
            for regime, path in ways.items():
                paths.extend(step_record(world, case, h, scores, calm, regime, path))
            if case.q == PRIMARY.q:
                transfers.extend(winner_rows(world, case, h, scores, primary_winners))
            if case == PRIMARY and h == 48:
                for regime in REGIMES:
                    for t, mass, total in probabilities(graph, scores, world.ancestor, regime):
                        metrics = statistics(mass, total, scores, case.denominator**h, calm)
                        walks.append(dict(regime=regime, proposals=t, **metrics))
            if full:
                name = f"q{world.q}-{case.mode}-{case.denominator}-{h}.csv"
                save(out / name, (dict(rule=world.label(rule), successes=scores[i],
                                       period=calm[i][0], output=calm[i][1])
                                  for i, rule in enumerate(world.rules)))
    for name, rows in (("comparisons", tables), ("paths", paths),
                       ("winners", transfers), ("walks", walks)):
        save(out / (name+".csv"), rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    run(args.out, args.full)
