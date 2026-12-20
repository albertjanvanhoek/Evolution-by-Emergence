"""Reproduce the two small examples and check the December statement archive.
Run with no arguments for the examples alone or pass statements_only.tar.gz.
The tar file is read in memory and never extracted to disk.
"""
import hashlib
import re
import sys
import tarfile
from pathlib import Path
from math import gcd, prod
from itertools import combinations
from fractions import Fraction
if len(sys.argv) > 1:
    src = Path(sys.argv[1])
    h = hashlib.sha256(src.read_bytes()).hexdigest()
    assert h == '8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796'
    with tarfile.open(src) as f:
        files = {x.name: f.extractfile(x).read().decode() for x in f if x.isfile() and x.name.endswith('.lean')}
        assert len(files) == 41
        for content in files.values():
            assert re.findall('^theorem .*$', content, re.M) == ['theorem statement : Statement := sorry']
            assert len(re.findall('\\bsorry\\b', content)) == 1
    print(len(files), 'Lean files with one proof placeholder each,', sum((len(t.splitlines()) for t in files.values())), 'lines')


def rad(n):
    r, p = (1, 2)
    while p * p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0:
                n //= p
        p += 1
    return r * n

pairs = list(combinations(range(5), 2))
D = prod((j - i for i, j in pairs))
assert D == 288 and D % 9 == 0 and (D % 27 != 0)
assert all((x % 3 == x ** 3 % 3 for x in range(5)))
print('Determinant', D, 'gaps divisible by 3', [(i, j) for i, j in pairs if (j - i) % 3 == 0])
for a, b, c in [
    (1, 80, 81),
    (2, 109 * 3 ** 10, 23 ** 5),
]:
    assert a + b == c and gcd(a, b) == 1
    r = rad(a * b * c)
    # Compare c with the radical raised to 6/5 using integer arithmetic.
    assert c ** 5 > r ** 6
    print((a, b, c), 'radical', r, 'ratio', c / r ** 1.2, 'interval index', (c.bit_length() - 1).bit_length() - 1)
eps = Fraction(1, 5)
assert 1 / (4 + 1) == float(eps) and 12 * 4 + 90 == 138
assert 10 ** 15 * (1 + 1 / eps) == 6 * 10 ** 15 and 64000 / (eps / (1 + 2 * eps)) == 448000
print('Top input, paper', int(10 ** 15 * (1 + 1 / eps)), 'top input, announced abc', 12 * 4 + 90, 'Witt exponent, Lean', int(64000 / (eps / (1 + 2 * eps))))
