"""Unit networks on five vertices. Exact arithmetic, including log comparisons."""
from functools import cache
from fractions import Fraction as F
from itertools import combinations, permutations
from typing import NamedTuple
from math import log

N = 5
NODES = tuple(range(N))
EDGES = tuple(str(i) + str(j) for i, j in combinations(NODES, 2))
PAIR = '04'
ZERO = F(0)
ONE = F(1)
BASE = F(1, 2)


def need(test, *detail):
    if not test:
        raise AssertionError(detail)


def det(m):
    """Integer cofactor expansion is enough for order <= 4."""
    if not m:
        return 1
    return sum((-1)**i * a * det([row[:i]+row[i+1:] for row in m[1:]])
               for i, a in enumerate(m[0]) if a)


@cache
def lap(g):
    a = [[0] * N for _ in NODES]
    for e in g:
        i, j = map(int, e)
        a[i][i] += 1
        a[j][j] += 1
        a[i][j] -= 1
        a[j][i] -= 1
    return a


def minor(g, removed):
    keep = [i for i in NODES if i not in removed]
    return det([[lap(g)[i][j] for j in keep] for i in keep])


@cache
def tau(g):
    return minor(g, [N-1])


@cache
def resistance(g, edge=PAIR):
    return F(minor(g, tuple(map(int, edge))), tau(g))


@cache
def diameter(g):
    return max(resistance(g, e) for e in EDGES)


def trees():
    for t in combinations(EDGES, N-1):
        g = frozenset(t)
        if tau(g):
            yield g


def labels(g):
    return ' '.join(sorted(g))


def relabel(g, p):
    return frozenset(''.join(sorted((str(p[int(e[0])]), str(p[int(e[1])]))))
                     for e in g)


def representative(g):
    maps = ((a, *mid, b) for a, b in ((0, 4), (4, 0))
            for mid in permutations((1, 2, 3)))
    return min(labels(relabel(g, p)) for p in maps)


@cache
def log_interval(r, n):
    """Rigorous interval for log r, r positive rational, from atanh."""
    need(r > 0)
    if r < 1:
        lo, hi = log_interval(1/r, n)
        return -hi, -lo
    z = (r - 1) / (r + 1)
    z2, term, s = z*z, z, ZERO
    for k in range(n):
        s += 2 * term / (2*k + 1)
        term *= z2
    return s, s + 2 * term / ((2*n+1) * (1-z2))


@cache
def positive(a, r):
    # Compare a + log r with zero. No floating point decisions.
    if r == 1:
        return a > 0
    if a == 0:
        return r > 1
    if r < 1:
        return not positive(-a, 1/r)  # Nonzero by the interval test below.
    if a > 0:
        return True
    for n in (3, 10, 30, 100, 300, 1000):
        lo, hi = log_interval(r, n)
        if a + lo > 0:
            return True
        if a + hi < 0:
            return False
    raise ArithmeticError(('undecided sign', a, r))


class Cost(NamedTuple):
    """a + log(r), with a and r rational. Comparisons use less(), not tuple order."""
    a: F = ZERO
    r: F = ONE

    def plus(self, c):
        return Cost(self.a+c.a, self.r*c.r)

    def minus(self, c):
        return Cost(self.a-c.a, self.r/c.r)

    def less(self, c):
        return positive(c.a-self.a, c.r/self.r)

    def exact(self):
        return str(self.a) if self.r == 1 else f'{self.a}+ln({self.r})'

    def value(self):
        return float(self.a) + log(self.r)


def lowest(costs):
    it = iter(costs)
    best = next(it)
    for c in it:
        if c.less(best):
            best = c
    return best


@cache
def build(g, e, old=False):
    if e == '-':
        return Cost()
    need(e not in g, g, e)
    r = resistance(g, e)
    need(1+r == F(tau(g | {e}), tau(g)), g, e)
    return Cost(BASE+r) if old else Cost(BASE, 1+r)


def voltage(g, e):
    """Independent grounded Kirchhoff solve by rational Gauss-Jordan."""
    i, j = map(int, e)
    a = [list(map(F, lap(g)[k][:-1])) + [F((i == k)-(j == k))]
         for k in range(N-1)]
    for k in range(N-1):
        p = a[k][k]
        a[k] = [v/p for v in a[k]]
        for m in range(N-1):
            if k != m:
                a[m] = [v-a[m][k]*u for v, u in zip(a[m], a[k])]
    return [row[-1] for row in a] + [ZERO]


def check_graphs():
    n = 0
    flowchecks = 0
    for size in range(4, len(EDGES)+1):
        for edges in combinations(EDGES, size):
            g = frozenset(edges)
            if not tau(g):
                continue
            n += 1
            for d in EDGES:
                v = voltage(g, d)
                i, j = map(int, d)
                need(v[i]-v[j] == resistance(g, d), g, d)
                for e in sorted(set(EDGES)-g):
                    u, w = map(int, e)
                    predicted = (v[u]-v[w])**2 / (1 + resistance(g, e))
                    need(predicted == resistance(g, d)-resistance(g | {e}, d))
                    flowchecks += 1
    star = frozenset(['01', '02', '03', '04'])
    need(build(star, '12') == build(star | {'34'}, '12'))
    need(n == 728 and len(list(trees())) == 125)
    return n, flowchecks
