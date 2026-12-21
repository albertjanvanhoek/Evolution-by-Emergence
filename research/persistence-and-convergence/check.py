"""Exact finite checks for D114. Run with Python 3, no dependencies."""

from fractions import Fraction as F
from itertools import product

AB, BA = 1, 2  # A sends its bit to B, or B sends its bit to A.
BOTH = AB | BA
EMPTY = 0
LOST = 4
WIRINGS = range(4)
CASES = tuple(product((0, 1), repeat=2))


def best_score(links, *, mutual=True):
    """Enumerate all local binary decision tables, including constant answers."""
    # A always needs B's bit. In the control, B needs only its own bit.
    tables_a = tuple(product((0, 1), repeat=4 if links & BA else 2))
    tables_b = tuple(product((0, 1), repeat=4 if links & AB else 2))

    def wins(a, b):
        return sum(
            a[x + 2 * y if links & BA else x] == y
            and b[y + 2 * x if links & AB else y] == (x if mutual else y)
            for x, y in CASES
        )

    return F(max(wins(a, b) for a, b in product(tables_a, tables_b)), len(CASES))


def start(links):
    return tuple(F(i == links) for i in (*WIRINGS, LOST))


def step(mass, scores, *, ties, exposed, cost=F(0), accept_all=False):
    """Face a case if exposed, then try toggling either direction equally often."""
    value = [scores[i] - cost * i.bit_count() for i in WIRINGS]
    out = [F(0)] * 4 + [mass[LOST]]
    for i in WIRINGS:
        live = mass[i] * scores[i] if exposed else mass[i]
        out[LOST] += mass[i] - live
        for direction in (AB, BA):
            j = i ^ direction
            accept = accept_all or value[j] > value[i] or (ties and value[j] == value[i])
            out[j if accept else i] += live / 2
    assert sum(out) == sum(mass) and min(out) >= 0
    return tuple(out)


def control_step(mass, scores, *, exposed):
    """Keep every edit. Only pairs with no prior hit can make a first entry."""
    unseen, seen = (
        list(step(group, scores, ties=True, exposed=exposed, accept_all=True))
        for group in mass
    )
    seen[BOTH] += unseen[BOTH]
    unseen[BOTH] = F(0)
    assert sum(unseen) + sum(seen) == 1
    return tuple(unseen), tuple(seen)


def check():
    scores = tuple(best_score(i) for i in WIRINGS)
    control = tuple(best_score(i, mutual=False) for i in WIRINGS)
    print("Scores (empty, A to B, B to A, both)")
    print("Mutual:", *scores)
    print("One-way control:", *control)
    half = F(1, 2)
    assert scores == (half, half, half, 1)
    assert control == (half, half, 1, 1)

    empty, full = start(EMPTY), start(BOTH)
    assert step(empty, scores, ties=False, exposed=False) == empty
    assert step(empty, scores, ties=True, exposed=False, cost=F(1, 8)) == empty
    assert step(empty, control, ties=False, exposed=False) == (
        half, 0, half, 0, 0
    )
    for ties, exposed in product((False, True), repeat=2):
        assert step(full, scores, ties=ties, exposed=exposed) == full
    for one in (AB, BA):
        after = step(start(one), scores, ties=True, exposed=False)
        assert after == (half, 0, 0, half, 0)

    print("rounds  protected_BOTH  exposed_BOTH  exposed_EMPTY  lost  BOTH_if_alive")
    protected = exposed = empty
    safe_control = risk_control = (empty, (F(0),) * len(empty))
    for t in range(1, 41):
        protected = step(protected, scores, ties=True, exposed=False)
        exposed = step(exposed, scores, ties=True, exposed=True)
        safe_control = control_step(safe_control, scores, exposed=False)
        risk_control = control_step(risk_control, scores, exposed=True)
        assert sum(safe_control[1]) == protected[BOTH]
        assert sum(risk_control[1]) == exposed[BOTH]
        if t % 2:
            continue
        k = t // 2
        wait = F(1, 8) ** k
        reached = (1 - wait) / 7
        assert protected == (half**k, 0, 0, 1 - half**k, 0)
        assert exposed == (wait, 0, 0, reached, 6 * reached)
        among_live = exposed[BOTH] / (1 - exposed[LOST])
        if t <= 6:
            print(t, protected[BOTH], exposed[BOTH], exposed[EMPTY],
                  exposed[LOST], among_live)
        if t == 6:
            assert (reached, among_live) == (F(73, 512), F(73, 74))
            assert safe_control[1][BOTH] == half
            assert risk_control[1][BOTH] == F(9, 512)
            print("Keep every edit, exposed: ever reached, still present",
                  sum(risk_control[1]), risk_control[1][BOTH])
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    check()
