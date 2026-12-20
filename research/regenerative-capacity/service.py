"""Follow-up. A shared service paid from surplus and a one-loss constraint."""
from fractions import Fraction as F
from pathlib import Path
import sys

from optimizer import living_graph, prune, shortest_cycle, solve
from renewal import cycle, MAX_BATCH, minimal
from run import save, witness_text

COSTS = (F(0), *(F(q-1, q) for q in range(2, 8)), F(1))


def with_service(pair, cost, wait):
    """C's balance is in units of 1/denominator. Pay, then cap the balance."""
    p, d = cost.numerator, cost.denominator
    edges = {}
    for (x, y), offers in pair.items():
        for cash in range(wait*p+1):
            moves = []
            for (u, v), act, work in offers:
                remaining = cash+d*work-p
                if remaining >= 0:
                    kept = min(remaining, wait*p)
                    moves.append(((u, v, kept), act, remaining-kept))
            edges[x, y, cash] = moves
    return prune(edges)


def service_rows():
    design = minimal(6)
    pair = living_graph(design)
    for cost in COSTS:
        for h in range(7):
            graph = with_service(pair, cost, h)
            witness = shortest_cycle(graph)
            text = " ".join(f"{x}/{y}/{F(c, cost.denominator)}:{a}/{b}"
                            for (x, y, c), (a, b), _, _ in witness)
            yield dict(cost=cost, bills_held=h, capacity=h*cost,
                       viable_states=len(graph), full_zero_credit=int((*design.full, 0) in graph),
                       shortest=len(witness) or None, witness=text)


def protected_rows():
    for q in range(1, MAX_BATCH+1):
        design = minimal(q)
        plain = solve(design)
        admitted = {s: plain.tolerance(s) for s in plain.viable}
        minimum = min(admitted[s] for s, *_ in cycle(q))
        for loss in range(plain.tolerance(design.full)+1):
            allowed = {s for s, margin in admitted.items() if margin >= loss}
            safe = solve(design, allowed)
            yield dict(q=q, loss=loss, full_margin=plain.tolerance(design.full),
                       ordinary_cycle_margin=minimum, safe_states=len(safe.viable),
                       work=safe.rate, period=len(safe.witness) or None,
                       witness=witness_text(safe.witness))


def produce(out):
    out.mkdir(exist_ok=True, parents=True)
    save(out / "service.csv", service_rows())
    save(out / "protection.csv", protected_rows())


if __name__ == "__main__":
    produce(Path(sys.argv[1]))
