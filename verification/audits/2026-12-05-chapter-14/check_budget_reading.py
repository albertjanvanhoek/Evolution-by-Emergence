"""Checks for the finite claims in Chapter 14, section "A second reading: the proof as a budget".

1. Divisibility of the lemniscate sine's derivatives at 0, as stated in Rubinstein's outline
   (version 1.5): for every prime p = 3 mod 4, p^floor(a*p/(p^2-1)) divides the a-th derivative.
   Checked for all a <= 160 and all such primes below 60. This checks the formula as it was
   transcribed, not the proof that uses it.
2. The toy trade-off (first version): a cost m^k within a budget x allows a chain of length
   x^(1/k), and the bound 1/m then has exponent 1/k. Kept as a consistency check only.
3. Added after REVIEW_BUDGET.md:
   (a) B1: maximising the net gain A*m - B*m^2 gives m = A/(2B), not a square root; a separate
       budget B*m^2 <= X gives m = sqrt(X/B). The two scale as B^-1 and B^-1/2.
   (b) B3: with raw error x/m + m^(k-1), the balance gives m ~ x^(1/k), raw error x^(1-1/k),
       normalised error x^(-1/k). Only k = 2 makes the chain exponent equal the raw-error exponent.
   (c) B7: Davenport-Heilbronn coefficients a(n) = Re chi(n) + kappa * Im chi(n), chi mod 5 with
       chi(2) = i, are not multiplicative: a(2) a(3) = -kappa^2, a(6) = 1.

Run with: python3 check_budget_reading.py   (exits with an error if a claim fails)
"""
from fractions import Fraction
from math import factorial, isclose, log

N = 160

# The lemniscate sine sl satisfies sl'' = -2 sl^3 with sl(0) = 0, sl'(0) = 1.
c = [Fraction(0)] * (N + 3)
c[1] = Fraction(1)
for n in range(N):
    cube = Fraction(0)  # coefficient of z^n in sl^3
    for i in range(n + 1):
        if c[i] == 0:
            continue
        for j in range(n + 1 - i):
            if c[j] == 0 or c[n - i - j] == 0:
                continue
            cube += c[i] * c[j] * c[n - i - j]
    c[n + 2] = -2 * cube / ((n + 2) * (n + 1))

derivs = {n: c[n] * factorial(n) for n in range(N + 1) if c[n] != 0}
assert all(v.denominator == 1 for v in derivs.values()), "derivatives should be integers"
assert [int(derivs[n]) for n in (1, 5, 9, 13)] == [1, -12, 3024, -4390848]


def is_prime(p):
    return p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))


primes = [p for p in range(3, 60) if is_prime(p) and p % 4 == 3]
for a, v in derivs.items():
    for p in primes:
        needed = (a * p) // (p * p - 1)
        w, k = abs(int(v)), 0
        while w % p == 0:
            w //= p
            k += 1
        assert k >= needed, f"p={p}, a={a}: valuation {k} < {needed}"
print(f"1. divisibility holds for {len(derivs)} nonzero derivatives (a <= {N}), primes {primes}")

# 2. Toy trade-off. The largest m with m^k <= x is x^(1/k); the bound 1/m is x^(-1/k).
for k in (2, 3, 4):
    for x in (2 ** 60, 2 ** 120):  # exact k-th powers, so no rounding
        m = int(round(x ** (1 / k)))
        while (m + 1) ** k <= x:
            m += 1
        while m ** k > x:
            m -= 1
        exponent = -log(1 / m) / log(x)
        assert isclose(exponent, 1 / k, rel_tol=1e-9), (k, x, exponent)
print("2. toy trade-off: cost m^k within budget x gives exponent 1/k (k = 2, 3, 4)")

# 3(a). Net-gain optimum versus a fixed quadratic budget.
from fractions import Fraction as F
A, B, X = F(6), F(1, 2), F(800)
best = max(range(1, 200), key=lambda m: A * m - B * m * m)
assert best == A / (2 * B)  # = 6
assert (X / B) ** 0.5 == 40  # sqrt(800 / 0.5)
for factor in (2, 4):  # raise the coordination cost B
    assert A / (2 * B * factor) * factor == A / (2 * B)  # scales as 1/B
    assert isclose(((X / (B * factor)) ** 0.5) * factor ** 0.5, 40)  # scales as 1/sqrt(B)
print("3a. net gain: m = A/(2B) ~ B^-1; fixed budget: m = sqrt(X/B) ~ B^-1/2")

# 3(b). Toy normalisation.
for k in (2, 3, 4):
    x = 2 ** 120
    m = 2 ** (120 // k)  # x^(1/k), exact
    raw = x / m + m ** (k - 1)  # both terms equal x^(1-1/k)
    assert isclose(log(raw / 2) / log(x), 1 - 1 / k, rel_tol=1e-12)
    assert isclose(log(raw / x / 2) / log(x), -1 / k, rel_tol=1e-12)
    assert (1 / k == 1 - 1 / k) == (k == 2)
print("3b. raw error x^(1-1/k), normalised x^(-1/k); exponents coincide only for k = 2")

# 3(c). Davenport-Heilbronn coefficients.
chi = {1: 1, 2: 1j, 4: -1, 3: -1j, 0: 0}  # character mod 5 with chi(2) = i
kappa = 0.284  # any real kappa != 0 shows it; the usual value is about 0.2840
a = lambda n: chi[n % 5].real + kappa * chi[n % 5].imag
assert isclose(a(2), kappa) and isclose(a(3), -kappa) and a(6) == 1
assert not isclose(a(2) * a(3), a(6))
print("3c. Davenport-Heilbronn: a(2)a(3) = -kappa^2 != 1 = a(6)")
print("all checks passed")
