"""D67. Four information policies with exact costs and end-of-round settlement."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Prices:
    r: int  # Serve both channels
    p: int  # Absolute reading
    q: int  # Reading a change
    h: int  # Carry one bit for one boundary

    def __post_init__(self):
        if min(self.r, self.p, self.q) <= 0 or self.h < 0:
            raise ValueError("Positive service and sensing costs, nonnegative upkeep required")


def block(s, m):
    """Acquire one anchor, then reuse it unchanged until the next block."""
    return s.p + (m - 1) * s.h + s.q * m * (m - 1) // 2


def rates(s):
    """Return exact sustainable costs per delivery and an optimal C block length.

    Length 0 means the two-channel option. No optimal block needs a tail
    more expensive than a new absolute reading.
    """
    cycles = [(Fraction(block(s, m), m), m) for m in range(1, 2 + s.p // s.q)]
    c, period = min([(Fraction(s.r), 0)] + cycles)
    b = min(s.r, s.p)
    return dict(A=Fraction(s.r), B=Fraction(b), C=c, D=Fraction(min(b, s.q + s.h))), period


def opening_reserve(s, arm, income):
    """Least opening balance for perpetual service, or None if no finite one works."""
    costs, _ = rates(s)
    if income < costs[arm]:
        return None
    if arm == "A" or income >= min(s.r, s.p):
        return 0
    return s.p - income


def finite_costs(s, horizon):
    """Exact minimum total cost for every prefix, without a reserve constraint."""
    out = {arm: [0] for arm in "ABCD"}
    for t in range(1, horizon + 1):
        out["A"].append(t * s.r)
        out["B"].append(t * min(s.r, s.p))
        c = out["C"]
        c.append(min([c[-1] + s.r] + [c[t - m] + block(s, m) for m in range(1, t + 1)]))
        out["D"].append(min(s.r * t, s.p + (t - 1) * min(s.p, s.h + s.q)))
    return out


def age_search(s, arm, horizon, budget=None):
    """Search policies using the age of an absolute reading as state.

    Age 0 means empty. The bit, if kept, is paid for on entry. Values are
    minimum total work by state. With budget=(opening, income), immediately
    discard policies that fail settlement, even if they could later recover.
    """
    states = {0: 0}
    best = [0]
    for t in range(1, horizon + 1):
        candidates = {}

        def offer(age, spent):
            if budget is not None and spent > budget[0] + budget[1] * t:
                return
            if age not in candidates or spent < candidates[age]:
                candidates[age] = spent

        for age, past in states.items():
            charged = past + (s.h if age else 0)
            offer(0, charged + s.r)
            if arm == "A":
                continue
            offer(0, charged + s.p)
            if arm == "B":
                continue
            offer(1, charged + s.p)
            if age:
                linked = charged + age * s.q
                offer(0, linked)
                offer(age + 1, linked)
                offer(age + 1, charged + s.r)
                if arm == "D":
                    offer(1, linked)
        states = candidates
        best.append(min(states.values(), default=None))
    return best


def many_slot_floor(s):
    """Lower bound for independent writes with arbitrary paid bit capacity."""
    d = s.q + s.h
    return min(s.p, s.r, d + min(s.q, s.h), Fraction(s.p + d, 2))


def rolling_resets(s, interval):
    """Total cost of a block begun from scratch, rolling a bit on later steps."""
    return s.p + (interval - 1) * (s.h + s.q)
