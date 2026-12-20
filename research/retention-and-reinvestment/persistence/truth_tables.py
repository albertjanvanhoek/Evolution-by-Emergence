"""Exhaustive small-horizon solver for D67, independent of the age argument.

A truth table is an integer with one bit per history. History i is the binary
expansion of i, oldest bit first. Equivalence classes of histories are bit
masks in the same representation. No prediction of checkpoint lengths or
privileged representation of the retained bit is used.
"""
from functools import lru_cache


def coordinate(t, index):
    return sum(1 << i for i in range(1 << t) if (i >> index) & 1)


def lift(table, t):
    """Both continuations of a history enter the round with the same memory."""
    return sum(3 << (2 * i) for i in range(1 << (t - 1)) if (table >> i) & 1)


def refine(parts, test):
    return tuple(piece for part in parts for piece in (part & test, part & ~test) if piece)


def observations(t, public, universe):
    """Enumerate all bundles of readings, merging identical partitions and prices."""
    absolute = [coordinate(t, i) for i in range(t)]
    changes = [a ^ b for a, b in zip(absolute, absolute[1:])]
    start = (universe,)
    if public and t > 1:
        start = refine(start, absolute[1])
    bundles = {(start, 0, 0)}
    for index, reading in enumerate(absolute + changes):
        is_abs = int(index < t)
        extra = {(refine(parts, reading), a + is_abs, b + 1 - is_abs)
                 for parts, a, b in bundles}
        bundles.update(extra)
    return bundles


@lru_cache(maxsize=None)
def encodings(parts):
    """All Boolean functions on observed classes, up to complement.

    The class containing history 0 is assigned zero. Inverting the stored bit
    and all its decoders is free. A constant is dominated by the empty slot.
    """
    codes = [0]
    for part in parts:
        if not part & 1:
            codes += [code | part for code in codes]
    return frozenset(codes)


@lru_cache(maxsize=None)
def actions(t, arm, terminal, public, known_zero):
    full = 1 if known_zero else (1 << (1 << t)) - 1
    target = coordinate(t, 0)
    bundles = observations(t, public, full) if arm != "A" else {((full,), 0, 0)}
    # Half of all functions on prior histories suffice by complement symmetry.
    n_old = 1 << ((1 << (t - 1)) - 1) if arm in "CD" and t > 1 and not known_zero else 1
    edges = {}
    for previous in range(0, 2 * n_old, 2):
        prior = lift(previous, t)
        by_output = {}
        for fresh, a, b in bundles:
            joint = refine(fresh, prior) if prior else fresh
            # A class containing two possible answers forces universal coverage.
            cover = any(piece & target and piece & ~target for piece in joint)
            if terminal or arm in "AB":
                outputs = (0,)
            elif arm == "C":
                outputs = encodings(fresh) | {prior}
            else:
                outputs = encodings(joint)
            for successor in outputs:
                by_output.setdefault(successor, set()).add((a, b, int(cover)))
        # Retain componentwise undominated cost vectors only.
        choices = []
        for successor, vectors in by_output.items():
            for a, b, cover in vectors:
                if not any(x <= a and y <= b and z <= cover and (x, y, z) != (a, b, cover)
                           for x, y, z in vectors):
                    choices.append((successor, a, b, cover))
        edges[previous] = choices
    return edges


def exact_search(s, arm, horizon=4, public=False, known_zero=False):
    """Minimise cost for each prefix. Four rounds require only 16 final histories."""
    if not 1 <= horizon <= 4:
        raise ValueError("This exhaustive checker is limited to four rounds.")
    states = {0: 0}
    best = [0]
    for t in range(1, horizon + 1):
        next_states = {}
        edges = actions(t, arm, t == horizon, public, known_zero)
        for previous, spent in states.items():
            before = spent + (s.h if previous else 0)
            for successor, a, b, cover in edges[previous]:
                cost = before + a * s.p + b * s.q + cover * s.r
                if successor not in next_states or cost < next_states[successor]:
                    next_states[successor] = cost
        states = next_states
        best.append(min(states.values()))
    return best
