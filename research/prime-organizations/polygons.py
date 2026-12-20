"""Odd unit-diameter maximizers, with exact integer tests for closure and symmetry.

A set bit j means reverse the regular edge exp(2 pi i j/n). All geometric
classification uses integers. Complex coordinates are for checks and plots.
"""
from functools import lru_cache
from itertools import product
from math import cos, pi, sin


def primes(n):
    """Distinct prime divisors, ascending."""
    result = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    return result + ([n] if n > 1 else [])


def divide(a, b):
    """Exact division by a monic polynomial. Coefficients in ascending order."""
    a = list(a)
    out = [0] * (len(a) - len(b) + 1)
    for k in reversed(range(len(out))):
        out[k] = a[k + len(b) - 1]
        for j, c in enumerate(b):
            a[k + j] -= c * out[k]
    if any(a):
        raise ArithmeticError("nonzero remainder")
    return tuple(out)


@lru_cache(None)
def cyclotomic(n):
    poly = (-1,) + (0,) * (n - 1) + (1,)
    for d in range(1, n):
        if n % d == 0:
            poly = divide(poly, cyclotomic(d))
    return poly


def squarefree_masks(r):
    """List binary multiples of Phi_r with degree below r, including zero.

    Set the quotient from high to low. Its next coefficient is forced once
    we choose the corresponding high bit of the product. Check the low bits.
    """
    phi = cyclotomic(r)
    deg = len(phi) - 1
    for high in range(1 << (r - deg)):
        a = [0] * r
        for k in reversed(range(r - deg)):
            c = ((high >> k) & 1) - a[k + deg]
            if c:
                for j, b in enumerate(phi):
                    a[k + j] += c * b
        if all(x in (0, 1) for x in a[:deg]):
            yield sum(x << j for j, x in enumerate(a))


def masks(n):
    """Exhaust all closing sign choices without assuming a prime-cycle rule."""
    if n < 3 or n % 2 == 0:
        raise ValueError("use odd n >= 3")
    r = 1
    for p in primes(n):
        r *= p
    m = n // r
    # Phi_n(X) = Phi_r(X^m). Each residue modulo m must close separately.
    spread = [sum(((bits >> j) & 1) << (j * m) for j in range(r))
              for bits in squarefree_masks(r)]
    for blocks in product(spread, repeat=m):
        yield sum(block << j for j, block in enumerate(blocks))


def rotate(x, n, k):
    return ((x << k) & ((1 << n) - 1)) | (x >> (n - k))


def orbit(x, n):
    """Rotations, reflections and global sign reversal, with duplicates removed."""
    y = int(f"{x:0{n}b}"[::-1], 2)
    full = (1 << n) - 1
    return {rotate(z, n, k) for z in (x, y, full ^ x, full ^ y) for k in range(n)}


def classes(n):
    """Map the smallest integer representative to all its aligned masks."""
    todo = set(masks(n))
    groups = {}
    while todo:
        variants = orbit(next(iter(todo)), n)
        if not variants <= todo:
            raise ArithmeticError("closure set is not invariant under symmetries")
        groups[min(variants)] = variants
        todo -= variants
    return dict(sorted(groups.items()))


def directions(x, n):
    return sorted((2 * j + n * ((x >> j) & 1)) % (2 * n) for j in range(n))


def turns(x, n):
    """Exterior turns at vertices in units of pi/n."""
    a = directions(x, n)
    return tuple((d - a[j-1]) % (2 * n) for j, d in enumerate(a))


def vertices(x, n):
    z = 0j
    points = []
    s = 2 * sin(pi / (2 * n))
    for k in directions(x, n):
        points.append(z)
        z += s * complex(cos(k * pi / n), sin(k * pi / n))
    if abs(z) > 1e-10:
        raise ArithmeticError("polygon did not close")
    return points


def distances(groups):
    """Minimum aligned Hamming distance, with one endpoint fixed by symmetry."""
    keys = list(groups)
    return {(x, y): min((x ^ z).bit_count() for z in groups[y])
            for i, x in enumerate(keys) for y in keys[i + 1:]}


def reachable(edges, budget):
    """Component of the regular shape using at most budget flips per step."""
    reached = {0}
    neighbors = {}
    for (x, y), d in edges.items():
        if d <= budget:
            neighbors.setdefault(x, []).append(y)
            neighbors.setdefault(y, []).append(x)
    todo = [0]
    while todo:
        for y in neighbors.get(todo.pop(), []):
            if y not in reached:
                reached.add(y)
                todo.append(y)
    return reached


def census(n):
    groups = classes(n)
    edges = distances(groups)
    p, q = primes(n)[0], primes(n)[-1]
    profiles = {tuple(sorted(turns(x, n))) for x in groups}
    asymmetric = sum(all(rotate(x, n, n // d) != x for d in primes(n))
                     for x in groups)
    threshold = next(k for k in sorted({0, *edges.values()})
                     if len(reachable(edges, k)) == len(groups))
    return (n, f"{n * sin(pi / (2 * n)):.9f}", sum(map(len, groups.values())),
            len(groups), asymmetric, len(profiles), min(edges.values(), default="-"),
            len(reachable(edges, p)), len(reachable(edges, q-1)), threshold)


if __name__ == "__main__":
    print("n,H_max,aligned_masks,shapes,sporadic,one_site_histograms,"
          "min_flips,reachable_at_smallest_prime,reachable_below_largest_prime,"
          "connectivity_threshold")
    for size in range(3, 46, 2):
        print(*census(size), sep=",")
