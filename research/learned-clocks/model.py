"""Triangles joined by learned links (D100). Standard library only.

Each triangle is #188 on three nodes (gain 5, fade 1, threshold 1) with the rest rule:
a node active now is not active at the next step. Triangles are joined along given edges.
For each edge (i, j) there are 9 links from triangle i to triangle j and 9 back.

A link from node p to node q between triangles
* grows by `gc` when p was active one step before q (p at t-1, q at t),
* shrinks by `dc` when the order is reversed (q at t-1, p at t),
* otherwise fades by 1 once every `m` steps (a shared clock),
* never exceeds `cap`, and
* transmits its weight only once it is at least `Tc` (below that it is silent).

Both updates read the old state, as in #188. The state is
(clock, previous activity, activity, links inside triangles, links between triangles).
"""

E = [(0, 1), (0, 2), (1, 2)]
EI = {(0, 1): 0, (1, 0): 0, (0, 2): 1, (2, 0): 1, (1, 2): 2, (2, 1): 2}


def tri_step(x, W, g=5, f=1, h=1):
    nx = tuple(1 if sum(W[EI[(k, j)]] * x[j] for j in range(3) if j != k) >= h else 0 for k in range(3))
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
    return (x[1], x[0], x[2]), (W[0], W[2], W[1])


ORBSET = set(ORB)
MIRORB = [mirror(*o) for o in ORB]
MIRSET = set(MIRORB)


class Net:
    def __init__(self, n, edges, gc=1, dc=1, Tc=3, m=8, cap=5, g=5, f=1, h=1, rest=True):
        self.n, self.edges = n, list(edges)
        self.gc, self.dc, self.Tc, self.m, self.cap = gc, dc, Tc, m, cap
        self.g, self.f, self.h, self.rest = g, f, h, rest
        # directed links: index -> (pre node, post node)
        self.links = []
        for (a, b) in self.edges:
            for (s, t) in ((a, b), (b, a)):
                for i in range(3):
                    for j in range(3):
                        self.links.append((3 * s + i, 3 * t + j))
        self.intra = []      # per node: list of (weight index, other node)
        self.inc = [[] for _ in range(3 * n)]
        for k in range(3 * n):
            t, kk = divmod(k, 3)
            self.intra.append([(3 * t + EI[(kk, j)], 3 * t + j) for j in range(3) if j != kk])
        for ci, (p, q) in enumerate(self.links):
            self.inc[q].append((ci, p))

    def step(self, s):
        clk, xp, x, W, C = s
        Tc, h = self.Tc, self.h
        nx = []
        for k in range(3 * self.n):
            d = 0
            for wi, j in self.intra[k]:
                if x[j]:
                    d += W[wi]
            for ci, p in self.inc[k]:
                if x[p] and C[ci] >= Tc:
                    d += C[ci]
            nx.append(1 if (d >= h and not (self.rest and x[k])) else 0)
        nW = []
        for t in range(self.n):
            for i, (a, b) in enumerate(E):
                w = W[3 * t + i]
                nW.append(w + self.g if x[3 * t + a] and x[3 * t + b] else max(0, w - self.f))
        fade = clk % self.m == 0
        nC = []
        for ci, (p, q) in enumerate(self.links):
            v = C[ci]
            if xp[p] and x[q]:
                v += self.gc
            elif self.dc and xp[q] and x[p]:
                v = max(0, v - self.dc)
            elif fade:
                v = max(0, v - 1)
            if self.cap is not None:
                v = min(self.cap, v)
            nC.append(v)
        return ((clk + 1) % self.m, x, tuple(nx), tuple(nW), tuple(nC))

    def start(self, phases):
        """phases: per triangle (offset 0..8, mirrored?). Links between triangles start at 0."""
        xp, x, W = [], [], []
        for off, mir in phases:
            (a, w), (b, _) = ORB[off % 9], ORB[(off - 1) % 9]
            if mir:
                a, w = mirror(a, w)
                b, _ = mirror(b, (0, 0, 0))
            x += a; W += w; xp += b
        return (0, tuple(xp), tuple(x), tuple(W), (0,) * len(self.links))

    def settle(self, s, T=6000, big=400):
        seen, trace = {}, []
        for t in range(T):
            if s in seen:
                return ('cycle', trace[seen[s]:], seen[s])
            seen[s] = t
            trace.append(s)
            if max(s[3]) > big or (s[4] and max(s[4]) > big):
                return ('locked',)
            s = self.step(s)
        return ('undecided',)

    def tri(self, u, t):
        return (u[2][3 * t:3 * t + 3], u[3][3 * t:3 * t + 3])

    def rotation(self, cyc, t):
        sts = [self.tri(u, t) for u in cyc]
        if all(s in ORBSET for s in sts):
            return 'D93'
        if all(s in MIRSET for s in sts):
            return 'mirror'
        return None

    def all_rotate(self, cyc):
        return all(self.rotation(cyc, t) for t in range(self.n))

    def dead(self, cyc, t):
        return all(not any(u[2][3 * t:3 * t + 3]) for u in cyc)

    def kill(self, s, ts, links_too=False):
        clk, xp, x, W, C = s
        nodes = {3 * t + i for t in ts for i in range(3)}
        xp = tuple(0 if i in nodes else v for i, v in enumerate(xp))
        x = tuple(0 if i in nodes else v for i, v in enumerate(x))
        W = tuple(0 if i in nodes else v for i, v in enumerate(W))
        if links_too:
            C = tuple(0 if (p in nodes or q in nodes) else v for v, (p, q) in zip(C, self.links))
        return (clk, xp, x, W, C)

    def mature(self, cyc):
        """Links that are at or above the threshold at every step of the cycle."""
        return [ci for ci in range(len(self.links)) if all(u[4][ci] >= self.Tc for u in cyc)]

    def wiring(self, cyc):
        """Per directed edge: number of mature links and whether they are one-to-one."""
        mat = set(self.mature(cyc))
        out = []
        for e in range(2 * len(self.edges)):
            idx = [ci for ci in range(9 * e, 9 * e + 9) if ci in mat]
            pres = {(ci - 9 * e) // 3 for ci in idx}
            posts = {(ci - 9 * e) % 3 for ci in idx}
            out.append((len(idx), len(idx) == 3 and len(pres) == 3 and len(posts) == 3))
        return out
