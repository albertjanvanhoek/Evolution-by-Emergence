"""D98 follow-up. Pulse simulation, independent shortest paths and renewal controls."""
import argparse
import json
from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path

from check import A, B, Graph, RING_SLOTS, adjacency, episode, eventual, ring, update


def subsets(items):
    items = sorted(items)
    for count in range(len(items) + 1):
        for chosen in combinations(items, count):
            yield set(chosen)


def fresh(base: Graph, slots: Graph, active: Graph, d: int, extra=None):
    """Fixed source 0. No automatic retention of a previously active slot."""
    assert active <= slots and not base & slots
    first, _ = episode(base | active | (extra or set()), 0, d)
    return {link for link in slots if link[0] in first}


def order_tests():
    base = ring(8)
    slots = RING_SLOTS

    def serial(first, second, gap):
        mid = update(base, slots, slots - {first}, 0, gap)
        return update(base, slots, mid - {second}, 0, 8)

    def digits(w):
        return f"{int(A in w)}{int(B in w)}"

    orders = {}
    for gap in range(17):
        ab, ba = serial(A, B, gap), serial(B, A, gap)
        assert ab == (slots if gap >= 8 else set())
        assert ba == (slots if gap >= 6 else set())
        if gap in [5, 6, 7, 8]:
            orders[str(gap)] = [digits(ab), digits(ba)]
    for d in range(17):
        after_loss = [fresh(base, slots, {e}, d) for e in [A, B]]
        assert (after_loss == [slots, slots]) == (d >= 14)
    observed = {digits(w): digits(fresh(base, slots, w, 8)) for w in subsets(slots)}
    assert observed == {"00": "00", "10": "11", "01": "10", "11": "11"}
    assert fresh(base, slots, fresh(base, slots, {B}, 8) - {A}, 8) == set()
    assert serial(A, A, 8) == slots
    return {"final_AB_by_gap__A_first_then_B_first": orders,
            "no_retention_at_8": observed, "no_retention_one_pulse_minimum": 14}


def distances(base, source):
    """Ordinary shortest lengths, without a clock or a shortcut."""
    adj = adjacency(base)
    dist, todo = {source: 0}, deque([source])
    while todo:
        u = todo.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                todo.append(v)
    return dist


def distance_tests():
    # Fixed labelled partition. Reciprocal arrows need not occur together.
    on, off = range(2), range(2, 5)
    arrows = list(product(on, off)) + list(product(off, on))
    slots = [(u, v) for u, v in product(off, repeat=2) if u != v]
    graphs = arrivals = pairs = 0
    gaps = Counter()
    for base in subsets(arrows):
        dist = [distances(base, i) for i in range(5)]
        if any(len(row) < 5 for row in dist):
            continue
        graphs += 1
        times = {}
        for u, v in slots:
            graph = base | {(u, v)}
            # There are ten (vertex, phase) states. Nine ticks suffice.
            by_phase = eventual(graph, 0)
            by_tick, _ = episode(graph, 0, 9)
            assert by_phase == by_tick
            for target in off:
                time = dist[0][u] + 1 + dist[v][target]
                assert by_tick[target] == time
                times[(u, v), target] = time
                arrivals += 1
        for a, b in combinations(slots, 2):
            ab, ba = times[a, b[0]], times[b, a[0]]
            for survivor, d in [(a, ab), (b, ba)]:
                # The survivor is retained throughout this control.
                assert update(base, {a, b}, {survivor}, 0, d - 1) == {survivor}
                assert update(base, {a, b}, {survivor}, 0, d) == {a, b}
            gaps[abs(ab-ba)] += 1
            pairs += 1
    assert arrivals == 18 * graphs and pairs == 15 * graphs and graphs > 0
    return {"backbones": graphs, "first_arrivals": arrivals, "slot_pairs": pairs,
            "order_sensitive_window_widths": {str(k): v for k, v in sorted(gaps.items())}}


def scaffold(m: int):
    # The indices are contiguous in the order source, X, Y, R.
    slots = [(1+i, 1+m+i) for i in range(m)]
    edges = set()
    for i, (x, y) in enumerate(slots):
        r = 1 + 2*m + i
        edges.update({(0, x), (r, y)})
        edges.update((r, u) for j, (u, _) in enumerate(slots) if i != j)
    return edges | {(v, u) for u, v in edges}, slots


def renewal_tests():
    trials = 0
    for m in range(2, 7):
        base, links = scaffold(m)
        slots = set(links)
        for enabled in subsets(slots):
            for d in range(8):
                out = fresh(base, slots, enabled, d)
                if d < 4 or not enabled:
                    expected = set()
                elif d < 6:
                    expected = {j for j in slots if enabled - {j}}
                else:
                    expected = slots
                assert out == expected
                trials += 1
        for i, (_, y) in enumerate(links):
            for j, (x, _) in enumerate(links):
                if i != j:
                    assert fresh(base, slots, set(), 4, {(y, x)}) == {links[j]}

    # Keep every ordinary edge, site and stimulus identical. Vary only the mask.
    base, links = scaffold(3)
    seed_arrow = {(links[1][1], links[0][0])}
    histories = {}
    for count in (1, 2, 3):
        slots = set(links[:count])
        state = fresh(base, slots, set(), 4, seed_arrow)
        sequence = []
        for _ in range(5):
            sequence.append("".join(str(int(e in state)) for e in links[:count]))
            state = fresh(base, slots, state, 4)
        histories[str(count)] = sequence
    assert histories["1"] == ["1", "0", "0", "0", "0"]
    assert histories["2"] == ["10", "01", "10", "01", "10"]
    assert histories["3"] == ["100", "011", "111", "111", "111"]

    # Every active-slot mask, including subsets that do not contain the seed.
    full = set(links)
    for slots in subsets(full):
        robust = bool(slots) and all(fresh(base, slots, slots - {e}, 4) == slots
                                     for e in slots)
        assert robust == (slots == full)

    # Target-placement control. Each X may point to a different X or any Y.
    # Require both failure of solitary self-renewal and full single-loss repair.
    candidates = [[(x, v) for v in range(1, 7) if v != x] for x, _ in links]
    counts = Counter()
    for targets in product(*candidates):
        slots = set(targets)
        no_self = all(e not in fresh(base, slots, {e}, 4) for e in slots)
        repairs = all(fresh(base, slots, slots - {e}, 4) == slots for e in slots)
        counts[repairs, no_self] += 1
        if no_self and repairs:
            assert slots == full
    total = sum(counts.values())
    repair = counts[True, True] + counts[True, False]
    independent = counts[True, False] + counts[False, False]
    assert (total, repair, independent, counts[True, True]) == (125, 86, 124, 1)
    return {"state_deadline_tests": trials, "fixed_ten_sites": histories,
            "target_layouts": total, "layouts_repairing_any_single_loss": repair,
            "layouts_with_some_self_renewal": independent,
            "layouts_passing_both_requirements": counts[True, True],
            "layouts_by_repair_and_self_renewal": {
                "repairs": {"at_least_one_self": counts[True, False],
                            "no_self": counts[True, True]},
                "does_not_repair": {"at_least_one_self": counts[False, False],
                                    "no_self": counts[False, True]}}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so the checks execute.")
    results = {"ring": order_tests(), "directed_graphs": distance_tests(),
               "renewal": renewal_tests()}
    if args.check:
        if json.loads(Path(__file__).with_name("renewal.json").read_text()) != results:
            raise SystemExit("Results differ from renewal.json")
        print("D98 deadline, sequence, and renewal checks passed.")
    else:
        print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
