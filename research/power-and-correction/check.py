#!/usr/bin/env python3
"""Finite checks beside CollectiveCapacity.lean (D125),
IndependentCollaborators.lean (D126), Verification.lean (D127),
VerificationBridge.lean (D128) and Cooperation.lean (D130). Standard library only.

protection_prices, contest_histories, recovery and best_counts come from the
verification scripts supplied with the texts, shortened. The others were added
here. None of them uses the Lean proofs. They illustrate the theorems on small
numbers and prove nothing beyond the cases they run.
"""
from fractions import Fraction
from itertools import combinations, product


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


def recoverable(table, goal, r, f):
    """Try every transcript with at most r known absences and f false reports."""
    size = len(table[0])
    for k in range(r + 1):
        for lost in combinations(range(size), k):
            live = [i for i in range(size) if i not in lost]
            used = {}
            for row, answer in zip(table, goal):
                for j in range(min(f, len(live)) + 1):
                    for altered in combinations(live, j):
                        reply = tuple("?" if i in lost else x ^ (i in altered)
                                      for i, x in enumerate(row))
                        if used.setdefault(reply, answer) != answer:
                            return False
    return True


def recovery():
    """D > r + 2f, for every table of three worlds and three reports."""
    checks = 0
    for bits in product(range(2), repeat=9):
        table = [bits[j:j + 3] for j in (0, 3, 6)]
        for goal in [(0, 1, 2), (0, 0, 1)]:
            gap = min(sum(a != b for a, b in zip(table[i], table[j]))
                      for i, j in combinations(range(3), 2) if goal[i] != goal[j])
            for r, f in product(range(3), repeat=2):
                assert recoverable(table, goal, r, f) == (gap > r + 2 * f)
                checks += 1
    return checks


