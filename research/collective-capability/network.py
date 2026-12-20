"""An exact paired counterfactual for collective capability. Python 3.10+."""
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction
from functools import cache

N = 16
SITES = range(N // 2)
TEMP = 1  # bit zero, the link (0, 8)
COMMON = 1 << 4
HORIZONS = (0, 1, 2, 4, 8, 16, 32)
# Coordinates in the joint state, each holding only permanent diameters.
ARMS = ("reuse", "use_only", "absent")


@cache
def distances(mask):
    """Unweighted shortest paths. Both the ring and the shortcuts are undirected."""
    graph = [[(i - 1) % N, (i + 1) % N] for i in range(N)]
    for i in SITES:
        if mask & (1 << i):
            graph[i].append(i + N // 2)
            graph[i + N // 2].append(i)
    rows = []
    for source in range(N):
        dist = [N] * N
        dist[source] = 0
        queue = deque([source])
        while queue:
            i = queue.popleft()
            for j in graph[i]:
                if dist[j] == N:
                    dist[j] = dist[i] + 1
                    queue.append(j)
        rows.append(tuple(dist))
    return tuple(rows)


@cache
def menu(mask, free):
    """One bit per origin and destination. Each message is an alternative."""
    return sum(1 << (i * N + j) for i, row in enumerate(distances(mask))
               for j, hops in enumerate(row) if i != j and 4 * hops <= free)


@dataclass(frozen=True)
class Experiment:
    budget: int = 23
    fee: int = 1
    background: int = 0

    def __post_init__(self):
        if self.background not in (0, COMMON) or self.fee < 0 or self.budget < 0:
            raise ValueError("Invalid background or price")

    @property
    def offers(self):
        return tuple(i for i in SITES if i and not self.background & (1 << i))

    def free(self, mask):
        return self.budget - 4 - self.fee * mask.bit_count()

    def access(self, mask):
        if self.free(mask) < 0:
            raise ValueError("Upkeep exceeds budget")
        return menu(mask, self.free(mask))

    def area(self, mask):
        """Integral of the number of reachable ordered pairs, from 0 to budget."""
        return sum(max(0, self.free(mask) - 4 * d)
                   for i, row in enumerate(distances(mask))
                   for j, d in enumerate(row) if i != j)

    def advance(self, state, offer):
        """Common proposal. Rental costs and permission to build are separate."""
        if offer not in self.offers:
            raise ValueError("This site is not offered")
        result = []
        for arm, mask in zip(ARMS, state, strict=True):
            current = mask if arm == "absent" else mask | TEMP
            route = current if arm == "reuse" else mask
            cost = 4 * distances(route)[offer][offer + N // 2] + 2
            updated = current | (1 << offer)
            if cost <= self.free(current) and self.free(updated) >= 0:
                mask |= 1 << offer
            result.append(mask)
        return tuple(result)

    def distributions(self, horizons=HORIZONS, eventual=True):
        """Count paired paths. For the limit, condition on the next change."""
        if self.free(self.background | TEMP) < 0:
            raise ValueError("Initial investment cannot be maintained")
        initial = (self.background,) * len(ARMS)

        @cache
        def kernel(state):
            return Counter(self.advance(state, i) for i in self.offers)

        counts = Counter({initial: 1})
        for h in range(max(horizons) + 1):
            if h in horizons:
                total = len(self.offers) ** h
                assert sum(counts.values()) == total
                yield h, {s: Fraction(n, total) for s, n in counts.items()}
            if h < max(horizons):
                following = Counter()
                for state, n in counts.items():
                    for successor, multiplicity in kernel(state).items():
                        following[successor] += n * multiplicity
                counts = following

        if eventual:
            # Every non-self transition adds at least one permanent bit.
            # Pop in order of total installed bits, never visiting a state twice.
            mass = defaultdict(Fraction, {initial: Fraction(1)})
            absorbed = {}
            size = lambda s: sum(mask.bit_count() for mask in s)
            for k in range(size(initial), len(ARMS) * (len(SITES) - 1) + 1):
                for state in [s for s in mass if size(s) == k]:
                    weight = mass.pop(state)
                    ways = kernel(state)
                    exits = len(self.offers) - ways[state]
                    if not exits:
                        absorbed[state] = weight
                    else:
                        for successor, n in ways.items():
                            if successor != state:
                                mass[successor] += weight * Fraction(n, exits)
            assert not mass and sum(absorbed.values()) == 1
            yield "limit", absorbed
        kernel.cache_clear()

    def contrast(self, distribution, control):
        """Withdraw TEMP. Average set differences inside each paired history."""
        index = ARMS.index(control)
        before = self.access(self.background)
        during = self.access(self.background | TEMP)
        opened = (during & ~before).bit_count()
        values = defaultdict(Fraction)
        for state, probability in distribution.items():
            a, b = self.access(state[0]), self.access(state[index])
            gain, loss = a & ~b, b & ~a
            outside = gain & ~(before | during)
            for key, count in (("reuse_pairs", a.bit_count()), ("control_pairs", b.bit_count()),
                               ("gains", gain.bit_count()), ("losses", loss.bit_count()),
                               ("outside", outside.bit_count()), ("p_better", a.bit_count() > b.bit_count()),
                               ("p_worse", a.bit_count() < b.bit_count())):
                values[key] += count * probability
        delta = values["gains"] - values["losses"]
        assert delta == values["reuse_pairs"] - values["control_pairs"]
        return dict(values, delta_per_origin=delta / N,
                    R_new=values["outside"] / opened if opened else None,
                    R_net=delta / opened if opened else None)
