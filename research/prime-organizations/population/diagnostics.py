"""Exploratory controls prompted by the planned contrast. See RESULTS.md."""
from dataclasses import replace
from math import fsum

from .model import (CAPS, aggregate, bills, catalogue, cost_rows, founders,
                    fraction, kernel, proposals, run)


def mix_bills(menu, mode):
    """Match the regular costs by source size, destination size and shock index."""
    states = catalogue(menu)
    rings = catalogue("regular")
    full = cost_rows(menu, "diameter", 1)
    base = cost_rows("regular", "diameter", 1)
    idx = {x.n: i for i, x in enumerate(rings)}

    def mix(i, j):
        r, s = idx[states[i].n], idx[states[j].n]
        old, new = base[r][s], full[i][j]
        wire_saved = rings[s].perimeter - states[j].perimeter
        if mode == "copied":
            return new if i == j else old
        if mode == "changed":
            return new if i != j else old
        if mode == "wire":
            return tuple(c - wire_saved for c in old)
        if mode == "delivery":
            return tuple(c + wire_saved for c in new)
        raise ValueError("unknown cost comparison")

    return tuple({j: mix(i, j) for j in row} for i, row in enumerate(full))


def means(states, costs):
    """Equal weights for resource caps. Return a share and a survival probability."""
    q = proposals(states)
    start = founders(states)
    rows = []
    for cap in CAPS:
        counts, probability = run(kernel(states, q, costs, cap, 12), start)
        rows.append((fraction(aggregate(states, counts)), probability))
    return tuple(fsum(col)/len(rows) for col in zip(*rows))


def shortfalls():
    """Template price shortfalls as fractions of the regular maximum at that size."""
    rings = {x.n: x for x in catalogue("regular")}
    return {(x.n, x.code): max(0, 1-x.perimeter/rings[x.n].perimeter)
            for x in catalogue("templates") if x.code}


def filtered(tolerance):
    """Every size always has three proposal slots. Ineligible slots encode a ring."""
    if tolerance < 0:
        raise ValueError("negative tolerance")
    gap = shortfalls()
    rings = {x.n: x for x in catalogue("regular")}
    return tuple(x if not x.code or gap[x.n, x.code] <= tolerance+1e-12
                 else replace(rings[x.n], code=x.code)
                 for x in catalogue("templates"))


def sensitivity():
    """All distinct positive breakpoints, with the exact cutoff as the first row."""
    rings = catalogue("regular")
    reference, reference_alive = means(rings, cost_rows("regular", "diameter", 1))
    steps = [(0.0, 0, 0)] + sorted((v, n, k) for (n, k), v in shortfalls().items()
                                   if v > 1e-12)
    for cutoff, size, template in steps:
        states = filtered(cutoff)
        share, alive = means(states, bills(states))
        yield cutoff, size, template, share, 100*(share-reference), 100*(alive-reference_alive)
