"""Finite calibration network. All imported names are from the standard library."""
from dataclasses import dataclass
from functools import cache
from itertools import combinations

N = 12
PINS = tuple((i,) for i in range(N))
PAIRS = tuple(combinations(range(N), 2))
COUNT = len(PAIRS)
ALL = (1 << COUNT) - 1
# Probes are indexed by their position in PAIRS. Menus are oldest first.
DESIGNED = (PAIRS.index((0, 1)), PAIRS.index((2, 3)))
CORE_PARTS = (("collector", 3), ("feed", 2), ("controller", 4), ("copier", 3))
CORE = sum(p for _, p in CORE_PARTS)
PULSE = 4
HARVEST, PRICE = 43, 1


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def response(test, plate):
    """The sole physical observation."""
    return any(pin in plate for pin in test)


# Truth tables over *all possible* candidate wirings. No actual plate is selected.
YES = {t: sum(1 << i for i, p in enumerate(PAIRS) if response(t, p))
       for t in PINS + PAIRS}


def menu_tests(menu):
    return PINS + tuple(PAIRS[i] for i in sorted(menu))


def balance(pool, test):
    count = (pool & YES[test]).bit_count()
    return min(count, pool.bit_count() - count)


@cache
def best_single(pool):
    return max(PINS, key=lambda test: balance(pool, test))


def choose(pool, menu):
    """Tie order is singles first, then lexicographic pairs."""
    best = best_single(pool)
    score = balance(pool, best)
    for i in sorted(menu):
        if (b := balance(pool, PAIRS[i])) > score:
            best, score = PAIRS[i], b
    return best


def interrogate(menu, allowance, observe):
    """The controller gets a binary observation function, never the truth index."""
    pool = ALL
    log = []
    for _ in range(allowance):
        test = choose(pool, menu)
        yes = observe(test)
        pool &= YES[test] if yes else ~YES[test]
        log.append((test, int(yes), pool.bit_count()))
        if pool.bit_count() == 1:
            return pool.bit_length() - 1, tuple(log)
    return None, tuple(log)


@cache
def depths(menu):
    """Analyst's shortcut. Grow the exact greedy tree once, following both answers."""
    result = [None] * COUNT

    def visit(pool, depth):
        if pool.bit_count() == 1:
            result[pool.bit_length() - 1] = depth
            return
        split = pool & YES[choose(pool, menu)]
        assert split and split != pool
        visit(split, depth + 1)
        visit(pool ^ split, depth + 1)

    visit(ALL, 0)
    return tuple(result)


@cache
def coverage(menu, depth):
    return sum(1 << i for i, d in enumerate(depths(menu)) if d <= depth)


def optimal_counts(menu, depth):
    """Uniform prior. Count singleton leaves, giving zero credit for guessing."""
    tests = [YES[t] for t in menu_tests(menu)]

    @cache
    def best(pool, remaining):
        n = pool.bit_count()
        if n == 1:
            return 1
        if not remaining:
            return 0
        high = 0
        for mask in tests:
            yes = pool & mask
            if yes and yes != pool:
                high = max(high, best(yes, remaining - 1) + best(pool ^ yes, remaining - 1))
                if high == n:
                    break
        return high

    counts = tuple(best(ALL, d) for d in range(depth + 1))
    best.cache_clear()
    return counts


@dataclass(frozen=True)
class Machine:
    generation: int = 0
    menu: tuple = ()

    @property
    def parts(self):
        # Identities explicitly expire. Each generation's core is paid as a unit.
        return tuple((self.generation, name) for name, _ in CORE_PARTS) + tuple(
            (self.generation, PAIRS[i]) for i in self.menu)


@dataclass(frozen=True)
class Bill:
    intake: int = 0
    core: int = 0
    copies: int = 0
    trials: int = 0
    issue: int = 0
    unused: int = 0

    def __post_init__(self):
        expenses = self.core, self.copies, self.trials, self.issue, self.unused
        if min(expenses) < 0 or self.intake != sum(expenses):
            raise ValueError(f"Unbalanced work ledger {self}")


def allowance(r, harvest=HARVEST, price=PRICE):
    """Reserve core, r copies, and one issue before taking any measurements."""
    return max(0, (harvest - CORE - (r + 1) * price) // PULSE)


def renew(parent, hidden, harvest=HARVEST, price=PRICE, *, fixed=False, trace=False):
    """One generation. Return successor, identified pair ID or None, bill and pulse log.

    trace=True runs the sequential controller. Otherwise the analyst scores the
    same decision tree for the specified plate, even when it misses the deadline.
    """
    if harvest < 0 or price < 0:
        raise ValueError("Nonnegative work and prices required")
    if parent is None:
        return None, None, Bill(), ()
    if harvest < CORE:
        return None, None, Bill(harvest, unused=harvest), ()
    old = parent.menu
    while CORE + price * len(old) > harvest:
        old = old[1:]
    limit = allowance(len(old), harvest, price)
    if trace:
        found, log = interrogate(old, limit, lambda test: response(test, PAIRS[hidden]))
        pulses = len(log)
    else:
        d = depths(tuple(sorted(old)))[hidden]
        found, log, pulses = hidden if d <= limit else None, (), min(limit, d)
    copied = price * len(old)
    issued = price if found is not None else 0
    costs = CORE + copied + PULSE * pulses + issued
    bill = Bill(harvest, CORE, copied, PULSE * pulses, issued, harvest - costs)
    new = old
    if found is not None and not fixed:
        assert found == hidden
        new = (tuple(i for i in old if i != found) + (found,))[-2:]
    return Machine(parent.generation + 1, new), found, bill, log
