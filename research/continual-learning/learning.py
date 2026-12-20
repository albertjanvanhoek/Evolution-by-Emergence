"""One changing location, a finite action window and a fallible checker.

All probabilities and expectations are rational. The evaluator's correctness
bit is hidden from the action and observation-opportunity rules.
"""
from collections import defaultdict
from dataclasses import dataclass, replace
from fractions import Fraction as F
from typing import NamedTuple


@dataclass(frozen=True)
class World:
    L: int = 3
    p: F = F(1, 2)   # active observation probability
    q: F = F(1, 20)  # untargeted discovery probability
    m: F = F(1, 8)   # movement
    k: F = F(1, 5)   # observation fee
    d: F = F(1, 8)   # damage
    r: F = F(1, 4)   # repair success
    c: F = F(1, 4)   # price per attempt
    absence_only: bool = False

    def __post_init__(self):
        if self.L < 1 or not 0 < self.p < 1 or not 0 < self.q < 1:
            raise ValueError("Positive window and interior observation rates required")
        if not 0 <= self.m <= 1 or not 0 < self.d < 1 or not 0 < self.r < 1:
            raise ValueError("Invalid movement, damage or recovery rate")


ARMS = ("keep", "erase", "freeze", "replay", "repair", "abandon")
HORIZONS = (1, 3, 12, 60, 240)


def worlds():
    for length in (3, 12):
        w = World(L=length)
        yield "primary", w
        yield "absence_only", replace(w, absence_only=True)
        yield "equal_access", replace(w, p=w.q)
        yield "fast_moves", replace(w, m=F(3, 4))


class State(NamedTuple):
    age: int               # L represents no active record
    correct: bool          # evaluator only
    up: bool               # working checker
    waiting: bool = False  # replay before first keeper observation


class Ledger(NamedTuple):
    correct: F
    stale: F
    checks: F
    attempts: F

    def value(self, w):
        return self.correct - self.stale - w.k * self.checks - w.c * self.attempts


def start(w, arm):
    if arm not in ARMS:
        raise ValueError(arm)
    if arm == "erase":
        return State(w.L, False, True)
    return State(0, True, arm != "freeze", arm == "replay")


def coin(probability):
    if probability:
        yield True, probability
    if probability < 1:
        yield False, 1 - probability


def step(w, arm, s):
    """Return expected current ledger and a probability row for the next round.

    In replay we track the keeper's state. Its partner has no active record
    until it receives the first observation. After that event they coincide.
    """
    active = s.age < w.L
    acting = active and not s.waiting
    check = (w.p if active else w.q) if s.up else F(0)
    attempt = arm == "repair" and not s.up
    if s.up:
        next_up = 1 - w.d if arm in ("repair", "abandon") else F(1)
    else:
        next_up = w.r if attempt else F(0)

    row = defaultdict(F)
    for moved, pm in coin(w.m):
        still_here = s.correct and not moved
        for observed, po in coin(check):
            if observed:
                absent = w.absence_only and active and not still_here
                age = w.L if absent else 0
                correct = not absent
            else:
                age = min(s.age + 1, w.L)
                correct = still_here and age < w.L
            for up, pu in coin(next_up):
                dest = State(age, correct, up, s.waiting and not observed)
                row[dest] += pm * po * pu
    ledger = Ledger(F(acting and s.correct), F(acting and not s.correct),
                    check, F(attempt))
    return ledger, dict(row)


def chain(w, arm):
    """Build only reachable states, including any transient states."""
    pending = [start(w, arm)]
    rows, ledgers = {}, {}
    while pending:
        state = pending.pop()
        if state in rows:
            continue
        ledgers[state], rows[state] = step(w, arm, state)
        if sum(rows[state].values()) != 1 or min(rows[state].values()) <= 0:
            raise ArithmeticError("Invalid transition row")
        pending.extend(rows[state])
    return rows, ledgers


def advance(dist, rows):
    result = defaultdict(F)
    for state, mass in dist.items():
        for dest, prob in rows[state].items():
            result[dest] += mass * prob
    return dict(result)


def history(w, arm, rounds):
    """Cumulative net expectations indexed by horizon, with J[0] = 0."""
    rows, ledgers = chain(w, arm)
    values = {s: entry.value(w) for s, entry in ledgers.items()}
    dist = {start(w, arm): F(1)}
    totals = [F(0)]
    for _ in range(rounds):
        totals.append(totals[-1] + sum(x * values[s] for s, x in dist.items()))
        dist = advance(dist, rows)
    return totals


def stationary(w, arm):
    """Solve (P^T - I)x = 0 with one row replaced by sum(x) = 1."""
    rows, ledgers = chain(w, arm)
    states = list(rows)
    size = len(states)
    matrix = [[rows[s].get(t, F(0)) - (s == t) for s in states] + [F(0)]
              for t in states[:-1]]
    matrix.append([F(1)] * (size + 1))
    for j in range(size):
        pivot = next(i for i in range(j, size) if matrix[i][j])
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        matrix[j] = [x / matrix[j][j] for x in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [a - row[j] * b for a, b in zip(row, matrix[j])]
    x = {s: matrix[i][-1] for i, s in enumerate(states)}
    # Include the omitted equation and the states with zero limiting mass.
    back = advance(x, rows)
    if (min(x.values()) < 0 or sum(x.values()) != 1
            or any(back.get(s, 0) != mass for s, mass in x.items())):
        raise ArithmeticError("Failed exact stationary balance")
    return Ledger(*(sum(x[s] * ledgers[s][i] for s in states) for i in range(4)))


def renewal(w, repair=False):
    """Independent derivation by cycles from one correct observation to the next.

    Return the stationary ledger and the probability that a failed targeted
    observation (only absence learned) adds an untargeted search to a cycle.
    """
    d = w.d if repair else F(0)
    up, down = 1 - d, d
    active = correct = empty = F(0)
    for j in range(w.L):
        active += up + down
        correct += (up + down) * (1 - w.m)**j
        if w.absence_only:
            empty += up * w.p * (1 - (1 - w.m)**(j + 1))
        # Still active at the next age only if no observation arrived.
        miss = up * (1 - w.p)
        up, down = miss * (1 - d) + down * w.r, miss * d + down * (1 - w.r)
    # First inactive round after expiry or an observed empty site.
    up, down = up + empty * (1 - d), down + empty * d
    wait_up = (1 + (1 - w.q) * d / w.r) / w.q
    wait_down = wait_up + 1 / w.r
    duration = active + up * wait_up + down * wait_down
    return Ledger(correct / duration, (active - correct) / duration,
                  (1 + empty) / duration, d / (d + w.r)), empty


def direct(w, horizon):
    """Keeper minus replay, conditioning on no observation before action j."""
    return sum(((1 - w.p)**j * (2 * (1 - w.m)**j - 1)
                for j in range(min(w.L, horizon))), F(0))
