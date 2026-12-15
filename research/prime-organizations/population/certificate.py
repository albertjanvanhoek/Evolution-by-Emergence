"""Rational bounds for the exploratory survival counterfactual in SURVIVAL.md.

Run from research/prime-organizations with python3 -m population.certificate.
No floating-point geometry, fitted growth rates or convergence tests are used.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt
from typing import NamedTuple

from polygons import classes, directions

S = 10**15
LOW, HIGH = F(49, 4), F(2451, 200)
TYPES = tuple(range(7, 30, 2))

# Order by size and then by mask. Entries are just proposed witnesses.
# Check every inequality below. No accuracy assumption on how these were found.
UPPER = {
    "rings": (1, 48668517, 1419831651, 7576187811, 10000000000, 7391604792,
              3585271992, 1237327025, 319843455, 64151641, 10258130, 1489425),
    "three": (1, 46972613, 1371850240, 7343010570, 9692295701, 10000000000,
              7162988445, 3451516664, 1185621144, 305386183, 61076383, 9742935, 1411414),
}
LOWER = {
    "five": (0, 45756995, 1338585745, 7198934386, 9487110037, 10000000000,
             7015281062, 3350898760, 1143695542, 293082705, 58363071, 9274665, 1338460),
    "all": (0, 45468213, 48194149, 1328642407, 7145507326, 9419015921, 9715445064,
            10000000000, 9916831162, 9662743133, 6956844700, 3313770352, 1125540061,
            1125245132, 1115527497, 1126091801, 1112968228, 1127957879, 1122602402,
            1134572761, 1126265202, 1127708937, 284807554, 56643971, 56679812,
            56670256, 56710153, 8947629, 8914021, 8793664, 8856868, 8676884,
            8913615, 8794711, 8617809, 8949981, 8887393, 8870607, 8743721, 8812262,
            8925095, 8937491, 8835041, 8881772, 8840970, 8928141, 8961765, 8919956,
            8955985, 8938536, 1259583),
}


class I(NamedTuple):
    """Closed interval [lo/S, hi/S]. Arithmetic rounds outwards."""
    lo: int
    hi: int

    def __add__(a, b):
        return I(a.lo+b.lo, a.hi+b.hi)

    def __sub__(a, b):
        return I(a.lo-b.hi, a.hi-b.lo)

    def __mul__(a, b):
        products = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
        return I(min(products)//S, -(-max(products)//S))

    def __truediv__(a, b):
        if b.lo <= 0:
            raise ValueError("divisor must be positive")
        ends = [(x*S, y) for x in a for y in b]
        return I(min(x//y for x, y in ends), max(-(-x//y) for x, y in ends))

    def sqrt(a):
        return I(isqrt(a.lo*S), isqrt(a.hi*S)+1)


def integer(k):
    return I(k*S, k*S)


def pi_bounds():
    # Machin's identity. Bound arctan(1/q) by adjacent alternating sums.
    def atan(q):
        a = sum(F((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(14))
        return a, a + F(1, 29*q**29)
    a, b = atan(5)
    c, d = atan(239)
    return I((16*a-4*d)*S//1, -((4*c-16*b)*S//1))


@lru_cache(None)
def trig(turn):
    """Enclose cos(pi*turn), sin(pi*turn) by Taylor polynomials on [-pi, pi]."""
    turn = (turn+1) % 2 - 1
    x = pi_bounds()*integer(turn.numerator)/integer(turn.denominator)
    if max(abs(x.lo), abs(x.hi)) > 4*S or 4**33*S >= factorial(33):
        raise ArithmeticError("Taylor remainder bound")
    neg_square = integer(0) - x*x
    c = cos_term = integer(1)
    s = sin_term = x
    for k in range(2, 33, 2):
        cos_term = cos_term*neg_square/integer(k*(k-1))
        sin_term = sin_term*neg_square/integer(k*(k+1))
        c, s = c+cos_term, s+sin_term
    # Degrees 32 and 33. Both remainders are smaller than 1/S.
    return c+I(-1, 1), s+I(-1, 1)


@lru_cache(None)
def geometry(state, anchor=0):
    n, mask = state
    side = trig(F(1, 2*n))[1] / trig(F(1, 30))[1]
    x = y = integer(0)
    points = []
    for k in directions(mask, n):
        points.append((x, y))
        c, s = trig(F(k, n))
        x, y = x+side*c, y+side*s
    if not (x.lo <= 0 <= x.hi and y.lo <= 0 <= y.hi):
        raise ArithmeticError("open polygon")
    cx, cy = [sum(col, integer(0))/integer(n) for col in zip(*points)]
    u, v = points[anchor][0]-cx, points[anchor][1]-cy
    radius = (u*u+v*v).sqrt()
    centered = [(a-cx, b-cy) for a, b in points]
    rotated = [((a*u+b*v)/radius, (b*u-a*v)/radius) for a, b in centered]
    return rotated, side*integer(n)


def squared(p, q):
    a, b = p[0]-q[0], p[1]-q[1]
    z = a*a + b*b
    return I(max(0, z.lo), z.hi)


@lru_cache(None)
def costs(source, target, anchor=0):
    """All producers are considered, including ties and wrapping losses."""
    sites, _ = geometry(source, anchor if source[1] else 0)
    dest, length = geometry(target, anchor if target[1] else 0)
    fixed = integer(len(dest)) + length
    rows = [[squared(p, q) for p in sites] for q in dest]
    bounds = []
    for i in range(len(sites)):
        live = [j for j in range(len(sites)) if (j-i) % len(sites) >= 3]
        lo = fixed.lo + sum(min(row[j].lo for j in live) for row in rows)
        hi = fixed.hi + sum(min(row[j].hi for j in live) for row in rows)
        bounds.append(I(lo, hi))
    return bounds


def states(menu):
    if menu not in UPPER and menu not in LOWER:
        raise ValueError("unknown menu")
    extra = {"three": (15, 1057), "five": (15, 4681)}.get(menu)
    return [(n, a) for n in TYPES for a in classes(n)
            if a == 0 or (n, a) == extra or menu == "all"]


def check_anchor(menu, anchor):
    """Check Mv < v for extinction or F(v) >= v for survival. All comparisons exact."""
    types = states(menu)
    upper = menu in UPPER
    witness = UPPER[menu] if upper else LOWER[menu]
    if len(witness) != len(types) or min(witness) < int(upper):
        raise ArithmeticError("invalid vector")
    v = [F(x, 10**10 if upper else 2500*10**10) for x in witness]
    if max(v) > 1:
        raise ArithmeticError("invalid probability")
    mult = {n: sum(m == n for m, _ in types) for n in TYPES}
    ratios = []
    for i, source in enumerate(types):
        n = source[0]
        harvest = (HIGH if upper else LOW)*min(n-3, 9)
        result = mass = F(0)
        for j, target in enumerate(types):
            m = target[0]
            if abs(n-m) > 2:
                continue
            weight = F(1, 20*mult[m])
            if i == j:
                weight += F(17 + int(n in (7, 29)), 20)
            mass += weight
            # Maximize expected offspring for extinction. Minimize survival otherwise.
            bills = costs(source, target, anchor if source[1] or target[1] else 0)
            if len(bills) != n or any(c.lo > c.hi or c.lo <= 0 for c in bills):
                raise ArithmeticError("invalid cost bounds")
            for c in bills:
                z = F(c.lo if upper else c.hi, S)/harvest
                one, two = max(0, 1-z), max(0, 1-2*z)
                result += weight*v[j]*(one + (1 if upper else 1-v[j])*two)/n
        if mass != 1:
            raise ArithmeticError("proposal probabilities")
        if upper and result >= F(9998, 10000)*v[i]:
            raise ArithmeticError((menu, source, "extinction bound failed"))
        if not upper and result < F(100003, 100000)*v[i]:
            raise ArithmeticError((menu, source, "survival bound failed"))
        if v[i]:
            ratios.append(result/v[i])
    return (max(ratios) if upper else min(ratios)), v[types.index((17, 0))]


def check(menu):
    # For each two-option comparison, also vary the choice of reference vertex
    # on the only nonregular shape. Relabelling the block starts preserves the law.
    anchors = range(15) if menu in ("three", "five") else (0,)
    results = [check_anchor(menu, anchor) for anchor in anchors]
    return (max if menu in UPPER else min)(results)


if __name__ == "__main__":
    for name in (*UPPER, *LOWER):
        ratio, start = check(name)
        # Decimal display only. Bounds above use rational comparisons.
        print(name, "max Mv/v" if name in UPPER else "min F(v)/v",
              f"{float(ratio):.9f}", "v(17)", f"{float(start):.12f}")
