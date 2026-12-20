"""Check the prime-ring quality for ring sizes 2 to 50 (D97). Not a proof; the Lean module checks sizes 6, 7 and 8."""
def reaches_all(n, k):
    return {(k * t) % n for t in range(n)} == set(range(n))
def every_rhythm_reaches_all(n):
    return all(reaches_all(n, k) for k in range(1, n))
primes = [n for n in range(2, 51) if all(n % d for d in range(2, n))]
found = [n for n in range(2, 51) if every_rhythm_reaches_all(n)]
print("sizes where every rhythm reaches every node:", found)
print("equal to the primes up to 50:", found == primes)
