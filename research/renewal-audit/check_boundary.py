"""Finite check of the gain and fade calculation in SUPPORT.md.

Verify the algebra with a full directed matrix. This supplements the direct
Lean replay of gain 2, fades 1 and 2. Python 3.10+, standard library.
"""
from itertools import product


def check(gain, fade):
    nodes = range(4)
    threshold = 2 * gain
    active = [False] * 4
    weights = [[0] * 4 for _ in nodes]
    d = max(0, gain - fade)
    meeting = 3 + 2 * ((gain + d - 1) // d) if d else None
    stop = meeting + 4 if meeting else 40
    for t in range(stop):
        together = active[0] and active[1]
        assert together == (meeting is not None and t >= meeting)
        ready = together and min(weights[0][1], weights[1][0]) >= threshold
        assert ready == (meeting is not None and t >= meeting + 2)
        if t >= 3 and (meeting is None or t < meeting):
            k, odd = divmod(t - 3, 2)
            assert active == [bool(odd), not odd, True, True]
            assert weights[0][1] == weights[1][0] == 0
            high = gain + k * d
            assert weights[0][2] == weights[0][3] == ((k + 1) * d if odd else high)
            assert weights[1][2] == weights[1][3] == (high if odd else k * d)

        pulse = ("CD", "ACD", "BCD")[t] if t < 3 else ""
        external = [threshold if node in pulse else 0 for node in "ABCD"]
        new_active = [
            external[j] + sum(weights[i][j] for i in nodes if active[i]) >= threshold
            for j in nodes
        ]
        for i, j in product(nodes, repeat=2):
            if i != j:
                delta = gain if active[i] and active[j] else -fade
                weights[i][j] = max(0, weights[i][j] + delta)
        active = new_active


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for g, f in product(range(1, 33), range(41)):
        check(g, f)
    print("1,312 parameter settings passed")
