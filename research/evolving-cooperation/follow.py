"""Follow-up to the primary enumeration. State forks and path barriers."""
import argparse
from collections import Counter
from fractions import Fraction as F
import heapq
from pathlib import Path

from pair import PRIMARY, World, census
from run import save
from walk import adjacency

RULES = ("1111", "1211", "0211", "0202")
TIMES = (0, 1, 2, 4, 8, 16, 24, 48, 96)


def who(world, digits):
    return world.rules.index(tuple(map(int, digits)) + (1,)*(world.v-1))


def forward(world, policy, horizon, start=None):
    """Unnormalised counts including the absorbing state, before the next loss."""
    mass = Counter({world.full if start is None else start: 1})
    yield mass
    for _ in range(horizon):
        new = Counter({0: PRIMARY.denominator*mass[0]})
        for i, n in mass.items():
            if i:
                for s, weight in zip(world.events[i-1], PRIMARY.weights):
                    target, _ = world.moves[s][policy[s]]
                    new[target] += weight*n
        mass = new
        yield mass


def forks(world, digits):
    policy = world.policy(world.rules[who(world, digits)])
    calm = {s: world.calm(policy, s) for s in range(1, world.full+1)}
    for t, mass in enumerate(forward(world, policy, max(TIMES))):
        if t not in TIMES:
            continue
        total = PRIMARY.denominator**t
        assert sum(mass.values()) == total
        survivors = total-mass[0]
        for branch in ("actual", "refill"):
            counts = {s: n for s, n in mass.items() if s} if branch == "actual" else {
                world.full: survivors}
            long = sum(n for s, n in counts.items() if calm[s][0] > 1)
            fail = sum(n for s, n in counts.items() if not calm[s][0])
            work = sum((calm[s][1] or F(0))*n for s, n in counts.items())
            future = None
            if t == 48:
                future_losses = sum(n * list(forward(world, policy, 48, s))[-1][0]
                                    for s, n in counts.items())
                future = 1-F(future_losses, survivors*PRIMARY.denominator**48)
            yield dict(a=digits, t=t, branch=branch, survival=F(survivors, total),
                       longer_given_alive=F(long, survivors), longer_all=F(long, total),
                       delayed_failure_given_alive=F(fail, survivors),
                       delayed_failure_all=F(fail, total), work_given_alive=work/survivors,
                       work_all=work/total, next_48_risky_given_alive=future,
                       alive_count=survivors, longer_count=long, delayed_failure_count=fail)


def basins(world, digits):
    policy = world.policy(world.rules[who(world, digits)])
    for s, (x, y) in enumerate(world.coords[1:], 1):
        p, w, word = world.calm(policy, s)
        yield dict(a=digits, x=x, y=y, period=p, work=w,
                   cycle=" ".join(f"{a}/{b}" for a, b in word))


def impulses(world, digits):
    policy = world.policy(world.rules[who(world, digits)])
    for recipient in ("A", "B"):
        s = world.full
        for t in range(1, 11):
            event = recipient if t <= 2 else "-"
            post = world.events[s-1]["-AB".index(event)] if s else 0
            x, y = world.coords[post]
            a, b = divmod(policy[post], min(y, 2)) if post else (None, None)
            s, work = world.moves[post][policy[post]]
            yield dict(rule=digits, recipient=recipient, round=t, loss=event, x=x, y=y,
                       a=a, b=b, next_x=world.coords[s][0], next_y=world.coords[s][1],
                       work=work, period_if_calm=world.calm(policy, s)[0])


def minimax(graph, scores, start, end, criterion):
    """Dijkstra on the maximum cost along a path. Costs are integer counts."""
    if criterion not in ("floor", "drop"):
        raise ValueError(criterion)
    dist = {start: 0}
    prev = {start: None}
    queue = [(0, start)]
    while queue:
        cost, i = heapq.heappop(queue)
        if cost != dist[i]:
            continue
        if i == end:
            path = []
            while i is not None:
                path.append(i)
                i = prev[i]
            return cost, path[::-1]
        source = start if criterion == "floor" else i
        for j in graph[i]:
            candidate = max(cost, scores[source]-scores[j])
            if j not in dist or candidate < dist[j]:
                dist[j], prev[j] = candidate, i
                heapq.heappush(queue, (candidate, j))
    raise ValueError("No path")


def barriers(world, graph, scores):
    start, end = [who(world, d) for d in RULES[2:]]
    paths = {k: minimax(graph, scores, start, end, k)[1] for k in ("floor", "drop")}
    for d in ("0201", "0212"):
        paths["via_"+d] = [start, who(world, d), end]
    for criterion, path in paths.items():
        worst = min(scores[i] for i in path)
        largest = max(scores[i]-scores[j] for i, j in zip(path, path[1:]))
        den = PRIMARY.denominator**48
        for step, i in enumerate(path):
            assert not step or i in graph[path[step-1]]
            yield dict(criterion=criterion, step=step, rule=world.label(world.rules[i]),
                       survival=F(scores[i], den), floor=F(worst, den),
                       largest_drop=F(largest, den), successes=scores[i])


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    world = World(PRIMARY.q)
    for name, f in (("forks", forks), ("basins", basins), ("impulses", impulses)):
        save(out / (name+".csv"), (r for d in RULES for r in f(world, d)))
    counts, _ = census(world, PRIMARY, (48,))
    save(out / "barriers.csv", barriers(world, adjacency(world.bases), counts[48]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
