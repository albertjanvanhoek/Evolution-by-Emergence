"""Does reusing a block help relative to proposing fresh values? Strict walks."""
import argparse
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path

from pair import Case, World, census
from run import save
from walk import adjacency, statistics

REGIMES = ("single", "copy", "reverse", "fresh")
SIZES = ((4, False), (4, True), (5, True), (6, True), (7, True))


def plans(bases, q, regime):
    """(source, target, alternatives, denominator) for each block draw."""
    if regime == "single":
        return []
    if regime not in REGIMES:
        raise ValueError(regime)
    roles = [(0, q)] if len(bases) == q else [(0, q), (q, len(bases))]
    result = []
    for first, last in roles:
        starts = range(first, last-1)
        draws = [(s, t) for s, t in product(starts, repeat=2) if abs(s-t) >= 2]
        if not draws:
            raise ValueError("A mutable role must have at least four entries")
        for s, t in draws:
            alt = (bases[t]-1)*(bases[t+1]-1) if regime == "fresh" else 1
            result.append((s, t, alt, 4*len(roles)*len(draws)*alt))
    return result


def overwrites(rule, bases, source, target, regime):
    """An illegal copy or a partial change consumes its draw as a rejection."""
    old = rule[target:target+2]
    limits = bases[target:target+2]
    if regime == "fresh":
        choices = product(*(tuple(j for j in range(k) if j != i) for i, k in zip(old, limits)))
    else:
        copy = rule[source:source+2]
        if regime == "reverse":
            copy = copy[::-1]
        if any(j >= k or j == i for j, i, k in zip(copy, old, limits)):
            return
        choices = (copy,)
    for pair in choices:
        yield rule[:target] + pair + rule[target+2:]


def kernel(world, graph, scores, regime):
    """Build only reachable rows. Each row, including stays, sums to the same die."""
    index = {r: i for i, r in enumerate(world.rules)}
    blocks = plans(world.bases, world.q, regime)
    d = len(graph[world.ancestor])
    die = lcm(4*d, *(p[-1] for p in blocks)) if blocks else d
    single_weight = (3*die)//(4*d) if blocks else 1
    assert single_weight*d + sum(n*(die//k) for _, _, n, k in blocks) == die
    rows = {}
    seen = {world.ancestor}
    queue = deque([world.ancestor])
    while queue:
        i = queue.popleft()
        row = Counter()
        for j in graph[i]:
            if scores[j] > scores[i]:
                row[j] += single_weight
        for s, t, _, k in blocks:
            for rule in overwrites(world.rules[i], world.bases, s, t, regime):
                j = index[rule]
                if scores[j] > scores[i]:
                    row[j] += die//k
        for j in row:
            if j not in seen:
                seen.add(j)
                queue.append(j)
        rejected = die-sum(row.values())
        assert rejected >= 0
        if rejected:
            row[i] = rejected
        rows[i] = dict(row)
    return rows, die


def distribution(rows, die, ancestor, proposals):
    mass = {ancestor: 1}
    for _ in range(proposals):
        new = Counter()
        for i, n in mass.items():
            for j, weight in rows[i].items():
                new[j] += n*weight
        mass = new
    assert sum(mass.values()) == die**proposals
    return mass


def compare(world, scores, calm):
    proposals = 64
    den = Case(world.q).denominator**48
    graph = adjacency(world.bases)
    peak = max(scores)
    optima = [i for i, n in enumerate(scores) if n == peak]
    for regime in REGIMES:
        rows, die = kernel(world, graph, scores, regime)
        mass = distribution(rows, die, world.ancestor, proposals)
        stats = statistics(mass, die**proposals, scores, den, calm)
        yield dict(q=world.q, mutable="A" if world.fixed_b else "AB", regime=regime,
                   rules=len(scores), optima=len(optima), peak=F(peak, den),
                   example=world.label(world.rules[optima[0]]),
                   accessible=len(rows), accessible_peak=F(max(scores[i] for i in rows), den),
                   accessible_optima=sum(i in rows for i in optima),
                   proposals=proposals, survival=stats["survival"], at_best=stats["at_best"],
                   longer=stats["longer"], fails_calm=stats["fails_calm"],
                   support=stats["support"], proposal_die=die)


def comparisons():
    for q, fixed in SIZES:
        world = World(q, fixed_b=fixed)
        counts, calm = census(world, Case(q), (48,))
        rows = list(compare(world, counts[48], calm))
        fresh = rows[-1]["survival"]
        for row in rows:
            yield dict(**row, minus_fresh=row["survival"]-fresh)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    save(out / "proposals.csv", comparisons())
