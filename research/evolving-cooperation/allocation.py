"""One redistribution before another risky episode. No change in total stocks."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from follow import RULES, forward, who
from pair import PRIMARY, World
from run import save

CHOICES = ("actual", "units", "fractions", "uniform", "best")
H = 48


def prospects(world, policy, horizon):
    """Fixed rule, simultaneous backward evaluation from all reserve states."""
    counts = [0]+[1]*world.full
    for _ in range(horizon):
        post = [counts[actions[k][0]] for k, actions in zip(policy, world.moves)]
        counts = [0] + [sum(w*post[s] for w, s in zip(PRIMARY.weights, events))
                        for events in world.events]
    return counts


def choices(world, scores):
    groups = defaultdict(list)
    for s, (x, y) in enumerate(world.coords[1:], 1):
        groups[x+y].append(s)
    for total, states in sorted(groups.items()):
        def units(i):
            x, y = world.coords[i]
            return abs(x-y)

        def fractions(i):
            x, y = world.coords[i]
            return abs(world.v*x-world.u*y)  # common denominator U*V

        options = {"uniform": states}
        for name, cost in (("units", units), ("fractions", fractions),
                           ("best", lambda i: -scores[i])):
            minimum = min(map(cost, states))
            options[name] = [i for i in states if cost(i) == minimum]
        yield total, options


def comparison(world, digits):
    policy = world.policy(world.rules[who(world, digits)])
    counts = prospects(world, policy, H)
    mass = list(forward(world, policy, H))[-1]
    den = PRIMARY.denominator**H
    alive = den-mass[0]
    assert alive == counts[world.full]
    periods = [world.calm(policy, s)[0] for s in range(world.full+1)]
    totals = {name: defaultdict(F) for name in CHOICES}
    all_states = []
    for total, options in choices(world, counts):
        for s in options["uniform"]:
            x, y = world.coords[s]
            all_states.append(dict(a=digits, total=total, x=x, y=y, count_at_48=mass[s],
                                   survival=F(counts[s], den), calm_period=periods[s],
                                   units=int(s in options["units"]),
                                   fractions=int(s in options["fractions"]),
                                   best=int(s in options["best"]), successes=counts[s]))
            for name in CHOICES:
                targets = [s] if name == "actual" else options[name]
                weight = F(mass[s], len(targets))
                for i in targets:
                    assert sum(world.coords[i]) == total
                    row = totals[name]
                    row["count"] += weight
                    row["survive"] += weight*counts[i]
                    row["long"] += weight*(periods[i] > 1)
                    row["moved"] += weight*abs(world.coords[i][0]-x)
                    row["better"] += weight*(counts[i] > counts[s])
                    row["worse"] += weight*(counts[i] < counts[s])
    groups = []
    for name, row in totals.items():
        assert row["count"] == alive
        groups.append(dict(a=digits, policy=name, survival_at_48=F(alive, den),
                           next_48_given_alive=row["survive"]/(alive*den),
                           survival_at_96=row["survive"]/den**2,
                           longer_given_alive=row["long"]/alive,
                           mean_moved=row["moved"]/alive,
                           chance_better=row["better"]/alive, chance_worse=row["worse"]/alive,
                           delta_vs_actual=(row["survive"]-totals["actual"]["survive"])/(alive*den)))
    return all_states, groups


def stress(world):
    """Repeated losses at A. Keep every possible surviving state, even with foresight."""
    def value(s):
        x, y = world.coords[s]
        return 3*x+y

    checked = 0
    successors = {}
    for i, events in enumerate(world.events, 1):
        after_loss = events[1]
        successors[i] = {j for j, _ in world.moves[after_loss] if j}
        for j, _ in world.moves[after_loss]:
            if j:
                assert value(i)-value(j) >= 2
                checked += 1
    bound = (value(world.full)-4)//2+1
    living = {world.full}
    for t in range(1, bound+1):
        living = {j for i in living for j in successors[i]}
        if not living:
            return dict(q=world.q, u=world.u, v=world.v, transitions_checked=checked,
                        lethal_by=bound, first_unavoidable_failure_from_full=t)
    raise AssertionError("Potential bound failed")


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    world = World(PRIMARY.q)
    all_states, groups = [], []
    for digits in RULES:
        states, rows = comparison(world, digits)
        all_states.extend(states)
        groups.extend(rows)
    save(out / "splits.csv", all_states)
    save(out / "allocation.csv", groups)
    save(out / "stress.csv", (stress(World(q, fixed_b=True)) for q in range(2, 8)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
