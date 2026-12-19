"""Two clocks: can a rotating triangle be restarted by a partner? (D99)

Reproduces every count in README.md and writes results.json.

    python3 two_clocks.py            run everything, print, write results.json
    python3 two_clocks.py --check    run everything, fail if anything differs from results.json
    python3 two_clocks.py --rows     only check the claims of TwoClocks.lean (under a second)

The model is #188's rule on three nodes (gain 5, fade 1, threshold 1) and the
nine-step rotation of #191 (D93). Two changes are studied:

* the rest rule: a node that is active now cannot be active at the next step;
* two triangles joined by fixed one-way links of strength s between single nodes.

The links between triangles do not change with use. Everything else follows #188.
Standard library only.
"""
import collections
import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E = [(0, 1), (0, 2), (1, 2)]          # links AB, AC, BC of one triangle


def tri_step(x, W, g=5, f=1, h=1):
    """#188 on three nodes, no rest rule, no input."""
    nx = tuple(1 if sum(W[E.index(tuple(sorted((k, j))))] * x[j] for j in range(3) if j != k) >= h else 0
               for k in range(3))
    nW = tuple(W[i] + g if x[a] and x[b] else max(0, W[i] - f) for i, (a, b) in enumerate(E))
    return nx, nW


def d93_orbit():
    x, W = (1, 0, 1), (3, 0, 0)
    orb = []
    for _ in range(9):
        orb.append((x, W))
        x, W = tri_step(x, W)
    assert (x, W) == orb[0]
    return orb


ORB = d93_orbit()


def mirror(x, W):
    """Swap A and B: AB stays, AC and BC swap."""
    return (x[1], x[0], x[2]), (W[0], W[2], W[1])


# ---------------------------------------------------------------- 1. one triangle: does it repair itself?

def closure():
    orbitset = set(ORB)
    mirrorset = {mirror(*s) for s in ORB}

    def fate(x, W, T=500):
        for t in range(T):
            if (x, W) in orbitset:
                return 'same rotation'
            if (x, W) in mirrorset:
                return 'reversed rotation'
            if sum(x) == 0:
                return 'silent'
            if sum(x) == 3 and min(W) >= 1:
                return 'all on'
            x, W = tri_step(x, W)
        return 'other'

    res = collections.defaultdict(collections.Counter)
    for (x, W) in ORB:
        for i in range(3):
            if W[i] > 0:
                W2 = list(W); W2[i] = 0
                res['erase a link (nonzero)'][fate(x, tuple(W2))] += 1
            for dlt in range(1, 6):
                if W[i] - dlt >= 0:
                    W2 = list(W); W2[i] -= dlt
                    res['weaken a link'][fate(x, tuple(W2))] += 1
                W2 = list(W); W2[i] += dlt
                res['strengthen a link'][fate(x, tuple(W2))] += 1
        for k in range(3):
            x2 = list(x); x2[k] = 1 - x2[k]
            res['silence an active node' if x[k] else 'switch on a quiet node'][fate(tuple(x2), W)] += 1
    basin = collections.Counter()
    for xs in itertools.product((0, 1), repeat=3):
        for Ws in itertools.product(range(9), repeat=3):
            basin[fate(xs, Ws)] += 1
    return {'damage': {k: dict(sorted(v.items())) for k, v in sorted(res.items())},
            'all 5832 states: any activity, weights 0..8': dict(sorted(basin.items()))}


# ---------------------------------------------------------------- 2. the rest rule across parameters

