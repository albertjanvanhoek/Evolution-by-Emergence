"""Reproduce the D98 pulse, deletion, grid and weight experiments (Python 3.10+)."""
import argparse
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path

Edge = tuple[int, int]
Graph = set[Edge]
A, B = (1, 3), (7, 1)
RING_SLOTS = {A, B}


def ring(n: int) -> Graph:
    return {(i, (i + 1) % n) for i in range(n)}


def adjacency(edges: Graph):
    out = defaultdict(set)
    for u, v in edges:
        out[u].add(v)
    return out


def episode(edges: Graph, source: int, deadline: int, period: int = 2):
    """Advance the entire pulse, keeping the first coincident tick at each site."""
    out = adjacency(edges)
    wave = {source}
    first = {}
    for tick in range(deadline + 1):
        if tick % period == 0:
            for v in wave:
                first.setdefault(v, tick)
        if tick < deadline:
            wave = {v for u in wave for v in out[u]}
    return first, wave


def eventual(edges: Graph, source: int, period: int = 2):
    """Shortest paths in (site, phase) space. Absence excludes all future ticks."""
    out = adjacency(edges)
    start = (source, 0)
    distance = {start: 0}
    queue = deque([start])
    while queue:
        u, phase = queue.popleft()
        for v in out[u]:
            state = (v, (phase + 1) % period)
            if state not in distance:
                distance[state] = distance[u, phase] + 1
                queue.append(state)
    return {v: t for (v, phase), t in distance.items() if phase == 0}


def update(base: Graph, slots: Graph, active: Graph, source: int, deadline: int):
    """All sites read the old graph. A slot latches when its source coincides."""
    assert active <= slots and not base & slots
    first, _ = episode(base | active, source, deadline)
    return active | {e for e in slots if e[0] in first}


def check_rhythms():
    size_count = 0
    pairs = 0
    for n in range(2, 51):
        all_open = True
        for k in range(1, n):
            seen = eventual(ring(n), 0, k)
            # Directly sample n clock openings, as in PrimeRing.reaches.
            samples = [(k * r) % n for r in range(n)]
            assert set(seen) == set(samples) == set(range(0, n, gcd(n, k)))
            assert all(t == k * samples.index(j) for j, t in seen.items())
            all_open &= len(seen) == n
            pairs += 1
        assert all_open == all(n % d for d in range(2, n))
        size_count += all_open
    return {"size_period_pairs": pairs, "sizes_open_for_every_rhythm": size_count}


def check_ring():
    base = ring(8)
    no = set()
    for n in [6, 8]:
        assert 1 not in eventual(ring(n), 0)
    seven, wave = episode(ring(7), 0, 14)
    assert wave == {0} and seven[1] == 8
    for n, initial in [(7, {A}), (8, no)]:
        # Match elapsed time, pulse position and clock phase before reading switches.
        assert episode(ring(n), 0, 56)[1] == {0}
        assert update(ring(n), {A} if n == 7 else RING_SLOTS, no, 0, 56) == initial

    seed = update(ring(7), {A}, no, 0, 14)
    assert seed == {A}
    assert update(base, RING_SLOTS, seed, 0, 6) == RING_SLOTS
    assert update(base, RING_SLOTS, seed - {A}, 0, 6) == no
    assert update(base, RING_SLOTS, no, 0, 6) == no
    assert eventual(base | seed, 0)[7] == 6
    assert eventual(base | {B}, 0)[1] == 8
    assert not ({1, 7} & eventual(base, 0).keys())

    deadlines = {}
    states = [no, {A}, {B}, RING_SLOTS]
    for name, state in zip(["empty", "A", "B", "AB"], states):
        forever = eventual(base | state, 0)
        earliest = None
        for d in range(17):
            seen, _ = episode(base | state, 0, d)
            assert seen == {v: t for v, t in forever.items() if t <= d}
            new = update(base, RING_SLOTS, state, 0, d)
            if new == RING_SLOTS and earliest is None:
                earliest = d
            repairs = all(update(base, RING_SLOTS, state - {loss}, 0, d) == RING_SLOTS
                          for loss in RING_SLOTS)
            assert repairs == (state == RING_SLOTS and d >= 8)
        deadlines[name] = earliest
    assert deadlines == {"empty": None, "A": 6, "B": 8, "AB": 0}

    # Independent one-tick probe with a different source. Read-only.
    def probe(w, link):
        src, dst = link
        return int(dst in episode(base | w, src, 1)[1])

    # Count distinct histories under a fixed preparation and an equal prior.
    # Do not count two copies of the same bit twice.
    outputs = []
    for initial in (no, seed):
        copied = update(base, RING_SLOTS, initial, 0, 6)
        survivor = copied - {A}
        restored = update(base, RING_SLOTS, survivor, 0, 8)
        assert restored == copied
        outputs.append([probe(initial, A), probe(copied, A), probe(copied, B),
                        probe(survivor, B), probe(restored, A)])
    assert outputs == [[0] * 5, [1] * 5]
    assert len({tuple(row[1:3]) for row in outputs}) == 2

    # How sensitive is the result to which connections are available?
    # A's target must already exist at seven. No self or backbone edges.
    times = Counter()
    for a, b in product(range(7), range(8)):
        if a in (1, 2) or b in (7, 0):
            continue
        a_to_b = eventual(base | {(1, a)}, 0).get(7)
        b_to_a = eventual(base | {(7, b)}, 0).get(1)
        assert (a_to_b is not None) == (a % 2 == 1)
        assert (b_to_a is not None) == (b % 2 == 1)
        d = "never" if None in (a_to_b, b_to_a) else str(max(a_to_b, b_to_a))
        times[d] += 1
    assert times == {"8": 2, "12": 2, "14": 2, "never": 24}

    # Nulls. One tick of storage is enough for any odd arrival to meet the gate.
    buffered = {}
    for t in range(9):
        for v in episode(base, 0, t)[1]:
            buffered.setdefault(v, t + (t % 2))
    assert (buffered[1], buffered[7]) == (2, 8)
    # With all skip slots writable, an unprepared eight bootstraps in two episodes.
    dense = {(i, (i+2) % 8) for i in range(8)}
    first = update(base, dense, no, 0, 8)
    assert first == {(i, (i+2) % 8) for i in range(0, 8, 2)}
    assert update(base, dense, first, 0, 8) == dense
    return {"first_at_1_on_seven": seven[1], "time_to_both": deadlines,
            "histories_A_then_AB_then_B_then_A": outputs,
            "pairs_by_earliest_guaranteed_repair_deadline": dict(times),
            "fresh_eight_all_skip_slots_after_two_episodes": len(dense)}


