"""An alternative rescue after round 94. Direct accounting independent of step()."""
import csv
from fractions import Fraction as F
from pathlib import Path
import sys
from run import save


# The critical price is 1/24 per extra cell at level 8. Use eighths of a unit.
START = (8, 2, 0)
RETURN = (9, 2, 0)


def transitions(state):
    x, y, credit = state
    for a in range(x):
        for b in range(min(y, 2)):
            left = x-1-a+2*b
            right = y-1-b+max(0, 3*a-1)
            money = credit+8*(max(0, left-9)+max(0, right-16))-7
            if money >= 0:
                yield (min(left, 9), min(right, 16), money), (a, b)


def funded_horizon(start):
    """Second pass without transfers. Keep the highest cash per pair per date."""
    options = {start[:2]: start[2]}
    t = 0
    while options:
        forward = {}
        for (x, y), credit in options.items():
            for (u, v, money), _ in transitions((x, y, credit)):
                forward[u, v] = max(money, forward.get((u, v), -1))
        if not forward:
            return t, options
        t += 1
        options = forward
    raise AssertionError("Missing starting state")


def check_horizons(out):
    with (out / "damage.csv").open(encoding="utf-8") as file:
        for r in csv.DictReader(file):
            start = (int(r["x"]), int(r["y"]), int(F(r["savings"])*8))
            t, last = funded_horizon(start)
            assert t == int(r["max_paid_rounds"])
            if start == START:
                assert last == {(0, 16): 7}


def one_transfer(limit):
    """Explore a single voluntary integer transfer of up to limit in either direction.

    An intervention can precede any payment, even the first. A store at zero
    after a paid round can receive support before the next payment comes due.
    """
    initial = START + (True,)
    forward = {initial}
    seen = set()
    t = 0
    while forward:
        # A state reached again later on a different path need not be a cycle.
        # An identical entire frontier, however, certifies indefinite viability.
        key = frozenset(forward)
        if key in seen:
            return True, None
        seen.add(key)
        following = set()
        for x, y, credit, unused in forward:
            for r in range(-limit, limit+1) if unused else (0,):
                if not (1 <= x+r <= 9 and 1 <= y-r <= 16):
                    continue
                new = x+r, y-r, credit
                if new[0] == 9 and new[1] >= 2:
                    # At least the ordinary cycle's starting reserves and cash.
                    return True, None
                for state, _ in transitions(new):
                    following.add(state + (unused and r == 0,))
        if not following:
            return False, t
        forward = following
        t += 1
    raise AssertionError("Missing starting state")


def rescue():
    state = START
    for step, a in enumerate([7, 0, 0, 0, 0], 1):
        transfer = 3 if step == 2 else 0
        x, y, cash = state
        revised = x+transfer, y-transfer, cash
        state = next(s for s, move in transitions(revised) if move == (a, 1))
        yield dict(round_after_loss=step, from_b_to_a=transfer, a=a, b=1,
                   x=state[0], y=state[1], balance=F(state[2], 8))
    assert state == (9, 5, 5)
    assert all(value >= need for value, need in zip(state, RETURN))


def outcomes():
    for limit in range(4):
        viable, horizon = one_transfer(limit)
        yield dict(transfer_limit=limit, viable=int(viable), max_paid_rounds=horizon)


def produce(out):
    check_horizons(out)
    save(out / "transfer.csv", outcomes())
    save(out / "rescue.csv", rescue())


if __name__ == "__main__":
    produce(Path(sys.argv[1]))
