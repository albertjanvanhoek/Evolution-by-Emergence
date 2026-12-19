"""Learned clocks (D100): triangles that wire themselves and restore each other.

    python3 learned_clocks.py            run everything (a few minutes), print, write results.json
    python3 learned_clocks.py --check    run everything, fail if anything differs from results.json
    python3 learned_clocks.py --rows     only check the tables in LearnedClocks.lean (a second)
    python3 learned_clocks.py --emit     print the Lean tables

The model is in model.py. Standard library only.
"""
import collections
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN_FILE = os.path.join(HERE, '..', '..', 'formalization', 'ebe-model', 'EbEModel', 'LearnedClocks.lean')
BEST = dict(gc=1, dc=1, Tc=3, m=8, cap=5)


def pair(**kw):
    return M.Net(2, [(0, 1)], **kw)


def ring(n, **kw):
    return M.Net(n, [(i, (i + 1) % n) for i in range(n)], **kw)


PAIR_STARTS = [[(0, False), (off, mir)] for off in range(9) for mir in (False, True)]


def rotating_pair(net, r):
    """Both triangles run the D93 rotation (or its mirror) and some link between them is mature."""
    return r[0] == 'cycle' and net.all_rotate(r[1]) and bool(net.mature(r[1]))


def outcome(net, s):
    r = net.settle(s, T=20000)
    if r[0] != 'cycle':
        return r[0]
    cyc = r[1]
    if net.all_rotate(cyc):
        return 'all rotate again'
    nd = sum(net.dead(cyc, t) for t in range(net.n))
    if nd == net.n:
        return 'all dead'
    if nd and nd + sum(bool(net.rotation(cyc, t)) for t in range(net.n)) == net.n:
        return 'some stay dead'
    return 'other'


def damage_link(s, t, i, mode):
    clk, xp, x, W, C = s
    j = 3 * t + i
    if W[j] == 0:
        return None
    W = list(W)
    W[j] = 0 if mode == 'erase' else W[j] - 1
    return (clk, xp, x, tuple(W), C)


# ---------------------------------------------------------------- 1. which rules let two triangles wire themselves

def rule_search():
    out = {}
    # (a) links between triangles that act as soon as they exist, grow with order, fade every m steps
    tot = collections.Counter()
    for gc in (1, 2, 3, 5):
        for m in (1, 2, 4, 8):
            for cap in (None, 1, 3, 5):
                net = pair(gc=gc, dc=0, Tc=1, m=m, cap=cap)
                for st in PAIR_STARTS:
                    r = net.settle(net.start(st))
                    tot['both rotate, linked' if rotating_pair(net, r) else r[0]] += 1
    out['links act at once (64 rules x 18 starts)'] = dict(sorted(tot.items()))
    # (b) silent until mature, weakened when the order is reversed
    full, some = [], 0
    tot = collections.Counter()
    for gc in (1, 2):
        for dc in (0, 1):
            for Tc in (1, 2, 3, 5, 8):
                for m in (1, 2, 4, 8, 16):
                    for cap in (None, Tc + 2):
                        net = pair(gc=gc, dc=dc, Tc=Tc, m=m, cap=cap)
                        k = sum(rotating_pair(net, net.settle(net.start(st))) for st in PAIR_STARTS)
                        tot[k] += 1
                        if k:
                            some += 1
                        if k == 18:
                            full.append(dict(gc=gc, dc=dc, Tc=Tc, m=m, cap='threshold+2' if cap else None))
    out['silent until mature (200 rules): rules where some start wires'] = some
    out['silent until mature: rules where all 18 starts wire'] = full
    return out


# ---------------------------------------------------------------- 2. the learned pair

