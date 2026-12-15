"""Count optimal 105-gons using 7 layers of 3 x 5 bits. Standard library only."""
from collections import Counter
from itertools import product
from math import gcd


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


def burnside(raw, reflection, at_five=False):
    """Nonidentity shifts fix strings of period dividing gcd(shift,105)."""
    rotation_sum = 0
    for shift in range(1, 105):
        d = gcd(shift, 105)
        rotation_sum += 38 if at_five and d == 15 else 2**d
    return exact_div(raw + rotation_sum + 105*reflection, 420)


def report():
    counts, fixed = layer_counts()
    raw = sum(v**7 for v in counts.values())
    reflection = sum(fixed[k]*v**3 for k, v in counts.items())
    total = burnside(raw, reflection)
    periodic = (bracelets(35) + bracelets(21) + bracelets(15)
                - bracelets(7) - bracelets(5) - bracelets(3) + bracelets(1))
    zero = (0,) * 8
    a, f = counts[zero], fixed[zero]
    return dict(signatures=len(counts), aligned=raw, reflection=reflection,
                shapes=total, periodic=periodic, sporadic=total-periodic,
                at_3=bracelets(35), at_5=burnside(a**7, f*a**3, at_five=True),
                at_7=total)


if __name__ == "__main__":
    for key, value in report().items():
        print(key, value)
