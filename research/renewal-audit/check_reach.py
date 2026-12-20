"""Replay with the Python files in PR 187. No network or third-party packages.

Usage: python3 check_reach.py /path/to/research/renewal-timing
The supplied directory must be the trusted checkout described in REACH.md.
"""

from collections import defaultdict
from pathlib import Path
import sys


def access(rules, state, budget):
    """Minimum costs in the fixed-repertoire encoding described in REACH.md."""
    roles = tuple(1 << i for i in range(len(rules)))
    cost = {x: 0 for x in roles if x & state}
    # Each enabled parent group offers an edge from each of its members.
    edges = [(x, z) for z, groups in zip(roles, rules) for p in groups
             if state & p == p for x in roles if x & p]
    # Unit prices. Relax all feasible paths, including multi-step paths.
    for _ in roles:
        for x, z in edges:
            if x in cost and (z not in cost or cost[x] + 1 < cost[z]):
                cost[z] = cost[x] + 1
    return sum(z for z, c in cost.items() if c <= budget)


def check_truth_tables(n, allow_self, expected):
    """Use the alternate enumerator in #187 and a bounded survival check."""
    from test_timing import block_all_one_at_a_time, truth_tables

    def survives(f, state):
        for _ in range(len(f)):
            state = f[state]
        return bool(state)

    tables = defaultdict(set)
    for f in truth_tables(n, allow_self):
        if block_all_one_at_a_time(f):
            observed = tuple(s | y for s, y in enumerate(f))
            tables[observed].add(tuple(survives(f, s) for s in range(len(f))))
    assert tables == expected


def run(directory):
    sys.path.insert(0, str(directory.resolve()))
    from hidden import ABC, DORMANT
    from renewal import maps, persists, table

    for state in range(8):
        for budget in range(4):
            assert access(ABC, state, budget) == access(DORMANT, state, budget)
    assert not persists(table(ABC), 6) and persists(table(DORMANT), 6)
    print("Both maps agree on access. Only the second continues from BC.")

    for n, allow_self in [(2, True), (3, True), (3, False), (4, False)]:
        bits = [1 << i for i in range(n)]
        total = 0
        groups = defaultdict(set)
        for record in maps(n, allow_self):
            if record is None:  # excluded by the original minimality test
                continue
            total += 1
            rules, f = record
            states = range(1 << n)
            observed = tuple(access(rules, s, 1) for s in states)
            assert observed == tuple(s | f[s] for s in states)
            if not allow_self:
                for s in states:
                    recovered = sum(bit for bit in bits if bit & observed[s & ~bit])
                    assert recovered == f[s]
            groups[observed].add(tuple(persists(f, s) for s in states))
        check_truth_tables(n, allow_self, groups)
        ambiguous = sum(len(outcomes) > 1 for outcomes in groups.values())
        print(n, allow_self, total, len(groups), ambiguous)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("Use python3 check_reach.py /path/to/research/renewal-timing")
    run(Path(sys.argv[1]))