def rest_scan():
    def mk(g, f, h, refr):
        def step(s):
            xp, x, W = s
            nx = []
            for k in range(3):
                d = sum(W[E.index(tuple(sorted((k, j))))] * x[j] for j in range(3) if j != k)
                nx.append(1 if (d >= h and not (refr and x[k])) else 0)
            nW = tuple(W[i] + g if x[a] and x[b] else max(0, W[i] - f) for i, (a, b) in enumerate(E))
            return (x, tuple(nx), nW)
        return step

    def run_to_cycle(step, s, T=300):
        seen = {}
        for t in range(T):
            if s in seen:
                c = []; u = s
                for _ in range(t - seen[s]):
                    c.append(u); u = step(u)
                return c
            seen[s] = t
            if max(s[2]) > 200:
                return None
            s = step(s)
        return None

    def is_renewal(c):
        if not c or all(sum(u[1]) == 0 for u in c):
            return False
        return (all(any(u[1][k] == 0 for u in c) for k in range(3))
                and all(any(u[2][i] == 0 for u in c) for i in range(3)))

    random.seed(0)
    rows = []
    for g in range(1, 13):
        for f in range(1, 5):
            for h in range(1, 7):
                for refr in (False, True):
                    step = mk(g, f, h, refr)
                    hits = 0; cycles = {}
                    for _ in range(600):
                        x = tuple(random.randint(0, 1) for _ in range(3))
                        xp = tuple(random.randint(0, 1) for _ in range(3)) if refr else (0, 0, 0)
                        W = tuple(random.randint(0, g + h) for _ in range(3))
                        c = run_to_cycle(step, (xp, x, W))
                        if c and is_renewal(c):
                            hits += 1; cycles[frozenset(c)] = c
                    if not cycles:
                        continue
                    ok = tot = 0
                    for c in cycles.values():
                        for (xp, x, W) in c:
                            perts = []
                            for i in range(3):
                                for d in (-3, -2, -1, 1, 2, 3):
                                    if W[i] + d >= 0:
                                        Wn = list(W); Wn[i] += d; perts.append((xp, x, tuple(Wn)))
                                if W[i] > 0:
                                    Wn = list(W); Wn[i] = 0; perts.append((xp, x, tuple(Wn)))
                            for k in range(3):
                                xn = list(x); xn[k] = 1 - xn[k]; perts.append((xp, tuple(xn), W))
                            for p in perts:
                                tot += 1
                                cc = run_to_cycle(step, p)
                                if cc and is_renewal(cc):
                                    ok += 1
                    rows.append(dict(g=g, f=f, h=h, rest=refr, basin=round(hits / 600, 4),
                                     periods=sorted({len(c) for c in cycles.values()}), robust=round(ok / tot, 3)))
    out = {}
    for refr in (False, True):
        rs = [r for r in rows if r['rest'] == refr]
        out['rest on' if refr else 'rest off'] = dict(
            points_with_a_rotation=len(rs),
            best_basin=max(r['basin'] for r in rs),
            best_robustness=max(r['robust'] for r in rs),
            periods=sorted({p for r in rs for p in r['periods']}),
            at_5_1_1=[dict(basin=r['basin'], robust=r['robust'], periods=r['periods'])
                      for r in rs if (r['g'], r['f'], r['h']) == (5, 1, 1)])
    out['points tried'] = 12 * 4 * 6
    out['random starts per point'] = 600
    return out


# ---------------------------------------------------------------- 3. two triangles that inhibit each other

T1, T2 = (0, 1, 2), (3, 4, 5)
P6 = list(itertools.combinations(range(6), 2))
PI = {p: i for i, p in enumerate(P6)}
CROSS = [i for i, (a, b) in enumerate(P6) if (a < 3) != (b < 3)]


def combine6(a, b, quiet_b=False):
    (xa, Wa), (xb, Wb) = a, b
    Wt = [0] * 15
    for (i, j), w in zip(E, Wa):
        Wt[PI[(i, j)]] = w
    for (i, j), w in zip(E, Wb):
        Wt[PI[(i + 3, j + 3)]] = w
    return xa + ((0, 0, 0) if quiet_b else xb), tuple(Wt)


def tri_ok(cyc, tri, xi, wi):
    idx = [PI[p] for p in itertools.combinations(tri, 2)]
    return (any(any(u[xi][k] for k in tri) for u in cyc)
            and all(any(u[xi][k] == 0 for u in cyc) for k in tri)
            and all(any(u[wi][i] == 0 for u in cyc) for i in idx))


