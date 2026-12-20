"""Two mutually maintained functions. Integer work and exact fractions only."""
from dataclasses import dataclass
from fractions import Fraction

MODES = ("mutual", "linear", "own", "cut")
MAX_BATCH = 12


@dataclass(frozen=True)
class Design:
    u: int
    v: int
    mode: str = "mutual"

    def __post_init__(self):
        if min(self.u, self.v) < 2 or self.mode not in MODES:
            raise ValueError("Invalid capacities or routing")

    @property
    def full(self):
        return self.u, self.v

    def states(self):
        return [(x, y) for x in range(1, self.u+1) for y in range(1, self.v+1)]

    def actions(self, state):
        x, y = state
        for a in range(min(MAX_BATCH+1, x)):
            for b in range(min(2, y)):
                yield a, b

    def step(self, state, action):
        """Pay before receiving. A zero next store cannot replace its owner."""
        x, y = state
        a, b = action
        if not (1 <= x <= self.u and 1 <= y <= self.v):
            raise ValueError("State outside the living domain")
        if not (0 <= a <= MAX_BATCH and 0 <= b <= 1 and x >= 1+a and y >= 1+b):
            raise ValueError("Service exceeds the current means")

        def harvest(k):
            if self.mode == "linear":
                return 2*k
            return 3*k - int(k > 0)

        to_a, to_b = harvest(b), harvest(a)
        if self.mode == "own":
            to_a, to_b = to_b, to_a
        if self.mode == "cut":
            to_b = 0
        raw_a, raw_b = x-1-a+to_a, y-1-b+to_b
        new = min(raw_a, self.u), min(raw_b, self.v)
        work = raw_a+raw_b-sum(new)
        return new, work


def minimal(q, mode="mutual"):
    if not 1 <= q <= MAX_BATCH:
        raise ValueError(q)
    return Design(q+1, 2*q, mode)


def local(state, q):
    """No clock or partner data. B always serves. A spends q only at full charge."""
    x, y = state
    return (q if x == q+1 else 0), int(y >= 2)


def cycle(q):
    """The proposed schedule, kept separate from the optimiser."""
    design = minimal(q)
    start = state = q+1, 2
    for _ in range(q):
        action = local(state, q)
        following, work = design.step(state, action)
        yield state, action, following, work
        state = following
    assert state == start


def bound(design):
    """Prediction for mutual routing, not used to solve the graph."""
    if design.mode != "mutual":
        raise ValueError("Bound applies to mutual routing")
    q = min(design.u-1, design.v//2, MAX_BATCH)
    return q, Fraction(q-1, q)
