"""Audit of the critical bill and the option of retiring an empty layer."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
import sys

from expansion import history, fee
from renewal import cycle, MAX_BATCH, minimal
from run import save


def weight(x, y, cash, q):
    return (3-F(1, q))*x + y + cash


def audit(q):
    d = F(q-1, q)
    design = minimal(q)
    threshold = weight(q+1, 2, 0, q)
    count = 0
    for x, y in design.states():
        for a, b in design.actions((x, y)):
            (u, v), work = design.step((x, y), (a, b))
            # Cash enters linearly. This algebra covers unpaid moves as well.
            diff = weight(u, v, work-d, q) - weight(x, y, 0, q)
            spill_a = max(0, x-1-a+2*b-design.u)
            expected = F(a, q)-int(a > 0) - (3+2*d)*(1-b) - (1+d)*spill_a
            assert diff == expected <= 0
            count += 1
    cash = 0
    for (x, y), _, _, w in cycle(q):
        assert weight(x, y, cash, q) == threshold
        assert max(weight(x-1, y, cash, q), weight(x, y-1, cash, q)) < threshold
        cash += w-d
        assert cash >= 0
    assert cash == 0
    return dict(q=q, bill=d, threshold=threshold, actions_checked=count, phase_losses=2*q)


def longest(q, start):
    """No horizon or cash cap. Explore all continuations from a damaged state."""
    design = minimal(q)
    active = set()

    @cache
    def visit(x, y, money):
        key = x, y, money
        if key in active:
            raise AssertionError("A funded cycle survived the loss")
        active.add(key)
        best = ()
        # A zero store prevents replacement, including when a payment just fit.
        for act in design.actions((x, y)):
            (u, v), w = design.step((x, y), act)
            updated = money+q*w-(q-1)
            if updated >= 0:
                candidate = (act,) + visit(u, v, updated)
                if len(candidate) > len(best):
                    best = candidate
        active.remove(key)
        return best

    x, y, cash = start
    assert int(cash*q) == cash*q
    path = visit(x, y, int(cash*q))
    count = visit.cache_info().currsize
    visit.cache_clear()
    return count, path


def damage():
    q = 8
    d = F(7, 8)
    cash = 0
    for t, ((x, y), _, _, work) in enumerate(cycle(q)):
        for lost, u, v in (("A", x-1, y), ("B", x, y-1)):
            states, path = longest(q, (u, v, cash))
            yield dict(phase=t, lost=lost, x=u, y=v, savings=cash, reachable=states,
                       max_paid_rounds=len(path), schedule=" ".join(f"{a}/{b}" for a, b in path))
        cash += work-d


def commitments():
    price = F(1, 24)
    for r in history(2, price, "expand", 94):
        if r["round"] == 1 or r["event"] == "upgraded":
            q = r["q"]
            bill = fee(q, price)
            k = -(-bill.denominator // (bill.denominator-bill.numerator))
            # Separate existence of a short routine for these capacities from
            # the reachability of that routine from this particular history.
            yield dict(round=0 if q == 2 else r["round"], q=q, bill=bill,
                       best_output=F(q-1, q), net=F(q-1, q)-bill,
                       shortest_at_fixed_bill=k, savings=0 if q == 2 else r["savings"])


def retirement():
    price = F(1, 24)
    last = list(history(2, price, "expand", 94))[-1]
    assert (last["q"], last["x"], last["y"], last["savings"]) == (8, 9, 2, 0)
    # One unit lost. Retiring three empty cells neither costs nor refunds cash.
    state = last["x"]-1, last["y"]
    start = state
    cash = last["savings"]
    for t, (s, (a, b), following, w) in enumerate(cycle(7), 1):
        assert state == s
        cash += w-fee(7, price)
        assert cash >= 0
        state = following
        yield dict(round_after_loss=t, a=a, b=b, x=state[0], y=state[1],
                   work=w, fee=fee(7, price), savings=cash)
    assert state == start and cash == F(3, 4)


def produce(out):
    out.mkdir(exist_ok=True, parents=True)
    save(out / "bound.csv", (audit(q) for q in range(2, MAX_BATCH+1)))
    save(out / "damage.csv", damage())
    save(out / "commitments.csv", commitments())
    save(out / "retirement.csv", retirement())


if __name__ == "__main__":
    produce(Path(sys.argv[1]))
