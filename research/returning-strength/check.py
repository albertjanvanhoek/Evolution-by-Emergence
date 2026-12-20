#!/usr/bin/env python3
"""Independent finite checks for D95, Python 3.10+ and the standard library.

The direct simulation uses (active mask, AB, AC, BC). Time and phase in
the tests are observer variables. The tick receives neither one.
"""
import sys
from argparse import ArgumentParser
from collections import Counter
from itertools import product

A, B, C = 1, 2, 4
AB, AC, BC, ABC = 3, 5, 6, 7
BLANK = (0, 0, 0, 0)
INPUT1 = [BC, BC, A, A, 0, AC, 0, 0, 0]
INPUT2 = [0, 0, 0, 0, AC, BC, C, 0, 0]


def tick(state, pulse=0, *, gain=1, window=2, veto=True, cap=None, fade=1):
    active, ab, ac, bc = state
    inputs = ((A, ab if active & B else 0, ac if active & C else 0),
              (B, ab if active & A else 0, bc if active & C else 0),
              (C, ac if active & A else 0, bc if active & B else 0))
    result = pulse
    for target, p, q in inputs:
        if p + q == 0 or (veto and p and q):
            continue
        if active & target or window is None or p + q <= window:
            result |= target

    def change(w, pair):
        new = w + gain if (active & pair) == pair else max(0, w - fade)
        return new if cap is None else min(cap, new)

    return result, change(ab, AB), change(ac, AC), change(bc, BC)


def prepare(pulses, gain=1):
    s = BLANK
    for u in pulses:
        s = tick(s, u, gain=gain)
    return s


def rotate(state, times=1):
    """Relabel A to B, B to C and C to A."""
    x, a, b, c = state
    for _ in range(times % 3):
        x, a, b, c = ((x << 1) & ABC) | (x >> 2), b, c, a
    return x, a, b, c


def canonical(s):
    """Return active weight and both dormant weights in cyclic order."""
    return rotate(s, {AB: 0, BC: 2, AC: 1}[s[0]])[1:]


def classify(s):
    # Only exit on a certificate. A timeout is a failed check.
    for t in range(32):
        if not s[0]:
            return 'silent'
        if s[0] in (AB, AC, BC):
            live, left, right = canonical(s)
            if live and not left and not right:
                return 'fixed pair'
            if live == 1 and min(left, right) == 2 and max(left, right) >= 4:
                return 'forward' if left > right else 'reverse'
        s = tick(s)
    raise AssertionError(('unclassified', s))


def ensemble():
    # Aggregate only identical complete states, preserving multiplicities.
    dist = Counter({BLANK: 1})
    for n in range(1, 11):
        new = Counter()
        for state, mult in dist.items():
            for u in range(8):
                new[tick(state, u)] += mult
        dist = new
        counts = Counter()
        for s, weight in dist.items():
            counts[classify(s)] += weight
        assert sum(counts.values()) == 8**n
        assert counts['forward'] == counts['reverse']
        if n <= 4:
            assert counts['forward'] == 0
        if n == 5:
            direct = Counter(classify(prepare(seq)) for seq in product(range(8), repeat=5))
            assert direct == counts == Counter({'silent': 20525, 'fixed pair': 12027,
                                                'forward': 108, 'reverse': 108})
        if n == 10:
            assert counts == Counter({'silent': 469332691, 'fixed pair': 511258149,
                                      'forward': 46575492, 'reverse': 46575492})
        print(n, 'pulses,', len(dist), 'states,', dict(counts))


def handovers():
    cases = 0
    for gain, window, extra, phase in product(range(1, 6), range(2, 10), range(15), range(3)):
        m = gain + 2*window - 1 + extra
        stay = m - window + 2
        s = rotate((AB, gain, m, gain + window - 1), phase)
        for t in range(stay - 1):
            assert s == rotate((AB, gain*(t+1), m-t, max(0, gain+window-1-t)), phase)
            s = tick(s, gain=gain, window=window)
        assert s == rotate((ABC, gain*stay, window-1, 0), phase)
        s = tick(s, gain=gain, window=window)
        assert s == rotate((AB, gain, gain*(stay+1), gain+window-1), phase+1)
        cases += 1
    print(cases, 'parameter and phase checks passed')


def controls():
    start = prepare(INPUT1)
    assert start == (AB, 1, 4, 2)
    assert prepare(INPUT2, 2) == (AB, 2, 5, 3)
    # Start all controls from the very same full state.
    for changes, pair in [({'veto': False}, ABC), ({'window': None}, BC),
                          ({'window': 1}, AB), ({'fade': 0}, AB),
                          ({'window': None, 'veto': False}, ABC)]:
        s = start
        for t in range(128):
            s = tick(s, **changes)
            if t >= 32:
                assert s[0] == pair
    for cap in range(4, 65):
        s = start
        for m in range(4, cap+1):
            assert s == rotate((AB, 1, m, 2), m-4)
            for _ in range(m):
                s = tick(s, cap=cap)
        anchor = s
        for i in range(1, 3*cap+1):
            s = tick(s, cap=cap)
            assert (anchor == s) == (i == 3*cap)
    # Unit gain with window 3 preserves the old weight for m >= 6.
    for m in range(6, 65):
        s = anchor = (AB, 1, m, 3)
        for _ in range(3*(m-1)):
            s = tick(s, window=3)
        assert s == anchor
    print('Five controls, 61 hard caps and 59 closed turns passed')


def events():
    u, v = prepare(INPUT1), prepare(INPUT2, 2)
    a, b = [0], [0]
    horizon = 60000
    for t in range(1, horizon+1):
        for s, stream in ((u, a), (v, b)):
            if s[0] == ABC:
                stream.append(t)
        u, v = tick(u), tick(v, gain=2)
    assert all(t == n*(n+7)//2 for n, t in enumerate(a))
    assert all(t == 7*(2**n-1)-2*n for n, t in enumerate(b))
    assert len(a)*(len(a)+7)//2 > horizon
    assert 7*(2**len(b)-1)-2*len(b) > horizon
    gaps = [sum(x < t < y for t in a) for x, y in zip(b, b[1:])]
    print('First starts after origin', a[1:11])
    print('Second starts after origin', b[1:11])
    print('First events strictly between consecutive second events', gaps)
    print('Ties through step', horizon, sorted(set(a) & set(b)))


def compare_lean(lines):
    """Compare every emitted active set and all three labelled weights."""
    count = 0
    for i, seq in enumerate(product(range(8), repeat=5)):
        r = initial = prepare(seq)
        for _ in range(12):
            r = tick(r)
        actual = tuple(map(int, next(lines).split(',')))
        assert actual == (i, *initial, *r), (seq, actual, initial, r)
        count += 2
    for gain, pulses in [(1, INPUT1), (2, INPUT2)]:
        r = prepare(pulses, gain)
        for t in range(60001):
            actual = tuple(map(int, next(lines).split(',')))
            assert actual == (gain, t, *r), (gain, t, actual, r)
            r = tick(r, gain=gain)
            count += 1
    assert next(lines, None) is None
    print(count, 'Lean and Python state comparisons passed')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O. These checks require assertions.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--compare-lean', action='store_true',
                        help='compare rows from ReplayHandover.lean read on stdin')
    if parser.parse_args().compare_lean:
        compare_lean(iter(sys.stdin))
    else:
        handovers()
        controls()
        events()
        ensemble()
