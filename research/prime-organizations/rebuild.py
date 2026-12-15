"""Full-generation transport and changes of shape in DESIGN.md. No simulation draws."""
from collections import Counter
from itertools import combinations
from math import inf, isclose, pi, sin

from polygons import classes, distances, vertices


def side(n):
    return 2 * sin(pi / (2*n))


def travel(x, n, power=2):
    """Energy per delivery, in units of the cost of moving one side."""
    v = vertices(x, n)
    s = side(n)
    return [[(abs(a-b) / s)**power for b in v] for a in v]


def required(cost, lost, slots):
    """Minimum work to replace every missing role, without carrying old bodies."""
    if slots not in (1, 2):
        raise ValueError("one or two slots required")
    lost = frozenset(lost)
    living = frozenset(range(len(cost))) - lost
    if not living:
        return inf
    direct = {i: min(cost[j][i] for j in living) for i in lost}
    best = sum(direct.values())
    if slots == 2:
        for size in range(1, len(lost)):
            for batch in combinations(sorted(lost), size):
                producers = living.union(batch)
                work = sum(direct[i] for i in batch)
                work += sum(min(cost[j][i] for j in producers) for i in lost - producers)
                best = min(work, best)
    return best


def thresholds(x, n, k, slots, block=False, power=2):
    """Minimum transport work for each shock, in common cyclic index order."""
    cost = travel(x, n, power)
    if block:
        shocks = (tuple((start+j) % n for j in range(k)) for start in range(n))
    else:
        shocks = combinations(range(n), k)
    return [required(cost, lost, slots) for lost in shocks]


def profile(values):
    """Round only to group numerically identical levels for the report."""
    return sorted(Counter(round(w, 9) for w in values).items())


def budget(n, k, harvest, body, link, rate=1, power=2):
    """Residual per-cycle energy in side units after all bodies and links."""
    s = side(n)
    return ((n-k)*harvest - n*body - n*s*link) / (rate * s**power)


def covered(work, available):
    return work <= available or isclose(work, available, abs_tol=1e-12, rel_tol=1e-12)


def survives(x, n, shocks, slots, harvest, body, link, rate=1, power=2):
    """Stop at the first missed reconstruction. Harvest never rolls over."""
    cost = travel(x, n, power)
    for shock in shocks:
        lost = frozenset(shock)
        available = budget(n, len(lost), harvest, body, link, rate, power)
        if not covered(required(cost, lost, slots), available):
            return False
    return True


def survival(costs, available, cycles, fixed=False):
    """Uniform shock redrawn in each cycle or held fixed after one draw."""
    success = sum(covered(w, available) for w in costs) / len(costs)
    return success ** (min(1, cycles) if fixed else cycles)


def grouped_flip(n, p):
    """Reverse one regular p-gon of edges."""
    if p < 3 or n % p or n % 2 == 0:
        raise ValueError("use an odd size and a nontrivial divisor")
    return sum(1 << j for j in range(0, n, n//p))


def centered(x, n):
    points = vertices(x, n)
    mean = sum(points) / n
    return [(v - mean) / side(n) for v in points]


def movement(x, y, n):
    """Total squared motion in side units, allowing cyclic matching and either hand."""
    a, b = centered(x, n), centered(y, n)
    best = inf
    for target in (b, [v.conjugate() for v in reversed(b)]):
        for shift in range(n):
            moved = target[shift:] + target[:shift]
            corr = sum(u * v.conjugate() for u, v in zip(a, moved))
            rotation = corr / abs(corr) if corr else 1
            best = min(best, sum(abs(u - rotation*v)**2 for u, v in zip(a, moved)))
    return best


def move_pairs(n=15):
    groups = classes(n)
    flips = distances(groups)
    return sorted((movement(x, y, n), x, y, d) for (x, y), d in flips.items())


def report():
    print("n,mask,losses,shock,slots,power,work_in_side_units,number_of_shocks")
    layouts = [(9, 0), (9, 73)] + [(15, x) for x in classes(15)]
    for n, x in layouts + [(21, 148617), (21, 313747)]:
        for k in (range(1, 4) if n == 9 else (3,)):
            for block in (False, True):
                shock = "block" if block else "subset"
                for slots in (1, 2):
                    for power in (1, 2):
                        for w, count in profile(thresholds(x, n, k, slots, block, power)):
                            print(n, x, k, shock, slots, power, f"{w:.9f}", count, sep=",")


if __name__ == "__main__":
    report()
