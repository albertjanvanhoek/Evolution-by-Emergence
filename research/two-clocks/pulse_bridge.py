"""The rotating triangle as the internal clock of #196's renewal network (D99).

Needs `renewal.py` and `check.py` from research/ring-memory/ of #196 (commit 6f9410c),
which are not on this branch:

    git show 6f9410c:research/ring-memory/renewal.py > /tmp/ring-memory/renewal.py
    git show 6f9410c:research/ring-memory/check.py   > /tmp/ring-memory/check.py
    python3 pulse_bridge.py /tmp/ring-memory

Coupling, in both directions:
* clock -> renewal: the renewal source fires at every tick at which nodes A and B of the
  triangle are both active. An episode lasts 4 ticks; at its end the renewal slots become
  fresh(...) (#196's renewal without retention). A slot not rewritten for L = 20 ticks expires.
* renewal -> clock (optional): when slot i is written, triangle link i is raised to at least
  `floor`. floor 0 means no repair.
The triangle is #188 with gain 5, fade 1, threshold 1, started on the D93 rotation, rest rule optional.
"""
import collections
import json
import sys

sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else '.')
from renewal import scaffold, fresh  # noqa: E402  (from #196)

base, links = scaffold(3)
SLOTS = set(links)
E = [(0, 1), (0, 2), (1, 2)]   # triangle links AB, AC, BC  <->  renewal slots links[0], links[1], links[2]


def tri_step(x, W, refr, g=5, f=1, h=1):
    nx = tuple(1 if (sum(W[E.index(tuple(sorted((k, j))))] * x[j] for j in range(3) if j != k) >= h
                     and not (refr and x[k])) else 0 for k in range(3))
    nW = tuple(W[i] + g if x[a] and x[b] else max(0, W[i] - f) for i, (a, b) in enumerate(E))
    return nx, nW


class Coupled:
    def __init__(s, x, W, active, refr, floor, L=20):
        s.x, s.W = x, W
        s.active = set(active); s.refr = refr; s.floor = floor; s.L = L
        s.pending = []; s.t = 0; s.last = 0

    def tick(s):
        if s.x[0] and s.x[1]:
            s.pending.append((s.t + 4, frozenset(s.active)))
        s.x, s.W = tri_step(s.x, s.W, s.refr)
        s.t += 1
        for due, act in [p for p in s.pending if p[0] == s.t]:
            new = fresh(base, SLOTS, set(act), 4)
            s.active = set(new); s.last = s.t
            if s.floor:
                W = list(s.W)
                for i, l in enumerate(links):
                    if l in new:
                        W[i] = max(W[i], s.floor)
                s.W = tuple(W)
        s.pending = [p for p in s.pending if p[0] > s.t]
        if s.t - s.last > s.L:
            s.active = set()

    def snapshot(s):
        return (s.x, s.W, frozenset(s.active), tuple(sorted((d - s.t, a) for d, a in s.pending)),
                min(s.t - s.last, s.L + 1))


def settle(c, T=1200):
    seen = {}
    for t in range(T):
        k = c.snapshot()
        if k in seen:
            per = t - seen[k]; trace = []
            for _ in range(per):
                trace.append(c.snapshot()); c.tick()
            alive = any(sum(u[0]) for u in trace)
            renew = alive and all(any(u[0][k] == 0 for u in trace) for k in range(3)) \
                and all(any(u[1][i] == 0 for u in trace) for i in range(3))
            full = all(len(u[2]) == 3 for u in trace); some = any(len(u[2]) for u in trace)
            return ('rotation' if renew else 'active, not renewing' if alive else 'dead',
                    'full' if full else 'partial' if some else 'empty')
        seen[k] = t
        if max(c.W) > 500:
            return ('locked on', 'full' if len(c.active) == 3 else 'partial' if c.active else 'empty')
        c.tick()
    return ('undecided', '?')


x, W = (1, 0, 1), (3, 0, 0)
ORB = []
for _ in range(9):
    ORB.append((x, W)); x, W = tri_step(x, W, False)

DAMAGE = ['weaken a link by 1', 'erase a link', 'erase one renewal slot', 'erase two renewal slots',
          'erase all renewal slots', 'silence the triangle']


def experiment(refr, floor):
    undamaged = settle(Coupled(ORB[0][0], ORB[0][1], SLOTS, refr, floor))
    cnt = collections.Counter()
    for ph in range(9):
        for dmg in DAMAGE:
            for i in range(3):
                c = Coupled(ORB[0][0], ORB[0][1], SLOTS, refr, floor)
                for _ in range(90 + ph):
                    c.tick()
                W = list(c.W); kind = 'real damage'
                if dmg in DAMAGE[:2]:
                    if W[i] == 0:
                        kind = 'link already zero'
                    W[i] = max(0, W[i] - 1) if dmg == DAMAGE[0] else 0
                elif dmg == DAMAGE[2]:
                    c.active.discard(links[i])
                elif dmg == DAMAGE[3]:
                    c.active -= {links[i], links[(i + 1) % 3]}
                elif dmg == DAMAGE[4]:
                    c.active = set()
                else:
                    c.x = (0, 0, 0)
                c.W = tuple(W)
                tri, ren = settle(c)
                cnt[f"{dmg} ({kind}): triangle {tri}, renewal {ren}"] += 1
    return {'undamaged': list(undamaged), 'damage, 9 phases x 3 targets': dict(sorted(cnt.items()))}


if __name__ == '__main__':
    out = {}
    for refr in (False, True):
        for floor in (0, 1, 2, 3, 5):
            out[f"rest {'on' if refr else 'off'}, repair floor {floor}"] = experiment(refr, floor)
    print(json.dumps(out, indent=1))
