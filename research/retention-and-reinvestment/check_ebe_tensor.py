"""Small exact checks for the EbE research note. Requires Python 3.10+.

    python3 check_ebe_tensor.py
    python3 check_ebe_tensor.py /path/to/openai-math

The optional argument names a local Git clone with the pinned release.
No downloads. The script checks finite examples, source references and
arithmetic. The mathematical hypotheses and the proof are in the note.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, log2
from pathlib import Path
from subprocess import check_output
import sys

REV = "0a7d702ba75db81ba09de7600adeefcd637588c1"
ATG = "preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex"
NT = "lean/OAI/NumberTheory/"


def check(ok, claim):
    if not ok:
        raise AssertionError(claim)


def timing_thresholds(A, g, h, k, m):
    """Worst reserve and last time the net advantage can be nonpositive."""
    gain = k*g - m*h
    if gain <= 0:
        return None
    reserve = A + h*(m-k)
    j, left = divmod(reserve, gain)
    return reserve, j*m + m-k + left//(g-h)


def periodic_history(A, g, h, uses, m):
    """Enumerate one periodic history until its within-block low is positive."""
    check(len(uses)*g > m*h, "positive block gain required")
    values = [-A]
    while True:
        for i in range(1, m+1):
            values.append(values[-1] - h + g*(i in uses))
        if min(values[-m:]) > 0:
            return -min(values), max(t for t,x in enumerate(values) if x <= 0)


def check_timing():
    cases = 0
    for m in range(1, 7):
        for k in range(1, m+1):
            for A,g,h in product(range(5), range(1, 7), range(4)):
                bound = timing_thresholds(A, g, h, k, m)
                if bound is None:
                    continue
                late = tuple(range(m-k+1, m+1))
                check(periodic_history(A, g, h, late, m) == bound, "sharp bound")
                for uses in combinations(range(1, m+1), k):
                    observed = periodic_history(A, g, h, uses, m)
                    check(all(x <= y for x,y in zip(observed, bound)), "timing")
                    cases += 1
    check(cases == 7615, "coverage of the positive-margin timing grid")
    check(timing_thresholds(3, 5, 1, 2, 10) is None, "zero margin")
    check(timing_thresholds(3, 4, 1, 2, 10) is None, "negative margin")
    print(cases, "positive-margin periodic timing cases checked.")
    for uses, expected in [((5, 10), (7, 14)), ((9, 10), (11, 18))]:
        r,t = periodic_history(3, 8, 1, uses, 10)
        check((r,t) == expected, "worked timing example")
        print(f"Uses {uses}. Reserve {r}. Permanently ahead from {t+1}.")


def diagonal(d):
    return {(i, i, i) for i in range(d)}


def little_cw(d):
    # Coordinate zero represents e_1 in the paper.
    return {tuple(0 if i == k else j for i in range(3))
            for k in range(3) for j in range(1, d)}


def ranks_by_disjoint_rows(support, d):
    """For these supports, every column has a unique nonzero row."""
    out = []
    for i in range(3):
        rows = set()
        columns = set()
        for word in support:
            col = word[:i] + word[i+1:]
            check(col not in columns, "another nonzero entry in this column")
            columns.add(col)
            rows.add(word[i])
        check(rows == set(range(d)), "at least one row is empty")
        out.append(len(rows))
    return tuple(out)


def check_one_copy():
    d = 256
    for name, support in [("D", diagonal(d)), ("U", little_cw(d))]:
        print(name, "cut ranks", ranks_by_disjoint_rows(support, d))
    # A star of two binary wires. Keep the two incoming labels at the
    # centre only when they agree. All nonzero terms have coefficient 1.
    terms = [(2*i+a, 2*i+a, 2*i+b) for i, a, b in
             product(range(d), range(2), range(2)) if a == b]
    check(len(terms) == 2*d and set(terms) == diagonal(2*d), "star output")
    check(all(len({0, 1, 2} - set(edge)) == 1
              for edge in [(0, 1), (0, 2), (1, 2)]), "one wire misses a cut")
    # Each wire at most doubles the size of the three-slice decomposition.
    k = next(i for i in range(20) if 3 * 2**i >= 2*d)
    check(k == 8, "one-copy lower bound from slice rank")
    print("Exact one-copy D -> D512 costs 2. U -> D512 needs at least", k)


def check_two_errors():
    # Deliberately loose log bounds proved with integers. All logs base 2.
    check(255 < 2**8 and 3**5 < 2**8, "source price bounds")
    check(1003**220 < 2 * 1000**220, "norm penalty bound")
    check(F(1, 220) + F(1, 129) < F(1, 80), "combined penalty")
    a = F(1, 80)
    upper_U = F(8) + F(3, 2)*F(8, 5)
    n = 10
    for bits, expected in [(8, 11), (9, 26)]:
        price = F(3, 2)*bits
        loss = (3*n*bits*a + F(3, 2)*F(8, 5))/(1-a)
        lower = n*(price - upper_U) - loss
        check(lower.denominator != 1 and ceil(lower) == expected, "wire bound")
        # This second calculation is only for comparing the rounded numbers.
        eta = log2(1.003) + 1/129
        approx = (n*(1.5*bits - log2(255) - 1.5*log2(3))
                  - (3*n*bits*eta + 1.5*log2(3))/(1-eta))
        print(f"U x {n} -> D{2**bits} x {n}, two errors. "
              f"B > {lower}  (unrelaxed {approx:.6f}), hence B >= {expected}")
    check(2*n + 5 == 25 < 26, "paid budget window")
    rate = F(27, 2) - F(27, 79)
    offset = 12 + F(192, 79)
    check(rate > 13 and 2*rate-offset > 4, "joint two-error horizon")
    print("Relaxed joint bound for N outputs from one D256")
    print(f"B > ({rate}) N - {offset} for the given error tolerances")


def check_delivery():
    start, required, flow = F(12), F(27, 2), F(2)
    check(start + flow >= required, "one output is consistent with the bound")
    check(start + 2*flow < 2*required, "two outputs impossible with four wires")
    check(start + flow < required + start, "cannot both deliver and restore")
    check(int(start / (required-flow)) == 1, "exact delivery horizon")
    check(ceil(required-flow) == 12, "necessary sustained integer return")
    check(2*9 - flow == 16, "simple construction for ongoing supply")
    print("Two fresh wires per round allow exactly one D512 delivery.")
    print("Integer return per output for sustained exact delivery")
    print("At least 12 necessary. 16 sufficient by rebuilding.")


def check_release(path):
    def lines(name):
        return check_output(["git", "-C", str(path), "show", REV + ":" + name],
                            encoding="utf-8").splitlines()
    tex = lines(ATG)
    check("two-error bound" in tex[233] and "Coppersmith" in tex[317],
          "paper source at expected lines")
    for p, line in [("ExtendedRiemannHypothesis/Price/Height/Close.lean", 20),
                    ("ABC/HeightPrice/Close.lean", 71)]:
        call = lines(NT+p)[line-1].strip()
        check("exists_of_heightObstruction heightObstruction" in call,
              "expected theorem call")
        print(p, line, call)


if __name__ == "__main__":
    check_timing()
    check_one_copy()
    check_two_errors()
    check_delivery()
    if len(sys.argv) > 1:
        check_release(Path(sys.argv[1]))
    print("All requested example checks passed. No Lean compilation performed.")
