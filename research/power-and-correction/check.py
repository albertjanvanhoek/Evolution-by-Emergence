#!/usr/bin/env python3
"""Finite checks beside CollectiveCapacity.lean (D125). Standard library only.

The first two checks come from the verification script supplied with the text.
The third was added here. None of them uses the Lean proofs. They illustrate the
theorems on small numbers and prove nothing beyond the cases they run.
"""
from itertools import product


def decodes(outputs, targets):
    """Does every output belong to one target only?"""
    seen = {}
    return all(seen.setdefault(m, t) == t for m, t in zip(outputs, targets))


def protection_prices():
    """Truthful speakers: at once costs the sum of two needs, in stages the larger."""
    checks = 0
    for ha, hb, a, b in product(range(1, 5), range(1, 5), range(5), range(5)):
        worlds = list(product((0, 1), (0, 1), range(a + 1), range(b + 1)))
        facts = [(x, y) for x, y, _, _ in worlds]
        actions = [x ^ y for x, y in facts]
        tables = {}
        for u, v in product(range(a + 1), range(b + 1)):
            tables[u, v] = [(int(x and min(q, b - v) < ha), int(y and min(p, a - u) < hb))
                            for x, y, p, q in worlds]
        once = min(u + v for (u, v), out in tables.items() if decodes(out, actions))
        # Seeing every affordable test is at least as informative as any
        # strategy that chooses among those tests.
        stages = next(f for f in range(a + b + 1)
                      if decodes(zip(*(o for (u, v), o in tables.items() if u + v <= f)), facts))
        da, db = max(0, b + 1 - ha), max(0, a + 1 - hb)
        assert (once, stages) == (da + db, max(da, db))
        checks += 1
    return checks


def contest_histories(length=10):
    """Follow every best choice, both branches at a tie, for six sizes of the prize."""
    count = 0
    for v in range(6):
        paths = [(1, 0, 0, 0)]
        for n in range(1, length + 1):
            longer = []
            for a, b, secure, flips in paths:
                pay = [2 - j + v * (min(a, b) + j > max(a, b)) for j in range(3)]
                for j in (j for j in range(3) if pay[j] == max(pay)):
                    aa, bb = (a + j, b) if a < b else (a, b + j)
                    turns = flips + int((a > b) != (aa > bb))
                    assert max(aa, bb) == turns + 1 and min(aa, bb) == turns
                    assert aa + bb + secure + 2 - j == 1 + 2 * n
                    longer.append((aa, bb, secure + 2 - j, turns))
            paths = longer
        assert len(paths) == (2 ** length if v == 2 else 1)
        count += len(paths)
    return count


def speaks(care, honesty, gain, price, check, wrong):
    return price < care + gain if wrong else price + honesty + check < gain


def anyone_prices():
    """No promise of truthfulness: at once costs the sum of the powers, in stages the larger."""
    checks = 0
    for m, c, a, b in product(range(3), range(2), range(4), range(4)):
        people = [p for p in product(range(3), range(2), range(3)) if m <= p[0] + p[2]]

        def side(power, guard):
            """Every (free answer, answer under this guard) one speaker can give."""
            return {(speaks(*p, 0, c, w), speaks(*p, min(t, power - guard), c, w), (p, w, t))
                    for p in people for w in (False, True) for t in range(power + 1)}

        def reveals(power, guard):
            free = {}
            return all(free.setdefault(shown, f) == f for f, shown, _ in side(power, guard))

        # The two speakers answer independently, so each needs a test that
        # reveals that speaker's free answer.
        need_a = next(g for g in range(b + 1) if reveals(b, g))
        need_b = next(g for g in range(a + 1) if reveals(a, g))
        assert (need_a, need_b) == (b, a)
        checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the checks stay active.")
    print(protection_prices(), "settings with truthful speakers checked")
    print(contest_histories(), "optimal ten-project histories checked")
    print(anyone_prices(), "settings without that promise checked")
