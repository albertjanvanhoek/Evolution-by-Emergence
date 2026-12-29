"""Numbers in research/shared-blind-spot/README.md. Standard library only.

    python research/shared-blind-spot/check.py

The setting. A text holds N errors. A share `s` of them is hidden from the one
source that all k reviewers rely on, so no reviewer can find those. Each
reviewer finds any other error with chance p, independently of the rest.
An outsider does not rely on that source and finds any error with chance q.

Part 1 is exact (fractions). Part 2 draws one large seeded sample from the same
setting as a check on the formulas. The rates are invented; nothing here is
measured on real reviewers.
"""

from fractions import Fraction as F
from itertools import product
import random


def group_share(p, k):
    """Share of the findable errors that at least one of k reviewers finds."""
    return 1 - (1 - p) ** k


def overlap_total(N, s, p):
    """What two reviewers' overlap suggests as the total: n1 * n2 / both."""
    n1 = n2 = N * (1 - s) * p
    both = N * (1 - s) * p * p
    return n1 * n2 / both


def known_share(s, p, k, q, r):
    """Of the outsider's finds, the share that the group already had.

    q: the outsider's chance on errors the shared source can see
    r: the outsider's chance on errors hidden from the shared source
    """
    known = (1 - s) * q * group_share(p, k)
    return known / ((1 - s) * q + s * r)


def team_with_outsider(s, p, k, q):
    """Share of all errors found by k reviewers and one outsider together."""
    return (1 - s) * (1 - (1 - p) ** k * (1 - q)) + s * q


def main():
    N, s, p, k, q = 1000, F(1, 5), F(3, 5), 3, F(3, 10)

    # Part 1: exact.
    seen = group_share(p, k)
    true = (1 - s) * seen
    print("three reviewers, one source")
    print(f"  errors found by the group        {float(N * true):.0f} of {N}")
    print(f"  total suggested by their overlap {float(overlap_total(N, s, p)):.0f}")
    print(f"  coverage they would report       {float(seen):.1%}")
    print(f"  coverage they really have        {float(true):.1%}")
    print("one outsider")
    print(f"  finds                            {float(N * q):.0f}")
    print(f"  already known to the group       {float(known_share(s, p, k, q, q)):.1%}")
    print(f"  if it half shares the blind spot {float(known_share(s, p, k, q, q / 2)):.1%}")
    print(f"  if it shares it completely       {float(known_share(s, p, k, q, F(0))):.1%}")

    before = team_with_outsider(s, p, k, q)
    after = (1 - s) * group_share(p, k + 1)
    print("swap the outsider for a fourth reviewer of the same kind")
    print(f"  coverage suggested by overlap    {float(seen):.1%} -> {float(group_share(p, k + 1)):.1%}")
    print(f"  share of errors really found     {float(before):.1%} -> {float(after):.1%}")

    # The statements in the note, over a grid of rates.
    rates = [F(i, 10) for i in range(1, 10)]
    for s_, p_, q_ in product(rates, rates, rates):
        # With enough of them, any outsider is worth more than one more copy.
        assert any(team_with_outsider(s_, p_, n, q_) > (1 - s_) * group_share(p_, n + 1)
                   for n in range(1, 200))
        for k_ in range(2, 6):
            # Overlap never sees the hidden share, whatever the reviewers' rate.
            assert overlap_total(N, s_, p_) == N * (1 - s_)
            # The outsider reads off the true coverage, however weak it is.
            assert known_share(s_, p_, k_, q_, q_) == (1 - s_) * group_share(p_, k_)
            # The swap loses errors exactly when s*q exceeds this gain, and the
            # gain shrinks to nothing as reviewers of the same kind are added.
            loss = team_with_outsider(s_, p_, k_, q_) - (1 - s_) * group_share(p_, k_ + 1)
            gain = (1 - s_) * (1 - p_) ** k_ * (p_ - q_)
            assert loss == s_ * q_ - gain
            # Sharing part of the blind spot makes the reading too optimistic.
            last = known_share(s_, p_, k_, q_, q_)
            for step in range(9, -1, -1):
                now = known_share(s_, p_, k_, q_, q_ * F(step, 10))
                assert now > last
                last = now
            assert last == group_share(p_, k_)

    # Part 2: one seeded sample, large enough to compare with part 1.
    rng = random.Random(20261229)
    M = 400_000
    found = known = new = n1 = n2 = both = 0
    for _ in range(M):
        hidden = rng.random() < s
        finds = [(not hidden) and rng.random() < p for _ in range(k)]
        outsider = rng.random() < q
        n1 += finds[0]
        n2 += finds[1]
        both += finds[0] and finds[1]
        found += any(finds)
        known += outsider and any(finds)
        new += outsider and not any(finds)
    assert abs(n1 * n2 / both / M - float(1 - s)) < 0.005
    assert abs(found / M - float(true)) < 0.005
    assert abs(known / (known + new) - float(true)) < 0.005
    print("all checks passed")


if __name__ == "__main__":
    main()