def learned_pair():
    net = pair(**BEST)
    cycles = []
    for st in PAIR_STARTS:
        r = net.settle(net.start(st))
        assert rotating_pair(net, r)
        cycles.append(r[1])
    res = {'starts that wire into two rotating triangles': len(cycles),
           'wiring (mature links each way, one-to-one?)': dict(collections.Counter(str(net.wiring(c)) for c in cycles))}
    dmg = collections.Counter()
    for c in cycles:
        oset = frozenset(c)
        for s in c:
            for t in (0, 1):
                r = net.settle(net.kill(s, [t]))
                ok = r[0] == 'cycle' and net.all_rotate(r[1])
                dmg[('total death, links kept', 'both rotate again' if ok else r[0])] += 1
                r = net.settle(net.kill(s, [t], links_too=True))
                dmg[('total death with its links between', 'dead one stays dead' if r[0] == 'cycle' and net.dead(r[1], t)
                     and net.rotation(r[1], 1 - t) else 'other')] += 1
                for i in range(3):
                    for mode in ('erase', 'weaken'):
                        d = damage_link(s, t, i, mode)
                        if d is None:
                            continue
                        r = net.settle(d)
                        o = ('back on the same cycle' if r[0] == 'cycle' and frozenset(r[1]) == oset else
                             'both silent' if r[0] == 'cycle' and all(sum(u[2]) == 0 for u in r[1]) else r[0])
                        dmg[(mode + ' one link inside', o)] += 1
    table = collections.defaultdict(dict)
    for (a, b), v in sorted(dmg.items()):
        table[a][b] = v
    res['damage at every phase of all 18 learned cycles'] = dict(table)
    # same relation after revival?
    rel = collections.Counter()
    distinct = collections.Counter()
    for c in cycles:
        r0 = relation(net, c)
        back = {0: set(), 1: set()}
        for s in c:
            for t in (0, 1):
                r = net.settle(net.kill(s, [t]))
                r1 = relation(net, r[1])
                rel['same relation' if r1 == r0 else 'new relation'] += 1
                back[t].add(r1)
        for t in (0, 1):
            distinct[f'{len(back[t])} relation(s)'] += 1
    res['relation after revival from total death'] = dict(rel)
    res['distinct relations each pair returns to, per lost triangle'] = dict(distinct)
    # how long can the dead triangle wait?
    wait = {}
    for D in (0, 8, 16, 24):
        c = collections.Counter()
        for cyc in cycles:
            for ph in range(0, len(cyc), 8):
                for t in (0, 1):
                    s = net.kill(cyc[ph], [t])
                    for _ in range(D):
                        s = net.kill(net.step(s), [t])
                    r = net.settle(s)
                    c['both rotate again' if r[0] == 'cycle' and net.all_rotate(r[1]) else 'one left'] += 1
        wait[D] = dict(c)
    res['dead triangle held silent D steps, every 8th phase'] = wait
    # silencing a damaged triangle
    resc = {}
    for k in (0, 5, 12, 16, 20, 30):
        c = collections.Counter()
        for cyc in cycles:
            for ph in range(0, len(cyc), 4):
                for t in (0, 1):
                    for i in range(3):
                        d = damage_link(cyc[ph], t, i, 'erase')
                        if d is None:
                            continue
                        for _ in range(k):
                            d = net.step(d)
                        r = net.settle(net.kill(d, [t]))
                        c['both rotate again' if r[0] == 'cycle' and net.all_rotate(r[1]) else 'lost'] += 1
        resc[k] = dict(c)
    res['erase one link, then silence the damaged triangle after k steps (every 4th phase)'] = resc
    times = []
    for cyc in cycles:
        for s in cyc:
            for t in (0, 1):
                for i in range(3):
                    d = damage_link(s, t, i, 'erase')
                    if d is None:
                        continue
                    for n in range(400):
                        if sum(d[2]) == 0:
                            times.append(n)
                            break
                        d = net.step(d)
    times.sort()
    res['steps until both silent after one erased link (min, median, max, n)'] = [times[0], times[len(times) // 2], times[-1], len(times)]
    return res


def relation(net, cyc):
    u = cyc[0]
    a, b = net.tri(u, 0), net.tri(u, 1)
    ia = M.ORB.index(a)
    if b in M.ORBSET:
        return ('same direction', (M.ORB.index(b) - ia) % 9)
    return ('mirror', (M.MIRORB.index(b) - ia) % 9)


def margins():
    out = {}
    for m in (4, 8, 16):
        for margin in (0, 1, 2, 3, 5):
            net = pair(gc=1, dc=1, Tc=3, m=m, cap=3 + margin)
            npairs, ok, tot = 0, 0, 0
            shapes = collections.Counter()
            for st in PAIR_STARTS:
                r = net.settle(net.start(st), T=8000)
                if not (r[0] == 'cycle' and net.all_rotate(r[1])):
                    continue
                npairs += 1
                w = net.wiring(r[1])
                for s in r[1]:
                    for t in (0, 1):
                        rr = net.settle(net.kill(s, [t]), T=8000)
                        good = rr[0] == 'cycle' and net.all_rotate(rr[1])
                        ok += good
                        tot += 1
                        if margin == 2:
                            into, back = (w[0], w[1]) if t == 1 else (w[1], w[0])
                            shapes[f'links into the dead one {into[0]} (one-to-one {into[1]}), back {back[0]}: '
                                   + ('revived' if good else 'not revived')] += 1
            out[f'forget every {m}, cap threshold+{margin}'] = [npairs, ok, tot]
            if margin == 2:
                out[f'forget every {m}, cap threshold+2: by wiring'] = dict(sorted(shapes.items()))
    return out


# ---------------------------------------------------------------- 3. rings

def ring_starts(n, seed):
    rnd = random.Random(seed)
    st = [('same direction, step %d' % d, [((d * t) % 9, False) for t in range(n)]) for d in range(9)]
    st += [('random %d' % i, [(rnd.randrange(9), rnd.random() < 0.5) for _ in range(n)]) for i in range(12)]
    return st


def rings():
    out = {}
    for n in (3, 4, 6, 8, 12):
        net = ring(n, **BEST)
        wired = []
        for lab, ph in ring_starts(n, n):
            r = net.settle(net.start(ph), T=20000)
            if r[0] == 'cycle' and net.all_rotate(r[1]) and all(k == 3 and o for k, o in net.wiring(r[1])):
                wired.append((lab, r[1]))
        single = collections.Counter()
        consistent = []
        for lab, cyc in wired:
            res = [outcome(net, net.kill(cyc[0], [t])) for t in range(n)]
            single[str(sorted(collections.Counter(res).items()))] += 1
            if all(x == 'all rotate again' for x in res):
                consistent.append((lab, cyc))
        o = {'starts (of 21) that wire one-to-one along every edge': len(wired),
             'single death at each position: outcomes per ring': dict(single),
             'consistent rings (recover from a single death anywhere)': [lab for lab, _ in consistent]}
        if n >= 6:
            blocks = {}
            for k in range(1, n + 1):
                c = collections.Counter()
                for lab, cyc in consistent:
                    for p in range(0, len(cyc), 9):
                        c[outcome(net, net.kill(cyc[p], list(range(k))))] += 1
                blocks[k] = dict(c)
            o['consistent rings: block of k dead, every 9th phase'] = blocks
        if n == 12:
            rnd = random.Random(12)
            sc = collections.defaultdict(collections.Counter)
            for lab, cyc in wired:
                kind = 'consistent' if any(lab == l2 for l2, _ in consistent) else 'inconsistent'
                for k in (2, 4, 6, 8, 10, 11):
                    for _ in range(4):
                        ts = rnd.sample(range(n), k)
                        sc[f'{kind}, {k} dead'][outcome(net, net.kill(cyc[rnd.randrange(len(cyc))], ts))] += 1
            o['scattered deaths, 4 random sets per ring'] = {k: dict(v) for k, v in sorted(sc.items())}
            ref = {}
            for lab, cyc in consistent:
                c = collections.Counter()
                for k in (1, 6, 11):
                    for p in range(0, len(cyc), 9):
                        r = net.settle(net.kill(cyc[p], list(range(k))), T=20000)
                        c[f'block {k}: offsets ' + ' '.join(str(v) for v in ring_offsets(net, r[1]))] += 1
                ref[lab + ': offsets before ' + ' '.join(str(v) for v in ring_offsets(net, cyc))] = dict(c)
            o['consistent rings re-form: neighbour offsets after a block dies'] = ref
        out[f'ring of {n}'] = o
    # agreement of the two neighbours, rings of 3, 4, 6
    agree = collections.Counter()
    for n in (3, 4, 6):
        net = ring(n, **BEST)
        for lab, ph in ring_starts(n, n):
            r = net.settle(net.start(ph), T=20000)
            if not (r[0] == 'cycle' and net.all_rotate(r[1])):
                continue
            s = net.kill(r[1][0], [0])
            seqs = []
            for src in (n - 1, 1):
                a = cut_into(net, s, src, 0)
                for _ in range(400):
                    a = net.step(a)
                seq = []
                for _ in range(9):
                    a = net.step(a)
                    seq.append(net.tri(a, 0)[0])
                seqs.append(seq)
            ok = all(any(any(v) for v in q) for q in seqs)
            key = 'neighbours agree' if ok and seqs[0] == seqs[1] else 'neighbours disagree'
            agree[f'{key}: {outcome(net, s)}'] += 1
    out['rings of 3, 4, 6: does the dead triangle get the same timing from each neighbour alone?'] = dict(sorted(agree.items()))
    return out


def cut_into(net, s, src, dst):
    clk, xp, x, W, C = s
    a = {3 * src + i for i in range(3)}
    b = {3 * dst + i for i in range(3)}
    return (clk, xp, x, W, tuple(0 if (p in a and q in b) else v for v, (p, q) in zip(C, net.links)))


def ring_offsets(net, cyc):
    u = cyc[0]
    idx = []
    for t in range(net.n):
        s = net.tri(u, t)
        idx.append(M.ORB.index(s) if s in M.ORBSET else M.MIRORB.index(s))
    return [(idx[t] - idx[t - 1]) % 9 for t in range(net.n)]


# ---------------------------------------------------------------- 4. the tables in LearnedClocks.lean

LEAN_START = [(0, False), (2, False)]


def lean_data():
    net = pair(**BEST)
    s0 = net.start(LEAN_START)
    r = net.settle(s0)
    k0, period = r[2], len(r[1])
    rows = [s0]
    for _ in range(k0 + period):
        rows.append(net.step(rows[-1]))
    assert rows[k0 + period] == rows[k0]
    back = []
    for ph in range(period):
        s = net.kill(rows[k0 + ph], [1])
        for R in range(1, 400):
            s = net.step(s)
            if s == rows[k0 + (ph + R) % period]:
                back.append(R)
                break
        else:
            raise AssertionError('no return')
    return net, rows, k0, period, back


def lean_text(net, rows, k0, period, back):
    def lights(v):
        return '(' + ', '.join('true' if b else 'false' for b in v) + ')'

    def frame(x, W):
        return f'⟨{lights(x)}, {W[0]}, {W[1]}, {W[2]}⟩'

    def grid(g):
        return '⟨' + ', '.join(str(v) for v in g) + '⟩'

    lines = [f'def settleSteps : Nat := {k0}', f'def period : Nat := {period}', '',
             'def rows : Nat → LPair']
    for i, (clk, xp, x, W, C) in enumerate(rows):
        pat = f'  | {i}' if i < len(rows) - 1 else '  | _'
        lines.append(f'{pat} => ⟨{clk}, {lights(xp[:3])}, {lights(xp[3:])}, {frame(x[:3], W[:3])}, '
                     f'{frame(x[3:], W[3:])}, {grid(C[:9])}, {grid(C[9:])}⟩')
    lines += ['', 'def backIn : Nat → Nat']
    for i, b in enumerate(back):
        lines.append(f'  | {i} => {b}' if i < len(back) - 1 else f'  | _ => {b}')
    return '\n'.join(lines)


def main():
    args = sys.argv[1:]
    data = lean_data()
    text = lean_text(*data)
    if '--emit' in args:
        print(text)
        return
    src = open(LEAN_FILE, encoding='utf-8').read() if os.path.exists(LEAN_FILE) else ''
    if text not in src:
        print('LearnedClocks.lean does not contain the tables of this model')
        sys.exit(1)
    _, rows, k0, period, back = data
    print(f'Lean tables match: learning {k0} steps, period {period}, restoration within {min(back)} to {max(back)} steps')
    if '--rows' in args:
        return
    results = {'1. rules for the links between two triangles': rule_search(),
               '2. the learned pair (gain 1, reverse 1, threshold 3, forget every 8, cap 5)': learned_pair(),
               '2b. cap and forgetting speed': margins(),
               '3. rings': rings(),
               '4. Lean witness': {'learning steps from zero links': k0, 'period': period,
                                   'restoration steps after triangle two dies (min, max)': [min(back), max(back)]}}
    text_out = json.dumps(results, indent=1, default=str)
    path = os.path.join(HERE, 'results.json')
    if '--check' in args:
        if open(path, encoding='utf-8').read().strip() != text_out.strip():
            print('results differ from results.json')
            sys.exit(1)
        print('all counts match results.json')
    else:
        print(text_out)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text_out + '\n')


if __name__ == '__main__':
    main()
