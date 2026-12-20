"""One experimental timing correction. It is not part of the D100 rule."""
from certificate import d100, pack, traces
from local import channels


def report(net, state, j):
    """Lit target counts for each neighbour using currently mature weights."""
    return sorted((old.bit_count(), now.bit_count())
                  for old, now in channels(net, state, j).values())


class PauseRing(d100.M.Net):
    """Each triangle has two neighbours. All decisions use the old state.

    An extra one-bit message from each neighbour makes the effective radius two.
    A pause holds three internal weights, inserts a silent tick and replays the
    preceding singleton. The ordinary counter, history shift and inter-triangle
    learning continue. No node is active on consecutive ticks.
    """
    def __init__(self, n, *, guard=True, messages=True):
        super().__init__(n, [(i, (i + 1) % n) for i in range(n)], **d100.BEST)
        self.guard = guard
        self.messages = messages

    def step(self, state):
        clk, prev, now, inner, _ = state
        new_clk, history, regular, updated, inter = super().step(state)
        activity, weights = list(regular), list(updated)
        for j in range(self.n):
            block = slice(3*j, 3*j+3)
            if max(inner[block]) != 5:
                continue
            if self.guard and sorted(inner[block]) != [0, 2, 5]:
                continue
            counts = sum(prev[block]), sum(now[block])
            if counts == (2, 1):
                if report(self, state, j) != [(1, 1), (1, 1)]:
                    continue
                neighbours = ((j-1) % self.n, (j+1) % self.n)
                if self.messages and not all(report(self, state, a) == [(1, 1), (2, 1)]
                                             for a in neighbours):
                    continue
                activity[block] = (0, 0, 0)
            elif counts == (1, 0):
                activity[block] = prev[block]
            else:
                continue
            weights[block] = inner[block]
        assert not any(a and b for a, b in zip(now, activity))
        return new_clk, history, tuple(activity), tuple(weights), inter


def lean_rows():
    """Seven corrected transitions starting at the original vulnerable phase."""
    steps = traces()
    net = PauseRing(6)
    s = steps['first'][9]
    lines = ['def repairCode : Nat → Data.Code']
    for i in range(8):
        if i == 7:
            assert s == steps['base'][89]
        values = ', '.join(pack(s, j) for j in range(6))
        lines.append(f"  | {i if i < 7 else '_'} => ({s[0]}, {values})")
        s = net.step(s)
    return '\n'.join(lines)