def check_grid():
    # Coordinates are (row, column), zero based. Every ordinary step is reversible.
    cells = list(range(25))

    def dist(i, j):
        r, c = divmod(i, 5)
        p, q = divmod(j, 5)
        return abs(r - p) + abs(c - q)

    base = {(i, j) for i in cells for j in cells if dist(i, j) == 1}
    source, x, y, z = 10, 11, 1, 3
    a, b = (x, y), (y, z)
    slots = {a, b}
    diagonal = {(18, 24), (24, 18)}
    changed = base | diagonal
    assert not {x, y} & eventual(base, source).keys()
    meet = eventual(changed, source)
    assert (meet[x], meet[y]) == (10, 12)
    assert update(changed, slots, set(), source, 9) == set()
    seed = update(changed, slots, set(), source, 10)
    assert seed == {a}
    assert update(changed, slots, set(), source, 12) == slots
    assert update(base, slots, seed, source, 2) == slots
    assert update(base, slots, set(), source, 2) == set()
    assert update(base, slots, {b}, source, 8) == slots
    assert eventual(base | {a}, source)[y] == 2
    assert eventual(base | {b}, source)[x] == 8
    # Compare every possible extra undirected edge with the parity prediction.
    count = Counter()
    for i, j in combinations(cells, 2):
        if (i, j) in base:
            continue
        g = base | {(i, j), (j, i)}
        arrivals = eventual(g, source)
        assert arrivals == episode(g, source, 49)[0]  # 50 phase states
        assert (x in arrivals) == (dist(i, j) % 2 == 0)
        assert len(arrivals) == (25 if x in arrivals else 13)
        count[len(arrivals)] += 1
    assert count == {13: 116, 25: 144}
    return {"times_with_diagonal": [meet[x], meet[y]],
            "time_to_Y_via_A": 2, "time_to_X_via_B": 8,
            "single_edge_additions_by_eligible_sites": {str(k): v for k, v in count.items()}}


def weighted_episode(n, slots, weights, gain, deadline):
    """Exact nonnegative matrix experiment. Rows receive, columns send."""
    matrix = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for u, v in ring(n):
        matrix[v][u] = Fraction(1)
    for (u, v), w in weights.items():
        matrix[v][u] = w
    pulse = [Fraction(int(i == 0)) for i in range(n)]
    peak = {e: Fraction(0) for e in slots}
    for t in range(deadline + 1):
        if t % 2 == 0:
            for e in slots:
                peak[e] = max(peak[e], pulse[e[0]])
        pulse = [sum(w*x for w, x in zip(row, pulse)) for row in matrix]
    return {e: max(weights.get(e, Fraction(0)), gain*min(Fraction(1), peak[e]))
            for e in slots}


def check_weights():
    # Each new pulse reads only the single surviving weight. Erase it after copying.
    table = {}
    for gain in [Fraction(0), Fraction(1, 2), Fraction(4, 5), Fraction(1)]:
        weights = weighted_episode(7, {A}, {}, gain, 14)
        trace = [weights[A]]
        for k in range(2, 13):
            old, new = (A, B) if k % 2 == 0 else (B, A)
            weights = weighted_episode(8, RING_SLOTS, weights, gain, 8)
            assert weights[old] == trace[-1]
            trace.append(weights[new])
            del weights[old]
        assert trace == [gain**i for i in range(1, 13)]
        table[str(gain)] = {"first_four_writes": [str(x) for x in trace[:4]],
                            "first_below_half_within_12": next(
                                (i for i, w in enumerate(trace, 1) if w < Fraction(1, 2)), None)}
    return table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with results.json")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so the checks execute.")
    results = {"rhythms": check_rhythms(), "ring": check_ring(),
               "grid": check_grid(), "weights": check_weights()}
    if args.check:
        expected = json.loads(Path(__file__).with_name("results.json").read_text())
        if results != expected:
            raise SystemExit("Results differ from results.json")
        print("D98 pulse, erasure, grid and weight checks passed.")
    else:
        print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
