"""Reproduce the preliminary one-destination check from the discussion."""
from itertools import combinations, combinations_with_replacement, product
from math import dist, isclose


def check(ok):
    if not ok:
        raise AssertionError('one-destination comparison failed')


def projected(sites, z, holders):
    r = [dist(p, sites[z]) for p in sites]
    for i, j in combinations(range(len(r)), 2):
        check(abs(r[i]-r[j]) <= dist(sites[i],sites[j]) + 1e-12)
    total = 0.
    for group in holders:
        xs = [r[i] for i in group]
        total += (max(xs+[0.])-min(xs+[0.])) - (max(xs)-min(xs))
    return total


def cut_baskets(sites, z, limit):
    v = range(len(sites))
    cuts = [{z, *others} for k in range(len(sites)-1)
            for others in combinations(sorted(set(v)-{z}), k)]
    wires = list(combinations(v, 2))
    options = []
    for k in range(limit+1):
        for edges in combinations_with_replacement(wires, k):
            cost = sum(dist(sites[i], sites[j]) for i,j in edges)
            cap = tuple(sum((i in c) != (j in c) for i,j in edges) for c in cuts)
            options.append((cost,cap))
    return cuts, sorted(options)


def trial(sites, z, groups, data):
    cuts, options = data
    requirements = [sum(not (c & h) for h in groups) for c in cuts]
    minimum = next(cost for cost, cap in options
                   if all(a >= b for a,b in zip(cap,requirements)))
    check(isclose(projected(sites,z,groups), minimum, rel_tol=0, abs_tol=1e-10))
    return minimum


if __name__ == '__main__':
    cases = [
        ([(0,0),(4,0),(2,0)], 2, [{0},{1}], 4),
        ([(0,0),(4,0),(2,3)], 2, [{0},{1}], 7.211102550928),
        ([(0,0),(6,0),(3,2),(3,0)], 2, [{0},{1}], 7.211102550928),
        ([(0,0),(0,2),(5,1),(2,1)], 3, [{0,1},{2}], 5.2360679775),
        ([(0,0),(8,0),(4,0),(5,0)], 3, [{0,2},{1,2}], 2),
    ]
    for p in [(5,1),(2,1),(8,1)]:
        cases.append(([(0,0),(0,2),(10,0),(10,2),p], 4, [{0,1},{2,3}],
                      10.198039027186 if p == (5,1) else 10.298325725798))
    for points, z, holders, reference in cases:
        got = trial(points, z, holders, cut_baskets(points,z,3))
        check(abs(got-reference) < 1e-10)
    points = [(0,0),(0,2),(2,2),(3,0)]
    data = cut_baskets(points,3,3)
    nonempty = [set(c) for k in range(1,5) for c in combinations(range(4),k)]
    count = 0
    for groups in product(nonempty,repeat=3):
        trial(points,3,groups,data)
        count += 1
    check(count == 3375 and len(data[1]) == 84)
    print('Eight prior cases and 3375 labelled holder assignments agree.')
