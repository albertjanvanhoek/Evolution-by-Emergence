"""Finite local response rules and exact weather histories. Standard library only."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product


@dataclass(frozen=True)
class Case:
    q: int
    mode: str = "mutual"
    denominator: int = 8  # two faces of this die cause losses. 1 means no loss.

    def __post_init__(self):
        if self.q not in range(2, 8) or self.mode not in ("mutual", "linear", "own"):
            raise ValueError("Unsupported design")
        if self.denominator < 1:
            raise ValueError("Denominator must be positive")

    @property
    def weights(self):
        return (1, 0, 0) if self.denominator == 1 else (self.denominator-2, 1, 1)


PRIMARY = Case(4)
CASES = (PRIMARY, Case(2), Case(3), Case(4, denominator=32), Case(4, denominator=4),
         Case(4, "linear"), Case(4, "own"), Case(4, denominator=1))


def amounts(x, y, a, b, u, v, mode):
    """Unconditional payment before receipt. A move can leave a zero store."""
    if not (1 <= x <= u and 1 <= y <= v and 0 <= a < x and 0 <= b < min(y, 2)):
        raise ValueError("Invalid payment")
    aa = 2*a if mode == "linear" else max(0, 3*a-1)
    left, right = (aa, 2*b) if mode == "own" else (2*b, aa)
    rx, ry = x-1-a+left, y-1-b+right
    return (min(rx, u), min(ry, v)), max(0, rx-u)+max(0, ry-v)


class World:
    """State 0 is death. Positive states are in row-major order, full is last."""
    def __init__(self, q, mode="mutual", fixed_b=False):
        Case(q, mode)
        if q > 4 and not fixed_b:
            raise ValueError("The larger surveys only vary A")
        self.fixed_b = fixed_b
        self.q, self.mode = q, mode
        u, v = self.u, self.v = q+1, 2*q
        self.bases = tuple(range(2, u+1)) + (() if fixed_b else (2,)*(v-1))
        tail = (1,)*(v-1) if fixed_b else ()
        self.rules = [r+tail for r in product(*(range(k) for k in self.bases))]
        self.ancestor = self.rules.index((1,)*(q+v-1))
        self.old = self.rules.index((0,)*(q-1)+(q,)+(1,)*(v-1))
        self.coords = [(0, 0)] + list(product(range(1, u+1), range(1, v+1)))
        self.full = len(self.coords)-1
        self.events = []
        self.moves = [((0, 0),)]
        for s, (x, y) in enumerate(self.coords[1:], 1):
            self.events.append((s, self.index(x-1, y), self.index(x, y-1)))
            choices = []
            for a in range(x):
                for b in range(min(y, 2)):
                    stores, work = amounts(x, y, a, b, u, v, mode)
                    choices.append((self.index(*stores), work))
            self.moves.append(tuple(choices))

    def index(self, x, y):
        return 0 if not x or not y else (x-1)*self.v+y

    def label(self, rule):
        left = "".join(map(str, rule[:self.q]))
        right = "".join(map(str, rule[self.q:]))
        return left+"/"+right

    def policy(self, rule):
        # Entries for stock 1 are forced. No entry can depend on the other store.
        out = [0]
        for x, y in self.coords[1:]:
            a = rule[x-2] if x > 1 else 0
            b = rule[self.q+y-2] if y > 1 else 0
            out.append(a*min(y, 2)+b)
        return out

    def calm(self, positions, start=None):
        """Remove shocks, starting full unless specified. Period zero denotes extinction."""
        visited, actions, exports = {}, [], []
        s = self.full if start is None else start
        while s and s not in visited:
            visited[s] = len(actions)
            x, y = self.coords[s]
            actions.append(divmod(positions[s], min(y, 2)))
            s, w = self.moves[s][positions[s]]
            exports.append(w)
        if not s:
            return 0, None, ()
        first = visited[s]
        word = actions[first:]
        period = next(k for k in range(1, len(word)+1)
                      if not len(word) % k and word == word[:k]*(len(word)//k))
        return period, Fraction(sum(exports[first:]), len(word)), tuple(word[:period])

    def chain(self, positions):
        """Restrict the three successors to reachable states to speed up counting."""
        after = [moves[pos][0] for moves, pos in zip(self.moves, positions)]
        start = self.full
        idx = {0: 0, start: 1}
        sources = [start]
        rows = []
        for state in sources:
            destinations = [after[s] for s in self.events[state-1]]
            for d in destinations:
                if d not in idx:
                    idx[d] = len(idx)
                    sources.append(d)
            rows.append(tuple(idx[d] for d in destinations))
        return rows

    def oracle(self, case, horizon):
        """A simultaneous planner sees post-loss stocks and remaining lifetime."""
        good, bad_a, bad_b = case.weights
        counts = [0]+[1]*self.full
        for _ in range(horizon):
            best = [max(counts[target] for target, _ in actions) for actions in self.moves]
            counts = [0]+[good*best[s]+bad_a*best[l]+bad_b*best[r] for s, l, r in self.events]
        return counts[-1]


def scores(chain, denominator, horizons):
    """Integer counts, with multiplicity for the no-loss face."""
    if denominator == 1:
        state = 1
        result = {}
        for step in range(1, max(horizons)+1):
            state = chain[state-1][0] if state else 0
            if step in horizons:
                result[step] = int(state > 0)
        return result
    good = denominator - 2
    counts = [0]+[1]*len(chain)
    result = {}
    for step in range(1, max(horizons)+1):
        counts = [0]+[good*counts[s]+counts[l]+counts[r] for s, l, r in chain]
        if step in horizons:
            result[step] = counts[1]
    return result


def census(world, case, horizons):
    assert (world.q, world.mode) == (case.q, case.mode)
    outcomes = {h: [] for h in horizons}
    periods = []
    for rule in world.rules:
        positions = world.policy(rule)
        periods.append(world.calm(positions)[:2])
        for h, n in scores(world.chain(positions), case.denominator, horizons).items():
            outcomes[h].append(n)
    return outcomes, periods
