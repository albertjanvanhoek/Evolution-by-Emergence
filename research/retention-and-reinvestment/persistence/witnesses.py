"""Replay concrete D67 policies on all 4,096 length-12 input sequences.

These checks supplement the proofs. The policies decide when to read, keep
and replace a bit from the round number alone. They never see the truth
except by purchasing a reading. The environment checks each answer.
"""
from fractions import Fraction as F
from itertools import product


def schedule(name, t):
    """Return whether to recalibrate now and whether to write the current result."""
    if name == "independent":
        return t % 4 == 0, False
    if name == "reset":
        return t % 12 == 0, t % 12 != 11
    if name == "alternating":
        return t == 0, t % 2 == 0
    if name == "roll":
        return t == 0, True
    raise ValueError(name)


def replay(bits, name, income, opening):
    memory = None
    age = 0  # public schedule, carries no observations
    work = absolute = cheap = dependent = 0
    for t, truth in enumerate(bits):
        calibrate, update = schedule(name, t)
        cost = int(memory is not None)
        if calibrate:
            current = bits[t]  # pay for the one absolute reading
            cost += 8
            absolute += 1
        else:
            if memory is None:
                raise AssertionError("missing anchor")
            current = memory
            for i in range(t - age + 1, t + 1):
                current ^= bits[i] ^ bits[i - 1]  # one relative reading
                cost += 1

        work += cost
        cheap += int(cost == 2)
        if current != truth or opening + (t + 1)*income < work:
            raise AssertionError((name, t + 1, current, truth, work))

        end = t + 1 == len(bits) or schedule(name, t + 1)[0]
        if end:
            memory, age = None, 0
        elif calibrate or update:
            memory, age = current, 1
            dependent += int(not calibrate)
        else:
            age += 1

    if cheap > absolute + dependent or work < 3*len(bits) + 4*absolute - dependent:
        raise AssertionError("counting bound")
    return work, absolute, cheap, dependent


def check_witnesses():
    # Name, income, reserve, (total work, direct rounds, cheap rounds, dependent writes).
    cases = [
        ("independent", F(17, 4), F(15, 4), (51, 3, 3, 0)),
        ("roll", 2, 6, (30, 1, 11, 10)),
        ("reset", F(5, 2), F(11, 2), (30, 1, 11, 10)),
        ("alternating", F(5, 2), F(11, 2), (35, 1, 6, 5)),
    ]
    for name, income, opening, expected in cases:
        for bits in product((0, 1), repeat=12):
            actual = replay(bits, name, income, opening)
            if actual != expected:
                raise AssertionError((name, bits, actual, expected))
        print(f"{name}: all 4096 histories served, work / direct / cheap / updates = {expected}")


if __name__ == "__main__":
    check_witnesses()
