"""Small exhaustive checks for RuleReciprocity.lean. Run with Python 3."""
from collections import defaultdict
from functools import lru_cache
from itertools import product


def check_rosters():
    """Compare the aggregate shortfall with the individual assignments."""
    count = 0
    for roster in product(list(product(range(5), repeat=2)), repeat=3):
        need = sum(q for q, _ in roster)
        done = sum(d for _, d in roster)
        extra = sum(max(d - q, 0) for q, d in roster)
        gaps = sum(max(q - d, 0) for q, d in roster)
        assert done + gaps == need + extra
        assert (done >= need) == (gaps <= extra)
        assigned, actual = roster[0]
        if done >= need and actual < assigned:
            assert sum(max(d - q, 0) for q, d in roster[1:]) >= assigned - actual
        if need and all(d < q or q == d == 0 for q, d in roster):
            assert done < need
        count += 1
    return count


def check_fridays():
    """Group admissible cases by what the decision maker can see."""
    private = defaultdict(set)
    reviewed = defaultdict(set)
    count = 0
    for mine, yours, me, you in product(range(13), repeat=4):
        draw = mine + yours - me - you
        if me > mine or you < yours or draw < 0:
            continue
        owed = me < mine
        assert mine - me == you - yours + draw
        report = (you > yours) if draw == 0 else None
        private[me, draw].add(owed)
        reviewed[me, draw, report].add(owed)
        assert (draw > 0 or report) == owed
        count += 1
    assert all(len(answers) == 1 for answers in reviewed.values())
    assert all(draw == 0 for (_, draw), answers in private.items() if len(answers) > 1)
    # At the enumeration ceiling a higher assignment is outside the grid.
    # Lean's same_record supplies a matching pair for every natural number.
    assert all(private[me, 0] == {False, True} for me in range(12))
    assert reviewed[0, 0, False] == {False} and reviewed[0, 0, True] == {True}
    return count


@lru_cache(maxsize=None)
def cover(gap, weeks, personal, common):
    """Try allocations recursively without using the closed-form bound."""
    if weeks == 0:
        return True
    for hours in range(min(gap, personal) + 1):
        rest = gap - hours
        if rest <= common and cover(gap, weeks - 1, personal - hours, common - rest):
            return True
    return False


def check_deadlines():
    count = 0
    for gap, weeks, personal, common in product(range(10), range(15), range(17), range(17)):
        assert cover(gap, weeks, personal, common) == (weeks * gap <= personal + common)
        count += 1
    assert cover(4, 5, 8, 12) and not cover(4, 6, 8, 12)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the checks are enabled.")
    counts = check_rosters(), check_fridays(), check_deadlines()
    assert counts == (15625, 4550, 43350)
    print(f"Passed {counts[0]:,} rosters, {counts[1]:,} Fridays and {counts[2]:,} deadline cases.")
