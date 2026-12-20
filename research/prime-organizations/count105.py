"""Count optimal polygons with 15*r sites for a prime r > 5. Default r = 7."""
from collections import Counter
from itertools import product
from math import gcd, isqrt


def signature(a, p, q):
    """Mixed differences of a p by q layer stored in row-major order."""
    return tuple(a[i*q+j] - a[i*q] - a[j] + a[0]
                 for i in range(1, p) for j in range(1, q))


def layer_counts(p=3, q=5):
    totals, symmetric = Counter(), Counter()
    inversion = [(-i % p)*q + (-j % q) for i in range(p) for j in range(q)]
    for a in product((0, 1), repeat=p*q):
        key = signature(a, p, q)
        totals[key] += 1
        if all(a[k] == a[j] for k, j in enumerate(inversion)):
            symmetric[key] += 1
    return totals, symmetric


def exact_div(num, den):
    quotient, remainder = divmod(num, den)
    if remainder:
        raise ArithmeticError("nonintegral orbit count")
    return quotient


def bracelets(d):
    """All odd-length binary strings modulo shift, reflection and complement."""
    rotations = sum(2**gcd(d, k) for k in range(d))
    return exact_div(rotations + d * 2**((d+1)//2), 4*d)


def burnside(raw, reflection, r, layer_choices=None):
    """For the five-flip component, period 15 requires a zero-sum layer."""
    n = 15*r
    rotation_sum = 0
    for shift in range(1, n):
        d = gcd(shift, n)
        rotation_sum += layer_choices if d == 15 and layer_choices is not None else 2**d
    return exact_div(raw + rotation_sum + n*reflection, 4*n)


def report(r=7, layers=None):
    if r <= 5 or any(r % d == 0 for d in range(2, isqrt(r)+1)):
        raise ValueError("the third factor must be a prime greater than five")
    counts, fixed = layer_counts() if layers is None else layers
    pairs = (r-1)//2
    raw = sum(v**r for v in counts.values())
    reflection = sum(fixed[k]*v**pairs for k, v in counts.items())
    total = burnside(raw, reflection, r)
    periodic = (bracelets(5*r) + bracelets(3*r) + bracelets(15)
                - bracelets(r) - bracelets(5) - bracelets(3) + bracelets(1))
    zero = (0,) * 8
    a, f = counts[zero], fixed[zero]
    return {
        "signatures": len(counts), "aligned": raw, "reflection": reflection,
        "shapes": total, "periodic": periodic, "sporadic": total-periodic,
        "at_3": bracelets(5*r), "at_5": burnside(a**r, f*a**pairs, r, a),
        f"at_{r}": total,
    }


def family():
    layers = layer_counts()
    print("sites,r,shapes,at_3,at_5,unreachable_at_5")
    for r in (7, 11, 13, 17, 19, 23, 29, 31):
        a = report(r, layers)
        print(15*r, r, a["shapes"], a["at_3"], a["at_5"], a["shapes"]-a["at_5"],
              sep=",")


if __name__ == "__main__":
    for key, value in report().items():
        print(key, value)
