"""Exact paths and finite proposal distributions over pairs of inherited rules."""
from collections import Counter, deque
from fractions import Fraction as F
from math import prod

STEPS = (0, 1, 2, 4, 8, 16, 32, 64)
REGIMES = ("strict", "ties", "random")


def adjacency(bases):
    """Mixed-radix labels, matching itertools.product. An edit changes one digit."""
    strides = [prod(bases[i+1:]) for i in range(len(bases))]
    graph = []
    for i in range(prod(bases)):
        moves = []
        for m, k in zip(bases, strides):
            old = (i//k) % m
            moves.extend(i+(j-old)*k for j in range(m) if j != old)
        graph.append(tuple(moves))
    return graph


def accepts(old, new, regime):
    if regime == "random":
        return True
    if regime == "ties":
        return new >= old
    if regime == "strict":
        return new > old
    raise ValueError(regime)


def accessible(graph, scores, ancestor, regime):
    """Shortest path to a highest accessible value. Ties follow table order."""
    prev = {ancestor: None}
    queue = deque([ancestor])
    while queue:
        s = queue.popleft()
        for t in graph[s]:
            if t not in prev and accepts(scores[s], scores[t], regime):
                prev[t] = s
                queue.append(t)
    best = max(prev, key=scores.__getitem__)
    path = []
    while best is not None:
        path.append(best)
        best = prev[best]
    return set(prev), path[::-1]


def probabilities(graph, scores, ancestor, regime, steps=STEPS):
    """Unnormalised path counts. A rejected proposal is one stay, not a redraw."""
    degree = len(graph[ancestor])
    accepted = []
    for i, successors in enumerate(graph):
        assert len(successors) == degree
        accepted.append(tuple(j for j in successors if accepts(scores[i], scores[j], regime)))
    mass = {ancestor: 1}
    for t in range(max(steps)+1):
        if t in steps:
            total = degree**t
            assert sum(mass.values()) == total
            yield t, mass, total
        if t == max(steps):
            break
        new = {}
        for i, n in mass.items():
            targets = accepted[i]
            rejects = degree-len(targets)
            if rejects:
                new[i] = new.get(i, 0) + n*rejects
            for j in targets:
                new[j] = new.get(j, 0)+n
        mass = new


def statistics(mass, total, scores, denominator, calm):
    peak = max(scores)
    by_period = Counter()
    best = merit = 0
    for i, n in mass.items():
        by_period[calm[i][0]] += n
        merit += n*scores[i]
        if scores[i] == peak:
            best += n
    return dict(support=len(mass), survival=F(merit, total*denominator),
                at_best=F(best, total), fails_calm=F(by_period[0], total),
                constant=F(by_period[1], total), longer=F(total-by_period[0]-by_period[1], total),
                proposal_histories=total, peak_histories=best,
                longer_histories=total-by_period[0]-by_period[1], joint_successes=merit)