def inhibition():
    """Every link may form between the triangles (all 15 pairs follow #188, or a timing
    rule for links between triangles); each active node of the other triangle subtracts c."""
    def mk(c, refr, gc=None, m=1, g=5, f=1, h=1):
        def step(s):
            tt, xp, x, W = s
            nx = []
            for k in range(6):
                d = sum(W[PI[(min(k, j), max(k, j))]] * x[j] for j in range(6) if j != k)
                d -= c * sum(x[j] for j in (T2 if k < 3 else T1))
                nx.append(1 if (d >= h and not (refr and x[k])) else 0)
            fade = f if tt % m == 0 else 0
            nW = []
            for i, (a, b) in enumerate(P6):
                if gc is not None and i in CROSS:          # timing rule: one fired just before the other
                    grow = (xp[a] and x[b]) or (xp[b] and x[a]); gi = gc
                else:
                    grow = x[a] and x[b]; gi = g
                nW.append(W[i] + gi if grow else max(0, W[i] - fade))
            return ((tt + 1) % m, x, tuple(nx), tuple(nW))
        return step

    def outcome(step, s, T=3000):
        seen = {}
        for t in range(T):
            if s in seen:
                cyc = []; u = s
                for _ in range(t - seen[s]):
                    cyc.append(u); u = step(u)
                r = (tri_ok(cyc, T1, 2, 3), tri_ok(cyc, T2, 2, 3))
                if all(r):
                    return 'both renew'
                if any(r):
                    return 'one renews'
                if all(sum(u[2]) == 0 for u in cyc):
                    return 'silent'
                return 'other'
            seen[s] = t
            if max(s[3]) > 300:
                return 'runaway'
            s = step(s)
        return 'undecided'

    def starts(quiet_b=False, mirrors=(False,)):
        for off in range(9):
            for mir in mirrors:
                b = mirror(*ORB[off]) if mir else ORB[off]
                x, W = combine6(ORB[0], b, quiet_b)
                yield (0, (0,) * 6, x, W)

    out = {}
    co = {}
    for c in (0, 1, 2, 4, 8, 16):
        for refr in (False, True):
            cnt = collections.Counter(outcome(mk(c, refr), s) for s in starts(mirrors=(False, True)))
            co[f"inhibition {c}, rest {'on' if refr else 'off'}"] = dict(sorted(cnt.items()))
    out['links between triangles follow #188 (18 starts each)'] = co
    tot = collections.Counter()
    for c in (1, 2, 3, 5):
        for gc in (1, 2, 3, 5):
            for refr in (False, True):
                for qb in (False, True):
                    for s in starts(qb):
                        tot[outcome(mk(c, refr, gc), s)] += 1
    out['links between triangles grow when one fires just after the other (576 runs)'] = dict(sorted(tot.items()))
    slow = {}
    for m in (1, 2, 4, 8, 16):
        cnt = collections.Counter()
        for c in (1, 2, 3, 5):
            for gc in (0, 1, 3):
                for refr in (False, True):
                    for qb in (False, True):
                        for s in starts(qb):
                            cnt[outcome(mk(c, refr, gc, m), s)] += 1
        slow[f"fade every {m} steps"] = dict(sorted(cnt.items()))
    out['slower forgetting, with the timing rule (432 runs each)'] = slow
    return out


# ---------------------------------------------------------------- 4. two clocks joined by fixed one-way links

def clock_step(perm12, perm21, s, refr, g=5, f=1, h=1):
    """Triangle 1 = nodes 0-2, triangle 2 = nodes 3-5. Links within a triangle follow #188.
    Node i of triangle 1 sends s to node perm12[i] of triangle 2, and node i of triangle 2
    sends s to node perm21[i] of triangle 1. These links are fixed."""
    def step(st):
        x, W = st
        nx = []
        for k in range(6):
            t = 0 if k < 3 else 1; kk = k % 3; base = 3 * t
            d = sum(W[3 * t + E.index(tuple(sorted((kk, j))))] * x[base + j] for j in range(3) if j != kk)
            if t == 1:
                d += s * sum(x[i] for i in range(3) if perm12[i] == kk)
            else:
                d += s * sum(x[3 + i] for i in range(3) if perm21[i] == kk)
            nx.append(1 if (d >= h and not (refr and x[k])) else 0)
        nW = []
        for t in (0, 1):
            for (a, b) in E:
                i, j = 3 * t + a, 3 * t + b
                w = W[3 * t + E.index((a, b))]
                nW.append(w + g if x[i] and x[j] else max(0, w - f))
        return (tuple(nx), tuple(nW))
    return step


def renews(cyc, t):
    nodes = range(3 * t, 3 * t + 3)
    return (any(any(u[0][k] for k in nodes) for u in cyc)
            and all(any(u[0][k] == 0 for u in cyc) for k in nodes)
            and all(any(u[1][i] == 0 for u in cyc) for i in nodes))


