"""Exploratory scheduling comparison at equal long-run paid check rates."""
import csv
from dataclasses import replace
from fractions import Fraction as F
import sys

from learning import stationary, worlds


def uniform_world(w, checks, repair):
    if w.absence_only:
        raise ValueError("This comparison requires full location feedback")
    uptime = w.r / (w.d + w.r) if repair else F(1)
    u = checks / uptime
    return replace(w, p=u, q=u)


def age_gain(w, u, checks, repair, *, can_decline=False):
    """Uniform minus targeted via the probabilities of no check by each age.

    Work backward conceptually from the score of action j. Conditional on the
    checker clock, each prior working round must have missed independently.
    """
    if w.absence_only:
        raise ValueError("This identity requires full location feedback")
    d = w.d if repair else F(0)
    # Map (working now, count of prior working rounds) to probability.
    law = {(True, 0): 1 - d, (False, 0): d}
    gain = F(0)
    for j in range(w.L):
        # The optional intervention separates following a lead from committing
        # to a payoff-bearing action. The checks and their costs are unchanged.
        score = 2 * (1 - w.m)**j - 1
        if can_decline:
            score = max(score, F(0))
        updated = {}
        for (up, n), weight in law.items():
            extra = (1 - u)**n - (1 - w.p)**n
            gain += weight * extra * score
            prob = 1 - d if up else w.r
            for working, mass in [(True, prob), (False, 1 - prob)]:
                key = (working, n + int(up))
                updated[key] = updated.get(key, F(0)) + weight * mass
        law = updated
    return checks * gain


def comparisons():
    for name, w in worlds():
        if w.absence_only:
            continue
        for arm in ("keep", "repair"):
            repair = arm == "repair"
            a = stationary(w, arm)
            other = uniform_world(w, a.checks, repair)
            b = stationary(other, arm)
            if (a.attempts, a.checks) != (b.attempts, b.checks):
                raise ArithmeticError("Unmatched expected costs")
            delta = b.value(other) - a.value(w)
            if delta != age_gain(w, other.p, a.checks, repair):
                raise ArithmeticError("Mismatch with the action-age identity")
            optional = age_gain(w, other.p, a.checks, repair, can_decline=True)
            yield name, w, arm, a, other, b, delta, optional


def decimal(value):
    return f"{float(value):.9f}"


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario", "L", "arm", "checks_each", "attempts_each",
                     "uniform_probability_exact", "uniform_probability",
                     "targeted_net", "uniform_net", "uniform_minus_targeted",
                     "uniform_minus_targeted_if_can_decline"])
    for name, w, arm, a, other, b, delta, optional in comparisons():
        writer.writerow([name, w.L, arm, decimal(a.checks), decimal(a.attempts),
                         str(other.p), decimal(other.p), decimal(a.value(w)),
                         decimal(b.value(other)), decimal(delta), decimal(optional)])


if __name__ == "__main__":
    main()
