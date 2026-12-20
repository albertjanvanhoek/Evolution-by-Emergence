"""Reproduce the finite test. Only Python's standard library is needed."""
import argparse
import csv
from io import StringIO
from pathlib import Path
from itertools import product
from network import (F, Cost, EDGES, ZERO, ONE, BASE, build, check_graphs,
                     diameter, labels, lowest, need, representative, resistance, tau, trees)

ARMS = ('full', 'standalone', 'escrow', 'both', 'price2', 'cash2', 'price3', 'cash3')
TESTS = [
    ('primary', ONE, F(1,10), False),
    ('shortest', F(1,4), F(1,10), False),
    ('short', F(1,2), F(1,10), False),
    ('long', F(2), F(1,10), False),
    ('longest', F(4), F(1,10), False),
    ('free', ONE, ZERO, False),
    ('high', ONE, F(1,2), False),
    ('old', ONE, F(1,10), True),
]
HERE = Path(__file__).resolve().parent


def routes(g):
    """Enumerate all valid schedules and select the best physical target first."""
    paths = []
    for steps in product(sorted(set(EDGES)-g)+['-'], repeat=3):
        work = [e for e in steps if e != '-']
        if len(set(work)) != len(work):
            continue
        states = [g]
        total = Cost()
        for e in steps:
            total = total.plus(build(states[-1], e))
            states.append(states[-1] if e == '-' else states[-1] | {e})
        need(total == Cost(BASE * len(work), F(tau(states[-1]), tau(g))))
        paths.append((diameter(states[-1]), steps, states))
    need(len(paths) == 229)
    target = min(d for d, _, _ in paths)
    return target, [(steps, states) for d, steps, states in paths if d == target]


def evaluate(steps, states, duration, upkeep, old):
    """Compute full and all counterfactual prefix costs, including waits."""
    start = states[0]
    net = tuple(duration * (resistance(start)-resistance(g)) - upkeep*(len(g)-len(start))
                for g in states)
    full = [build(g, e, old) for g, e in zip(states, steps)]
    stand = [build(start, e, old) for e in steps]
    recent = [build(states[max(0, i-1)], e, old) for i, e in enumerate(steps)]
    results = {}
    for arm in ARMS:
        spent = threshold = Cost()
        for i in range(3):
            c = full[i]
            if arm in ('standalone', 'both'):
                c = stand[i]
            if arm == 'price'+str(i+1):
                c = recent[i]
            income = net[i]   # zero at date one, then the previous service interval
            if arm in ('escrow', 'both'):
                income = min(ZERO, income)
            if arm == 'cash'+str(i+1):
                income = min(income, net[i-1])
            spent = spent.plus(c).minus(Cost(income))
            if threshold.less(spent):
                threshold = spent
        results[arm] = threshold
    return results, net


def assess(paths, duration, upkeep, old):
    minima, orders = {}, {}
    bonus = None
    tied = 0
    for steps, states in paths:
        vals, net = evaluate(steps, states, duration, upkeep, old)
        if 'full' not in minima or vals['full'].less(minima['full']):
            tied = 0
        for arm, cost in vals.items():
            if arm not in minima or cost.less(minima[arm]):
                minima[arm] = cost
                orders[arm] = ' '.join(steps)
        tied += int(vals['full'] == minima['full'])
        if all(a < b for a, b in zip(net, net[1:])):
            if bonus is None or vals['full'].less(bonus):
                bonus, bonus_path = vals['full'], ' '.join(steps)
    upper = lowest(minima[a] for a in ARMS[1:4])
    strict_upper = lowest(minima[a] for a in ARMS[1:])
    need(not upper.less(minima['full']) and not strict_upper.less(minima['full']))
    return dict(
        joint=int(minima['full'].less(upper)),
        two=int(bonus is not None and bonus.less(strict_upper)),
        ties=tied,
        route=orders['full'],
        rising=bonus_path if bonus is not None else '',
        rising_floor=bonus.exact() if bonus is not None else '',
        joint_ceiling=upper.exact(), two_ceiling=strict_upper.exact(),
        **{a: minima[a].exact() for a in ARMS},
        **{a+'_path': orders[a] for a in ARMS[1:]},
    )


def as_csv(rows):
    out = StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def census():
    # A full check of all labelled starts. The table collapses only verified
    # identical outcomes. Orders are printed for the canonical labels only.
    counts, records, mapping = {}, {}, []
    for g in trees():
        target, paths = routes(g)
        tag = representative(g)
        counts[tag] = counts.get(tag, 0) + 1
        mapping.append(dict(edges=labels(g), representative=tag))
        for test, t, h, old in TESTS:
            result = assess(paths, t, h, old)
            data = dict(test=test, start=tag, initial_R=resistance(g),
                        goal=target, schedules=len(paths), **result)
            prev = records.get((test, tag))
            if prev:
                need(all(data[k] == prev[k] for k in data if k not in ('route','rising')
                         and not k.endswith('_path')), tag, test)
            if prev is None or labels(g) == tag:
                records[test, tag] = data
    rows, summary = [], []
    for test, t, h, old in TESTS:
        items = [dict(weight=counts[k], **records[test,k]) for k in sorted(counts)]
        rows.extend(items)
        summary.append(dict(test=test, duration=t, upkeep=h,
                            protocol='old' if old else 'incremental',
                            starts=sum(counts.values()), classes=len(items),
                            joint=sum(r['weight'] * r['joint'] for r in items),
                            joint_classes=sum(r['joint'] for r in items),
                            two=sum(r['weight'] * r['two'] for r in items),
                            two_classes=sum(r['two'] for r in items)))
    return {'summary.csv': as_csv(summary), 'thresholds.csv': as_csv(rows),
            'starts.csv': as_csv(mapping)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the tables')
    args = parser.parse_args()
    print('Connected graphs and rank-one checks:', check_graphs())
    files = census()
    for name, output in files.items():
        path = HERE / name
        if args.write:
            path.write_bytes(output.encode())
        else:
            need(path.read_bytes() == output.encode(), name)
    print(files['summary.csv'], end='')


if __name__ == '__main__':
    main()
