"""What can be known from all loss-only experiments on one recurring cycle?"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

from renewal import canonical, contains, label, maps, orbit, persists, roles, table, without
from run import ABC, DESIGNS, describe, save

# Optional extra route BC to B. The four named tests are held fixed across models.
DORMANT = ((2, 4), (5, 6), (3,))
MENU = tuple((i, p) for i, ways in enumerate(ABC) for p in ways)


def domain(cycle, full):
    """Every state one may leave behind by removing roles from a phase."""
    return tuple(x for x in range(full+1) if any(contains(y, x) for y in cycle))


def visible(record, n):
    """Recover minimal sufficient input sets from the observed truth table."""
    return tuple(tuple(x for x, out in record.items()
                       if out & (1 << i) and
                       not any(y != x and contains(x, y) and result & (1 << i)
                               for y, result in record.items()))
                 for i in range(n))


def compatible_alternatives(rules, i, observed, own_input):
    """Try one hidden way to supply i. Use no other unobserved table entry."""
    f = table(rules)
    full = len(f)-1
    bit = 1 << i
    for p in range(1, full+1):
        if p in observed or f[p] & bit or (not own_input and p & bit):
            continue
        # A visible input set cannot contain an unobserved subset.
        # Only a proper group lacking precisely i could newly sustain itself.
        if not any(contains(x, p) and x & ~f[x] == bit for x in range(1, full)):
            yield p


def groups(n, own_input):
    result = defaultdict(list)
    full = (1 << n)-1
    for item in maps(n, own_input):
        if not item:
            continue
        rules, f = item
        cycles = {canonical(orbit(f, x)[1]) for x in range(1, full)}
        for cycle in sorted(cycles-{(0,)}):
            record = tuple((x, f[x]) for x in domain(cycle, full))
            result[cycle, record].append(rules)
    return result


def group_data(n, own_input, details=False):
    full = (1 << n)-1
    counts = Counter(dict(map_cycles=0, groups=0, multiple_maps=0,
                          ambiguous_groups=0, visible_routes=0, essential_on_cycle=0,
                          ambiguous_routes=0, disagreements=0))
    examples, records = [], []
    costs = Counter()
    for (cycle, obs), members in groups(n, own_input).items():
        counts["groups"] += 1
        counts["map_cycles"] += len(members)
        counts["multiple_maps"] += int(len(members) > 1)
        record = dict(obs)
        base = visible(record, n)
        assert base in members and all(base)
        for rules in members:
            assert tuple(tuple(p for p in ways if p in record) for ways in rules) == base
        ambiguous = False
        for i, ways in enumerate(base):
            candidates = tuple(compatible_alternatives(base, i, record, own_input))
            predicted = len(ways) == 1 and bool(candidates)
            # Cross-check the candidates against actual extra routes across the group.
            extra = {p for rules in members for p in rules[i] if p not in ways}
            assert extra == set(candidates)
            for p in ways:
                route = f"{roles(p)}>{roles(1<<i)}"
                counts["visible_routes"] += 1
                from_cycle, from_full = set(), set()
                for rules in members:
                    g = without(rules, i, p)
                    from_cycle.add(persists(g, cycle[0]))
                    from_full.add(persists(g, full))
                assert len(from_cycle) == 1
                essential = False in from_cycle
                counts["essential_on_cycle"] += essential
                actual = len(from_full) > 1
                counts["disagreements"] += predicted != actual
                if details:
                    records.append(dict(n=n, cycle=describe(cycle), visible=label(base),
                                        maps=len(members), route=route, essential=int(essential),
                                        ambiguous=int(actual), predicted=int(predicted)))
                if not actual:
                    continue
                assert essential
                counts["ambiguous_routes"] += 1
                ambiguous = True
                cost, extra_route, start = min(((q & ~x).bit_count(), q, x)
                                                for q in candidates for x in cycle)
                costs[cost] += 1
                if len(examples) == 0:
                    modified = list(base)
                    modified[i] = tuple(sorted(ways+(extra_route,)))
                    assert tuple(modified) in members
                    examples.append(dict(n=n, cycle=describe(cycle), visible=label(base),
                                         other=label(modified), deletion=route,
                                         phase=roles(start), probe=roles(extra_route),
                                         added=roles(extra_route & ~start),
                                         removed=roles(start & ~extra_route)))
        counts["ambiguous_groups"] += ambiguous
    assert counts["disagreements"] == 0
    return (dict(n=n, **counts), examples, records,
            [dict(n=n, additions=k, ambiguous_routes=costs[k]) for k in sorted(costs)])


def blocked(rules, mask):
    ban = {route for j, route in enumerate(MENU) if mask & (1 << j)}
    return tuple(tuple(p for p in ways if (i, p) not in ban) for i, ways in enumerate(rules))


def product_count(rules):
    count = 1
    for i, ways in enumerate(rules):
        targeted = sum((i, p) in MENU for p in ways)
        count *= 2**targeted - int(targeted == len(ways))
    return count


def challenges():
    for name, rules in (("visible", ABC), ("extra_BC_to_B", DORMANT)):
        count = 0
        assert table(rules)[3] | 2 == 7  # hold B over once at AB
        for mask in range(1 << len(MENU)):
            losses = " ".join(f"{roles(p)}>{roles(1<<i)}"
                              for j, (i, p) in enumerate(MENU) if mask & (1 << j))
            g = table(blocked(rules, mask))
            ordinary, assembled = persists(g, 3), persists(g, 7)
            assert not ordinary or assembled
            count += assembled
            yield dict(model=name, losses=losses or "-", AB=int(ordinary), ABC=int(assembled),
                       first_from_ABC=roles(g[7]))
        assert count == product_count(rules)


def run(out, details=False):
    out.mkdir(parents=True, exist_ok=True)
    save(out / "challenges.csv", challenges())
    summaries, pairs, all_routes, costs = [], [], [], []
    for n, own in DESIGNS:
        counts, examples, records, probes = group_data(n, own, details)
        summaries.append(counts)
        pairs.extend(examples)
        all_routes.extend(records)
        costs.extend(probes)
    save(out / "identification.csv", summaries)
    save(out / "twins.csv", pairs)
    save(out / "probes.csv", costs)
    if details:
        save(out / "each_group_route.csv", all_routes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    run(args.out, args.full)
