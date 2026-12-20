#!/usr/bin/env python3
"""Three nodes in the Evolution by Emergence model. Python 3.10+, standard library.

Run 'python3 ebe_vortex.py' for all finite tests.
Run 'python3 ebe_vortex.py --trace 9 1 5 --steps 26' for the drifting example.
Arguments to --trace are gain, fade and threshold. Add --reverse for the mirror.

The step() function follows the synchronous, nonnegative rule in #188 at
https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L74-L105
It reads the old activity and old directed weights for both updates.
The tests compare an uncapped matrix, a second three-weight implementation,
and analytic return formulas. They are model checks, not empirical observations.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from typing import NamedTuple

A, B, C = 1, 2, 4
AB, AC, BC, ABC = 3, 5, 6, 7
NODES = (0, 1, 2)
ZERO = ((0, 0, 0),) * 3
WORD = (AC, B, A, BC, A, C, AB, C, B)
CASES = ('silent', 'rotation', 'drift then all', 'directly to all')


class Rule(NamedTuple):
    g: int
    f: int
    h: int


def name(x):
    return ''.join(v for i, v in enumerate('ABC') if x & (1 << i)) or '-'


def step(state, rule, pulse=0, keep=ABC):
    """pulse supplies threshold input to selected nodes. keep removes nodes permanently."""
    x, w = state
    g, f, h = rule
    on = [bool(x & keep & (1 << i)) for i in NODES]
    y = 0
    for j in NODES:
        drive = (h if pulse & (1 << j) else 0) + sum(w[i][j] for i in NODES if on[i])
        if drive >= h and keep & (1 << j):
            y |= 1 << j
    new = tuple(tuple(
        0 if i == j or not (keep & (1 << i) and keep & (1 << j))
        else w[i][j] + g if on[i] and on[j] else max(0, w[i][j] - f)
        for j in NODES) for i in NODES)
    return y, new


def pack(state):
    x, w = state
    assert all(w[i][i] == 0 for i in NODES)
    assert all(w[i][j] == w[j][i] for i in NODES for j in NODES)
    return x, w[0][1], w[0][2], w[1][2]


def matrix(z):
    x, a, b, c = z
    return x, ((0, a, b), (a, 0, c), (b, c, 0))


def tri(z, rule, pulse=0, clip=False):
    """Second evaluation using three symmetric weights and Boolean expressions."""
    x, a, b, c = z
    g, f, h = rule
    y = pulse
    if (a if x & B else 0) + (b if x & C else 0) >= h:
        y |= A
    if (a if x & A else 0) + (c if x & C else 0) >= h:
        y |= B
    if (b if x & A else 0) + (c if x & B else 0) >= h:
        y |= C

    def change(w, pair):
        v = w + g if x & pair == pair else max(0, w - f)
        return min(v, h + g - 1) if clip else v
    return y, change(a, AB), change(b, AC), change(c, BC)


def seed(rule, history=(AB, 0, 0, AC)):
    s = (0, ZERO)
    for u in history:
        new = step(s, rule, u)
        assert pack(new) == tri(pack(s), rule, u)
        s = new
    return s


def trace(rule, last, history=(AB, 0, 0, AC)):
    s = seed(rule, history)
    z = pack(s)
    compact = z
    rows = []
    for t in range(last + 1):
        assert z == pack(s), (rule, t, z, s)
        assert compact == (z[0], *(min(v, rule.h + rule.g - 1) for v in z[1:]))
        rows.append(z)
        s, z, compact = step(s, rule), tri(z, rule), tri(compact, rule, clip=True)
    return rows


def predict(rule):
    g, f, h = rule
    if g < h + 4*f:
        return CASES[0], None
    if g >= h + 6*f:
        return CASES[3], 6
    if g <= 8*f:
        return CASES[1], None
    d = g - 8*f
    return CASES[2], 6 + 9*((h + 6*f - g + d - 1)//d)


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def winding(rows):
    """Integer winding of the linear interpolation about a=b=c, via a ray crossing."""
    pts = [(a-c, b-c) for _, a, b, c in rows]
    assert pts[0] == pts[-1]
    result = 0
    for p, q in zip(pts, pts[1:]):
        area = det(p, q)
        assert area or p[0]*q[0] + p[1]*q[1] > 0, 'touches axis'
        if p[1] <= 0 < q[1] and area > 0:
            result += 1
        if q[1] <= 0 < p[1] and area < 0:
            result -= 1
    return result


def check_formula(r):
    g, f, h = r
    kind, full = predict(r)
    last = 13 if full is None else full + 3
    if kind == CASES[0]:
        last = max(last, 1 + (g+f-1)//f)  # all weight may outlast activity
    rows = trace(r, last)
    assert rows[0] == (AC, max(0, g-2*f), 0, 0)
    if kind == CASES[0]:
        assert rows[6][0] == 0 and rows[-1] == (0, 0, 0, 0)
        assert not any(z[0] == ABC for z in rows)
    elif kind == CASES[1]:
        assert rows[3] == (BC, max(0, g-5*f), g-2*f, 0)
        assert all(z[0] == WORD[t % 9] for t, z in enumerate(rows))
        assert rows[3] == rows[12] and len(set(rows[3:12])) == 9
        assert winding(rows[3:13]) == 1
    else:
        assert next(t for t, z in enumerate(rows) if z[0] == ABC) == full
        assert all(rows[t][0] == WORD[t % 9] for t in range(full-1))
        assert rows[full - 1][0] == BC
        assert all(z[0] == ABC for z in rows[full:])
        assert min(rows[full][2:]) >= h
        if kind == CASES[2]:
            d = g - 8*f
            for k, t in enumerate(range(3, full, 9)):
                q = g + k*d
                assert rows[t] == (BC, q-5*f, q-2*f, k*d)
                assert rows[t+1] == (A, q-6*f, q-3*f, q)
                if t + 9 < full:
                    assert winding(rows[t:t+10]) == 1
                    for j in range(3):
                        assert tuple(v+d for v in rows[t+j][1:]) == rows[t+j+9][1:]
            for t in range(3, full - 9):
                assert tuple(v+d for v in rows[t][1:]) == rows[t+9][1:]
    return kind


def cycle(z, rule):
    seen = {}
    path = []
    while z not in seen:
        seen[z] = len(path)
        path.append(z)
        z = tri(z, rule, clip=True)
    return path[seen[z]:]


def enumerate_inputs(r):
    """All four-step input histories. Verify eventual class with uncapped dynamics, too."""
    ct = Counter()
    for history in product(range(8), repeat=4):
        s = seed(r, history)
        capped = pack(s)
        cyc = cycle(capped, r)
        for _ in range(32):
            assert pack(s)[0] == capped[0]
            s, capped = step(s, r), tri(capped, r, clip=True)
        assert capped in cyc
        if len(cyc) == 1:
            label = {0:'silent', 2:'pair', 3:'all'}[cyc[0][0].bit_count()]
            assert pack(s)[0] == cyc[0][0]
            assert step(s, r)[0] == cyc[0][0]
        else:
            assert len(cyc) == 9
            assert pack(s) in cyc
            label = 'positive' if winding(cyc + cyc[:1]) == 1 else 'negative'
            assert winding(cyc + cyc[:1]) in (-1, 1)
            cp = s
            for _ in range(9):
                cp = step(cp, r)
            assert cp == s
        ct[label] += 1
    return ct


def witnesses():
    r = Rule(5, 1, 1)
    left = trace(r, 9)
    right = trace(r, 9, (AB, 0, 0, BC))
    assert left[0] == left[-1] and right[0] == right[-1]
    assert set(left).isdisjoint(right)
    assert (winding(left), winding(right)) == (1, -1)
    assert all(min(z[i] for z in left) == 0 for i in (1, 2, 3))
    assert all(any(not z[0] & bit for z in left) for bit in (A, B, C))
    for z in left[:-1]:
        for keep in (AB, AC, BC):
            cp = matrix(z)
            for _ in range(8):
                cp = step(cp, r, keep=keep)
            assert cp == (0, ZERO)
    assert step((AC, ZERO), r)[0] == 0
    frozen = Rule(0, 0, 1)
    s = matrix(left[0])
    for x in [B, A, B, A]:
        s = step(s, frozen)
        assert s[0] == x

    r = Rule(9, 1, 5)
    z = trace(r, 26)
    assert [z[t] for t in (4,13,22)] == [(A,3,6,9), (A,4,7,10), (A,5,8,11)]
    assert next(t for t, row in enumerate(z) if min(row[1:]) >= r.h) == 22
    assert all(step((x, matrix(z[22])[1]), r)[0] == ABC ^ x for x in (A, B, C))
    assert [min(z[t][1:]) >= r.h for t in range(22,26)] == [True, False, False, True]
    for w, expected, arrival in [((5,8,11), BC, 2), ((4,8,11), C, 5), ((4,7,10), C, 11)]:
        cp = matrix((A, *w))
        assert step(cp, r)[0] == expected
        for t in range(1,arrival+1):
            cp = step(cp, r)
            assert (cp[0] == ABC) == (t == arrival)
    for m in (1,2,3,10,37,100):
        steady = trace(Rule(8*m,m,4*m),18*m-3)
        slow = trace(Rule(8*m+1,m,4*m),18*m-3)
        assert next(t for t, (u,v) in enumerate(zip(steady,slow)) if u[0] != v[0]) == 18*m-4
        assert slow[-1][0] == ABC


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--trace', type=int, nargs=3, metavar=('GAIN','FADE','THRESHOLD'))
    parser.add_argument('--steps', type=int, default=27)
    parser.add_argument('--reverse', action='store_true')
    args = parser.parse_args()
    if args.trace:
        if min(args.trace) < 1 or args.steps < 0:
            parser.error('Use positive integers and nonnegative steps.')
        r = Rule(*args.trace)
        print(r, predict(r), '(outcome, first ABC step)')
        print('step  active     AB     AC     BC   all singletons can trigger both others')
        for t, (x, a, b, c) in enumerate(trace(r, args.steps, (AB,0,0,BC if args.reverse else AC))):
            print(f'{t:4d}  {name(x):>6s}  {a:5d}  {b:5d}  {c:5d}   {min(a,b,c) >= r.h}')
        return
    witnesses()
    print('Witnesses, both directions, 27 node removals, controls and long transients passed.')
    hist = enumerate_inputs(Rule(5,1,1))
    print('All four-pulse schedules (empty inputs allowed):', dict(hist))
    assert hist == Counter(silent=965, pair=348, all=2567, positive=108, negative=108)
    counts = Counter(check_formula(Rule(*args)) for args in
                     product(range(1,145), range(1,13), range(1,33)))
    print('Checked',sum(counts.values()),'positive integer (gain,fade,threshold) triples:',dict(counts))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run Python without -O so assertions are active.')
    main()