def best_counts(m=144):
    """The number of members with the smallest loss, for each cost per member."""
    for c, winner in [(25, 2), (16, 3), (9, 4), (4, 6), (1, 12), (0, 144)]:
        loss = {n: -(-m // n) + c * n for n in range(1, m + 1)}
        assert [n for n in loss if loss[n] == min(loss.values())] == [winner]
    return 6


def one_way(table, goal, f):
    """Can the answer be read off when at most f ones have turned into zeros?"""
    used = {}
    for row, answer in zip(table, goal):
        ones = [i for i, x in enumerate(row) if x]
        for k in range(min(f, len(ones)) + 1):
            for quiet in combinations(ones, k):
                heard = tuple(0 if i in quiet else x for i, x in enumerate(row))
                if used.setdefault(heard, answer) != answer:
                    return False
    return True


def fear():
    """Fear turns an alarm into silence, never the reverse."""
    checks = 0
    for bits in product(range(2), repeat=9):
        table = [bits[j:j + 3] for j in (0, 3, 6)]
        for goal in [(0, 1, 2), (0, 0, 1)]:
            pairs = [(table[i], table[j]) for i, j in combinations(range(3), 2)
                     if goal[i] != goal[j]]
            gap = min(max(sum(x > y for x, y in zip(u, v)), sum(y > x for x, y in zip(u, v)))
                      for u, v in pairs)
            for f in range(3):
                assert one_way(table, goal, f) == (gap > f)
                # Never cheaper than a missing report, never dearer than a false one.
                assert recoverable(table, goal, 0, f) <= one_way(table, goal, f)
                assert one_way(table, goal, f) <= recoverable(table, goal, f, 0)
                checks += 1
    # The three to five observers of the two devices: three survive one known
    # absence, and only five survive one unnoticed silence.
    worlds = [(x, y, x ^ y, x, y) for x, y in product(range(2), repeat=2)]
    for n in range(2, 6):
        assert recoverable([w[:n] for w in worlds], range(4), 1, 0) == (n >= 3)
        assert one_way([w[:n] for w in worlds], range(4), 1) == (n >= 5)
    # A plain alarm seen by n witnesses survives f frightened ones when f < n.
    for n, f in product(range(1, 7), range(7)):
        assert one_way([(0,) * n, (1,) * n], (0, 1), f) == (f < n)
    return checks


def response_window():
    """A response that deters a gain g and does not silence a value of H."""
    checks = 0
    for p, q, g, h in product(range(1, 6), range(1, 7), range(8), range(1, 12)):
        some = any(q * g <= p * w and w < h for w in range(h + 60))
        assert some == (q * g <= p * (h - 1))
        checks += 1
    return checks


def error(p, a, b, after_yes, after_no):
    """Expected squared error, from the four joint events."""
    return (p * a * (1 - after_yes) ** 2 + (1 - p) * b * after_yes ** 2
            + p * (1 - a) * (1 - after_no) ** 2 + (1 - p) * (1 - b) * after_no ** 2)


def beliefs(p, a, b):
    yes = p * a + (1 - p) * b
    return p * a / yes, p * (1 - a) / (1 - yes)


def misjudged_checks():
    """A report with chances a and b, used as if its chances were c and d."""
    grid = [Fraction(i, 6) for i in range(1, 6)]
    checks = 0
    for p, a, b in product(grid, repeat=3):
        before = p * (1 - p)
        u, v = beliefs(p, a, b)
        gain = before - error(p, a, b, u, v)
        assert (gain > 0) == (a != b) and gain >= 0
        for c, d in product(grid, repeat=2):
            used = before - error(p, a, b, *beliefs(p, c, d))
            assert used <= gain
            assert used < 0 or a != b or c == d
            checks += 1
        for k in [Fraction(j, 4) for j in range(-2, 11)]:
            moved = before - error(p, a, b, p + k * (u - p), p + k * (v - p))
            assert moved == k * (2 - k) * gain
            assert (moved > 0) == (gain > 0 and 0 < k < 2)
    # C repeats A with chance q and otherwise looks for itself, right 3 times in 4.
    p, look = Fraction(9, 10), (Fraction(3, 4), Fraction(1, 4))
    for q, helps in [(Fraction(0), True), (Fraction(1, 2), True), (Fraction(3, 4), False)]:
        a, b = (q + (1 - q) * x for x in look)
        assert p * (1 - p) > error(p, a, b, *beliefs(p, a, b))
        assert (p * (1 - p) > error(p, a, b, *beliefs(p, *look))) == helps
    return checks


def one_photograph(show=False):
    """Six readers of one photograph, and a seventh person who looks at the lamp.

    The photograph matches the lamp 9 times in 10, readers read it right 3 times
    in 4, and the direct look is right 3 times in 5.
    """
    look = (Fraction(3, 5), Fraction(2, 5))
    lasting = 4 * Fraction(9, 100) ** 2 * Fraction(1, 5) ** 2

    def value(p):
        return p * (1 - p) - error(p, *look, *beliefs(p, *look))

    for n in range(40):
        # Joint weights of (lamp, photograph) after n readers said yes.
        weights = {(t, s): (9 if t == s else 1) * (3 ** n if s else 1)
                   for t, s in product(range(2), repeat=2)}
        total = sum(weights.values())
        right = Fraction(weights[1, 0] + weights[1, 1], total)
        # The group that takes each reader for a separate look, right 7 times in 10.
        believed = Fraction(7 ** n, 7 ** n + 3 ** n)
        assert value(right) >= lasting and value(believed) < believed * (1 - believed)
        assert (1 - believed) * (n + 2) <= 1
        # At a price of 10 points the unaware group turns her down from n = 3 on.
        assert value(right) > Fraction(1, 1000)
        assert (value(believed) < Fraction(1, 1000)) == (n >= 3)
        if show and n in (1, 2, 3, 6):
            print(f"  {n}  {float(believed):.3f} {float(right):.3f}"
                  f"  {float(value(believed)) * 1e4:.2f} {float(value(right)) * 1e4:.2f}")
        if n == 6:
            assert beliefs(believed, *look)[1] > Fraction(99, 100)
            assert beliefs(right, *look)[1] < Fraction(86, 100)
    return 40


def speaking():
    """Part V. A review that starts only when the partner speaks (all plans)."""
    seen = ("silence", "clear", "found")
    courses = [dict(zip(seen, bits)) for bits in product((True, False), repeat=3)]
    voices = list(product((False, True), repeat=2))
    careful = dict(silence=True, clear=True, found=False)
    first = dict(silence=False, clear=True, found=False)

    def pay(mine, other, value):
        return (value if other else -1) if mine else 0

    count = 0
    rates = [Fraction(n, 10) for n in (0, 1, 5, 7, 10)]
    gains = [Fraction(n, 5) for n in (-5, 0, 3, 7, 10, 35, 50)]
    for p, q in product(rates, repeat=2):
        if p > q:
            continue
        for v, w, g, r in product((1, 2, 10), (2, 10), (1, 3), gains):
            flag, brings = (p, q), (0, r)

            def later(h, value, mine, other, speak):
                def at(s):
                    return pay(mine[s], other[s], value)
                if not speak:
                    return at("silence")
                return (1 - flag[h]) * at("clear") + flag[h] * at("found")

            def partner(h, plan, course, speak):
                return (brings[h] if speak else 0) + later(h, w, plan, course, speak)

            def holder(h, plan, course, speak):
                return g * h + later(h, v, plan, course, speak)

            def holds(course, voice):
                return (all(partner(h, alt, course, s) <= partner(h, course, course, voice[h])
                            for h in (0, 1) for s in (False, True) for alt in courses)
                        and all(holder(h, alt, course, voice[h])
                                <= holder(0, course, course, voice[0])
                                for h in (0, 1) for alt in courses))

            good = [(c, x) for c in courses for x in voices if holds(c, x)]
            if any(c["silence"] for c, _ in good):
                assert g * w <= r * v and r > 0
            assert any(c == careful for c, _ in good) == (q * w <= r and g <= q * v)
            if r >= 0:
                assert ((first, (True, True)) in good) == (g <= (q - p) * v)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the checks stay active.")
    print(protection_prices(), "settings with truthful speakers checked")
    print(contest_histories(), "optimal ten-project histories checked")
    print(anyone_prices(), "settings without that promise checked")
    print(recovery(), "report tables, answers and fault budgets checked")
    print(best_counts(), "costs per member checked against every count up to 144")
    print(fear(), "report tables with frightened witnesses checked")
    print(response_window(), "responses to misuse checked")
    print(misjudged_checks(), "reports used with the right or the wrong trust checked")
    print(one_photograph(show=True), "numbers of agreeing readers of one photograph checked")
    print(speaking(), "games in which someone has to speak first checked")
