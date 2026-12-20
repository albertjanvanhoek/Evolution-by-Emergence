"""Replay the two-node specialization of PR 188 at b43ecbf. Standard library only.

The order of updates matters. Both new activity and new weights read the OLD state.
A state is (p active, q active, p to q strength, q to p strength).
"""
from itertools import product


def step(s, thresholds=(4, 4), gain=2, fade=1, inputs=(0, 0)):
    p, q, pq, qp = s

    def update(w):
        return w + gain if p and q else max(0, w - fade)

    return (inputs[0] + q * qp >= thresholds[0],
            inputs[1] + p * pq >= thresholds[1],
            update(pq), update(qp))


def pulse(length, threshold=4, gain=2, fade=1, steps=6):
    s = (False, False, 0, 0)
    history = [s]
    for t in range(steps):
        u = threshold if t < length else 0
        s = step(s, (threshold, threshold), gain, fade, (u, u))
        history.append(s)
    return history


def replay(levels):
    s = (False, False, 0, 0)
    for u in levels:
        s = step(s, inputs=(u, u))
    return s


def check():
    short, long = pulse(2), pulse(3)
    assert short[3] == (False, False, 4, 4)
    assert long[3] == (True, True, 4, 4)
    assert short[6] == (False, False, 1, 1)
    assert long[6] == (True, True, 10, 10)
    assert not pulse(0)[6][0]
    assert replay([6, 6, 0]) == short[3]
    assert replay([0, 4, 4, 4]) == (True, True, 4, 4)
    assert replay([4, 4, 0, 4]) == (True, True, 3, 3)
    assert replay([0, 4, 4, 4, 0]) == (True, True, 6, 6)
    assert replay([4, 4, 0, 4, 0]) == (False, False, 5, 5)
    assert step((True, False, 4, 4)) == (False, True, 3, 3)
    assert step((True, False, 0, 4)) == (False, False, 0, 3)
    assert step((True, True, 0, 0), inputs=(4, 4)) == (True, True, 2, 2)
    print("step, two inputs, three inputs")
    for t in range(7):
        print(t, short[t], long[t])

    count = 0
    for theta, gain, fade, length in product(range(1, 8), range(5), range(4), range(1, 10)):
        states = pulse(length, theta, gain, fade, length + 4)
        assert states[length][2:] == ((length - 1) * gain,) * 2
        expected = ((length - 1) * gain >= theta,) * 2
        assert all(s[:2] == expected for s in states[length + 1:])
        count += 1
    print(count, "pulse checks")

    count = 0
    for p, q, a, b, tp, tq, gain, fade in product(
            (False, True), (False, True), range(6), range(6),
            range(1, 5), range(1, 5), range(4), range(1, 4)):
        s = (p, q, a, b)
        expected = p and q and a >= tq and b >= tp
        # After at most one update, a failing pair has at most one active node.
        # Thereafter both weights decay to zero within ceil((max(a,b)+gain)/fade).
        horizon = 2 + (max(a, b) + gain + fade - 1) // fade
        for _ in range(horizon):
            s = step(s, (tp, tq), gain, fade)
        assert s[:2] == (expected, expected)
        count += 1
    print(count, "withdrawal checks")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check()
