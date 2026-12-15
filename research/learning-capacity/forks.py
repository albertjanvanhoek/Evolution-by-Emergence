"""Exhaustive paid interventions over ordered triples of new plates."""
from dataclasses import asdict
from functools import cache

from machine import (ALL, COUNT, PAIRS, CORE, DESIGNED, HARVEST, PRICE, Machine,
                     allowance, bits, coverage, optimal_counts, renew, response)

PRICES = (0, 1, 2, 3, 4, 8)
STARTS = COUNT * (COUNT - 1) * (COUNT - 2)
TOUCH = (0, PAIRS.index((0, 2)))


def depths_paid(harvest, price):
    # If some old probe cannot be copied the dropped menu cannot afford
    # a new issue at all. In that case the success set below is empty too.
    return tuple(allowance(i, harvest, price) for i in range(3))


@cache
def compare(d0, d1, d2):
    """Sets of identified targets are integer bit masks. Each bit is one plate."""
    empty = coverage((), d0)
    one = [coverage((i,), d1) for i in range(COUNT)]
    founder_count = empty.bit_count()
    b_gain = b_loss = b_both = substitute_gain = substitute_loss = 0
    c_gain = c_loss = solo_gain = solo_loss = joint = 0
    example = reverse = None
    for a in bits(empty):
        fresh = ALL ^ (1 << a)
        opened = fresh & one[a] & ~empty
        closed = fresh & empty & ~one[a]
        b_gain += opened.bit_count()
        b_loss += closed.bit_count()
        b_both += (fresh & one[a] & empty).bit_count()
        if reverse is None and closed:
            reverse = a, next(bits(closed))
        # One manufactured replacement, the lexicographically first disjoint pair.
        sub = next(i for i, p in enumerate(PAIRS) if not response(p, PAIRS[a]))
        substitute_gain += (fresh & one[a] & ~one[sub]).bit_count()
        substitute_loss += (fresh & one[sub] & ~one[a]).bit_count()
        for b in bits(opened):
            available = fresh ^ (1 << b)
            ab = coverage(tuple(sorted((a, b))), d2)
            via_b = available & ab & ~one[a]
            solo = available & one[b] & ~empty
            c_gain += via_b.bit_count()
            c_loss += (available & one[a] & ~ab).bit_count()
            solo_gain += solo.bit_count()
            solo_loss += (available & empty & ~one[b]).bit_count()
            strict = via_b & solo
            joint += strict.bit_count()
            if example is None and strict:
                example = a, b, next(bits(strict))

    first = founder_count * (COUNT - 1)
    second = b_gain * (COUNT - 2)
    row = dict(q0=d0, q1=d1, q2=d2, founder=founder_count, first=first,
               win_B=b_gain, lose_B=b_loss, both_B=b_both,
               neither_B=first - b_gain - b_loss - b_both,
               vs_sub_win=substitute_gain, vs_sub_loss=substitute_loss,
               second=second, win_C=c_gain, lose_C=c_loss,
               solo_win_C=solo_gain, solo_lose_C=solo_loss,
               chains=joint, starts=STARTS,
               P1=int(joint > 0 and b_gain > b_loss and c_gain > c_loss
                      and solo_gain > solo_loss))
    return row, example, reverse


def grid():
    return [dict(harvest=w, price=h, **compare(*depths_paid(w, h))[0])
            for h in PRICES for w in range(CORE, 69)]


def optimum():
    rows = []
    for name, menu in (("bare", ()), ("one", (0,)), ("touch", TOUCH),
                       ("disjoint", DESIGNED)):
        limit = allowance(len(menu))
        for d, best in enumerate(optimal_counts(menu, limit)):
            greedy = coverage(menu, d).bit_count()
            assert greedy <= best
            rows.append(dict(menu=name, depth=d, greedy=greedy, optimum=best))
    return rows


def replay(plates, harvest=HARVEST, price=PRICE):
    """Actual controller, complete successor parts and bills for every fork."""
    log = []

    def step(tag, parent, target):
        new, found, bill, trail = renew(parent, target, harvest, price, trace=True)
        assert new and not (set(new.parts) & set(parent.parts))
        log.append(dict(arm=tag, generation=parent.generation,
                        prior=[PAIRS[i] for i in parent.menu], plate=PAIRS[target],
                        pulse_answer_remaining=trail, success=found is not None,
                        bill=asdict(bill), successor=new.parts))
        return new, found is not None

    a, b, *last = plates
    donor, ok = step("acquire A", Machine(), a)
    assert ok
    ab, with_a = step("keep A", donor, b)
    _, without_a = step("erase A", Machine(1), b)
    assert with_a != without_a
    restored, recovered = step("restore A", Machine(1, (a,)), b)
    assert recovered == with_a and restored == ab
    if last:
        c, = last
        with_b, win = step("AB", ab, c)
        _, a_only = step("A", Machine(2, (a,)), c)
        solo, b_only = step("B", Machine(2, (b,)), c)
        _, bare = step("empty", Machine(2), c)
        restored, ok = step("restore B", Machine(2, (a, b)), c)
        assert win and not a_only and b_only and not bare
        assert ok and restored == with_b and with_b.menu == solo.menu == (b, c)
    return log


def examples():
    row, example, reverse = compare(*depths_paid(HARVEST, PRICE))
    return dict(primary=row, positive=replay(example) if example else None,
                negative=replay(reverse) if reverse else None)
