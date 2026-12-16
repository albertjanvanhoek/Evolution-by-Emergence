"""Finite-state viability and maximum cycle mean. No batch rule assumed."""
from collections import deque
from dataclasses import dataclass
from fractions import Fraction


@dataclass
class Solution:
    viable: set
    rate: Fraction | None
    witness: list
    potential: dict

    def tolerance(self, state):
        """Guaranteed whole-unit loss in either one store, with recovery allowed."""
        x, y = state
        if state not in self.viable:
            return -1
        for loss in range(1, min(x, y)+1):
            if (x-loss, y) not in self.viable or (x, y-loss) not in self.viable:
                return loss-1
        raise AssertionError("A zero store cannot continue")


def living_graph(design, permitted=None):
    """Delete doomed states until every remaining vertex has a successor."""
    edges = {}
    for state in design.states():
        if permitted is not None and state not in permitted:
            continue
        outgoing = []
        for act in design.actions(state):
            target, work = design.step(state, act)
            if min(target) > 0 and (permitted is None or target in permitted):
                outgoing.append((target, act, work))
        edges[state] = outgoing
    return prune(edges)


def prune(edges):
    while True:
        doomed = {s for s, moves in edges.items() if not moves}
        if not doomed:
            return edges
        edges = {s: [m for m in moves if m[0] not in doomed]
                 for s, moves in edges.items() if s not in doomed}


def shortest_cycle(tight):
    """Breadth-first search from each possible starting point, with pruning."""
    best = []
    for root in tight:
        pred = {root: None}
        distance = {root: 0}
        queue = deque([root])
        while queue:
            s = queue.popleft()
            if best and distance[s]+1 >= len(best):
                break
            for t, act, w in tight[s]:
                step = (s, act, t, w)
                if t == root:
                    path = [step]
                    while s != root:
                        path.append(pred[s])
                        s = pred[s][0]
                    best = path[::-1]
                    if len(best) == 1:
                        return best
                    queue.clear()
                    break
                if t not in pred:
                    pred[t] = step
                    distance[t] = distance[s]+1
                    queue.append(t)
    return best


def solve(design, permitted=None):
    edges = living_graph(design, permitted)
    n = len(edges)
    if not n:
        return Solution(set(), None, [], {})
    # Longest walks with exactly k steps starting anywhere, ending at v.
    idx = {s: i for i, s in enumerate(edges)}
    arcs = [(idx[s], idx[t], w) for s, moves in edges.items() for t, _, w in moves]
    history = [[0]*n]
    for _ in range(n):
        old = history[-1]
        new = [-1]*n
        for i, j, w in arcs:
            if old[i] >= 0 and old[i]+w > new[j]:
                new[j] = old[i]+w
        history.append(new)

    # Karp's cycle-mean formula with sign reversed. Check a certificate
    # directly below, including for disconnected and transient states.
    def candidate(i):
        num, den = history[n][i], n
        for k in range(1, n):
            if history[k][i] < 0:
                continue
            diff = history[n][i] - history[k][i]
            if diff*den < num*(n-k):
                num, den = diff, n-k
        return Fraction(num, den)

    rate = max(candidate(i) for i in range(n) if history[n][i] >= 0)
    p, d = rate.numerator, rate.denominator
    potential = {s: max(history[k][i]*d - k*p for k in range(n) if history[k][i] >= 0)
                 for s, i in idx.items()}
    tight = {s: [] for s in edges}
    for s, moves in edges.items():
        for t, act, w in moves:
            difference = potential[t] - potential[s] - (w*d - p)
            if difference < 0:
                raise ArithmeticError("Invalid upper certificate")
            if difference == 0:
                tight[s].append((t, act, w))
    witness = shortest_cycle(tight)
    if not witness or sum(step[3] for step in witness)*d != p*len(witness):
        raise ArithmeticError("No matching lower certificate")
    return Solution(set(edges), rate, witness, potential)