def settle(step, st, T=1000):
    """Run to a cycle. Returns ('cycle', cycle states, steps before it) or ('locked',) or ('undecided',)."""
    seen = {}
    trace = []
    for t in range(T):
        if st in seen:
            return ('cycle', trace[seen[st]:], seen[st])
        seen[st] = t
        trace.append(st)
        if max(st[1]) > 400:
            return ('locked',)
        st = step(st)
    return ('undecided',)


def coupling_start(off, mir):
    x2, W2 = ORB[off]
    if mir:
        x2, W2 = mirror(x2, W2)
    return (ORB[0][0] + x2, ORB[0][1] + W2)


def two_clocks():
    perms = list(itertools.permutations(range(3)))
    found = []
    for refr in (False, True):
        for s in (1, 2, 3):
            for p12 in perms:
                for p21 in perms:
                    for off in range(9):
                        for mir in (False, True):
                            r = settle(clock_step(p12, p21, s, refr), coupling_start(off, mir))
                            if r[0] == 'cycle' and renews(r[1], 0) and renews(r[1], 1):
                                found.append(dict(rest=refr, s=s, p12=p12, p21=p21, off=off, mirror=mir,
                                                  period=len(r[1])))
    tried = 2 * 3 * 6 * 6 * 9 * 2
    damages = ['weaken a link by 1', 'erase a link', 'silence the triangle', 'silence it and erase all its links']
    summary = collections.Counter(); per = []
    for fd in found:
        step = clock_step(fd['p12'], fd['p21'], fd['s'], fd['rest'])
        cyc = settle(step, coupling_start(fd['off'], fd['mirror']))[1]
        c = collections.Counter()
        for (x, W) in cyc:
            for tgt in (0, 1):
                base = 3 * tgt
                tests = []
                for i in range(3):
                    if W[base + i] > 0:
                        Wn = list(W); Wn[base + i] -= 1; tests.append((damages[0], (x, tuple(Wn))))
                        Wn = list(W); Wn[base + i] = 0; tests.append((damages[1], (x, tuple(Wn))))
                xn = list(x)
                for k in range(base, base + 3):
                    xn[k] = 0
                tests.append((damages[2], (tuple(xn), W)))
                Wn = list(W)
                for i in range(base, base + 3):
                    Wn[i] = 0
                tests.append((damages[3], (tuple(xn), tuple(Wn))))
                for name, s0 in tests:
                    r = settle(step, s0)
                    if r[0] == 'cycle' and renews(r[1], 0) and renews(r[1], 1):
                        res = 'both rotate again'
                    elif r[0] == 'locked':
                        res = 'locked on'
                    elif r[0] == 'cycle' and renews(r[1], 1 - tgt):
                        res = 'damaged one lost'
                    elif r[0] == 'cycle':
                        res = 'both lost'
                    else:
                        res = 'undecided'
                    c[(name, res)] += 1
        per.append(c); summary.update(c)
    table = {}
    for name in damages:
        row = {k[1]: v for k, v in summary.items() if k[0] == name}
        table[name] = dict(sorted(row.items())) | {'tests': sum(row.values())}
    def share(c, names):
        tot = sum(v for k, v in c.items() if k[0] in names)
        ok = sum(v for k, v in c.items() if k[0] in names and k[1] == 'both rotate again')
        return ok / tot
    rates = sorted((round(share(c, damages), 4), round(share(c, damages[2:]), 4), i) for i, c in enumerate(per))
    total_death_always = [i for i, c in enumerate(per)
                          if all(k[1] == 'both rotate again' for k in c if k[0] == damages[3])]
    best = [dict(found[i], recovery=r, revival_after_silencing=rv) for r, rv, i in rates[::-1][:3]]
    for b in best:
        b['p12'] = list(b['p12']); b['p21'] = list(b['p21'])
    return {'couplings tried': tried,
            'couplings in which both keep rotating': len(found),
            'of which without the rest rule': sum(1 for fd in found if not fd['rest']),
            'link strengths among them': sorted({fd['s'] for fd in found}),
            'periods among them': sorted({fd['period'] for fd in found}),
            'damage to one triangle, at every phase of the joint cycle': table,
            'couplings that recover from every damage': sum(1 for c in per if all(k[1] == 'both rotate again' for k in c)),
            'couplings that revive a triangle after total death at every phase, on both sides': len(total_death_always),
            'recovery share per coupling: best, median': [rates[-1][0], sorted(r[0] for r in rates)[len(rates) // 2]],
            'best couplings': best}


# ---------------------------------------------------------------- 5. the claims checked in TwoClocks.lean

# The coupling checked in Lean: rest rule on, strength 3,
# triangle 1 nodes A,B,C feed triangle 2 nodes C,B,A; triangle 2 nodes A,B,C feed triangle 1 nodes A,C,B.
LEAN = dict(p12=(2, 1, 0), p21=(0, 2, 1), s=3, rest=True)
REVIVE_BY = 6


def together(o, i):
    """Triangle 1 at phase i of the D93 orbit, triangle 2 at the mirror image of phase i + o."""
    a = ORB[i % 9]
    b = mirror(*ORB[(i + o) % 9])
    return (a[0] + b[0], a[1] + b[1])


def lean_claims():
    """Every statement of TwoClocks.lean, evaluated in this model. All must be True."""
    step = clock_step(LEAN['p12'], LEAN['p21'], LEAN['s'], LEAN['rest'])

    def ticks(p, n):
        for _ in range(n):
            p = step(p)
        return p

    def kill(p, t):
        x, W = p
        if t == 0:
            return ((0, 0, 0) + x[3:], (0, 0, 0) + W[3:])
        return (x[:3] + (0, 0, 0), W[:3] + (0, 0, 0))

    r = REVIVE_BY
    claims = {
        'offset 7 is a joint cycle': all(step(together(7, i)) == together(7, i + 1) for i in range(9)),
        'offset 2 is a joint cycle': all(step(together(2, i)) == together(2, i + 1) for i in range(9)),
        'both triangles renew in both cycles': all(renews([together(o, i) for i in range(9)], t)
                                                  for o in (7, 2) for t in (0, 1)),
        'offset 7, triangle 1 dies: same cycle, same timing': all(
            ticks(kill(together(7, ph), 0), r) == together(7, ph + r) for ph in range(9)),
        'offset 7, triangle 2 dies: offset 2': all(
            ticks(kill(together(7, ph), 1), r) == together(2, ph + r) for ph in range(9)),
        'offset 2, triangle 2 dies: same cycle, same timing': all(
            ticks(kill(together(2, ph), 1), r) == together(2, ph + r) for ph in range(9)),
        'offset 2, triangle 1 dies: offset 7': all(
            ticks(kill(together(2, ph), 0), r) == together(7, ph + 1) for ph in range(9)),
        'both dead stay dead': step(((0,) * 6, (0,) * 6)) == ((0,) * 6, (0,) * 6),
        'fewer steps are not enough': not all(
            ticks(kill(together(7, ph), 1), r - 1) == together(2, ph + r - 1) for ph in range(9)),
    }
    return claims


LEAN_FILE = os.path.join(HERE, '..', '..', 'formalization', 'ebe-model', 'EbEModel', 'TwoClocks.lean')
LEAN_MARKERS = ['def toTwo : Three → Three := pick z y x', 'def toOne : Three → Three := pick x z y',
                'def strength : Nat := 3', f'def reviveBy : Nat := {REVIVE_BY}']


def main():
    args = sys.argv[1:]
    claims = lean_claims()
    src = open(LEAN_FILE, encoding='utf-8').read() if os.path.exists(LEAN_FILE) else ''
    missing = [m for m in LEAN_MARKERS if m not in src]
    if missing or not all(claims.values()):
        print('TwoClocks.lean and this model disagree:', missing, [k for k, v in claims.items() if not v])
        sys.exit(1)
    print(f"all {len(claims)} claims of TwoClocks.lean hold in this model")
    if '--rows' in args:
        return
    results = {'one triangle: damage and basin': closure(),
               'the rest rule across parameters': rest_scan(),
               'two triangles that inhibit each other': inhibition(),
               'two clocks': two_clocks(),
               'claims checked in TwoClocks.lean': claims}
    text = json.dumps(results, indent=1, default=list)
    path = os.path.join(HERE, 'results.json')
    if '--check' in args:
        old = open(path, encoding='utf-8').read()
        if old.strip() != text.strip():
            print('results differ from results.json')
            sys.exit(1)
        print('all counts match results.json')
    else:
        print(text)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text + '\n')


if __name__ == '__main__':
    main()
