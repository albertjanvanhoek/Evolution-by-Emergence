"""Second count via 5 layers of 21 bits and cyclotomic residues, without matrices."""
from collections import Counter
from math import prod

from polygons import cyclotomic


def residues(n):
    """Injectively encode binary polynomials modulo Phi_n as single integers.

    For two such polynomials the remainder of their difference has each
    coefficient bounded by the column sums of absolute values below. Use
    a base large enough that a nonzero remainder cannot vanish at that base.
    """
    phi = cyclotomic(n)
    rows = list(monomials(phi, n))
    bounds = [sum(map(abs, col)) for col in zip(*rows)]
    base = 2*max(bounds) + 2
    # After adding the same offset to every sum, the digits lie in [0,base).
    return [sum(c*base**i for i, c in enumerate(row)) for row in rows]


def monomials(phi, n):
    """Remainders of 1, X, ..., X^(n-1) by the companion recurrence."""
    row = [1] + [0]*(len(phi)-2)
    for _ in range(n):
        yield row
        row = [a - row[-1]*b for a, b in zip([0] + row[:-1], phi)]


def subset_counts(weights):
    counts = Counter({0: 1})
    for w in weights:
        add = {x+w: v for x, v in counts.items()}
        counts.update(add)
    return counts


def second_count():
    weights = residues(21)
    # A coset slice has one of the possible values in Q(zeta_21).
    # All five slices must agree. For reflection only slice zero is fixed.
    pairs = [weights[0]] + [weights[i] + weights[-i] for i in range(1, 11)]
    symmetric = subset_counts(pairs)
    totals = subset_counts(weights)
    raw = sum(v**5 for v in totals.values())
    fixed = sum(v*totals[k]**2 for k, v in symmetric.items())
    # Remove all shorter periods first. Every proper period closes.
    prim, prim_fixed = raw, fixed
    for d in (1, 3, 5, 7, 15, 21, 35):
        mu = prod(-1 for p in (3, 5, 7) if d % p != 0)
        prim += mu * 2**d
        prim_fixed += mu * 2**((d+1)//2)
    e1, rem = divmod(prim + 105*prim_fixed, 420)
    if rem:
        raise ArithmeticError("nonintegral count")
    return raw, fixed, prim, prim_fixed, e1


if __name__ == "__main__":
    print("aligned, fixed, primitive, fixed primitive, sporadic")
    print(*second_count())
