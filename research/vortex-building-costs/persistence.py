"""Post-search solvency theorem checks. Fractions and rigorous log enclosures."""
import argparse
from fractions import Fraction as F
from itertools import combinations, permutations
from network import (EDGES, ZERO, ONE, BASE, Cost, build, log_interval,
                     need, resistance)
from census import HERE, as_csv

STAR = frozenset(['01', '02', '03', '04'])
ADD = tuple(sorted(set(EDGES)-STAR))
SPOKES = frozenset(['14', '24', '34'])
H = F(1, 400)
P = F(9, 20)
DELTA = F(1, 100)
# slot numbers are zero-based. "cash" omits the latest edge in pricing
# service before that purchase, "price" omits it in pricing that purchase.
ARMS = ('full', 'price2', 'cash2', 'price3', 'cash3', 'all_prices', 'free_full')


def interval(c):
    lo, hi = log_interval(c.r, 36)
    return c.a + lo, c.a + hi


def duration(costs, rates, opening):
    """Minimum service time before purchases, accounting for early banking.

    The first item consumes the opening grant except for a small optional
    remainder. In this application the remainder never covers the next item.
    None denotes an unfinanceable route.
    """
    need(len(costs) == len(rates) and len(costs) >= 2)
    need(costs[0] == opening[0] and ZERO <= opening[1] <= DELTA*2)
    need(rates[0] == 0)
    lo = hi = best = ZERO
    for i in range(1, len(costs)):
        best = max(best, rates[i])
        if best == 0:
            return None
        a, b = interval(costs[i])
        remainder = opening[1] if i == 1 else ZERO
        need(a > remainder)
        lo += (a-remainder) / best
        hi += (b-remainder) / best
    return lo, hi


def schedules(order, arm, old, extra, h=H):
    g = previous = STAR
    costs, rates = [], []
    for i, e in enumerate(order):
        construction = (STAR if arm == 'all_prices' else previous
                        if arm == 'price'+str(i+1) else g)
        service = previous if arm == 'cash'+str(i+1) else g
        fee = h if arm == 'full' else ZERO
        costs.append(build(construction, e, old))
        rates.append(ONE - resistance(service) - i*fee)
        previous, g = g, g | {e}
    return duration(costs, rates, (build(STAR, '14', old), extra))


def check_all_states():
    """Cover every retained subset, including after any number of deletions."""
    counts = [0]*7
    rmin = {}
    never_viable = []
    for k in range(7):
        for selected in combinations(ADD, k):
            g = STAR | set(selected)
            counts[k] += 1
            if not SPOKES <= g:
                never_viable.append(resistance(g))
                need(resistance(g) > P)
            else:
                need(resistance(g) == F(2, 5))
            need(ONE-resistance(g) <= F(3, 5))
            if k <= 1:
                need(ONE-resistance(g) <= F(1, 3))
            if k < 6:
                rmin[k] = min(rmin.get(k, F(10)),
                              min(resistance(g, e) for e in ADD if e not in g))
    need(min(never_viable) == F(7, 15))
    need([rmin[k] for k in range(3)] == [F(2), F(5, 3), ONE])
    need(min(rmin.values()) == F(2, 3))
    need(sum(counts) == 64 and len(never_viable) == 56)
    need(F(2, 5)+3*H < P)
    return rmin


def minimum(res):
    finite = [r for r in res if r is not None]
    if not finite:
        return None
    return min(r[0] for r in finite), min(r[1] for r in finite)


def enclose(x):
    """Print outward-rounded bounds to 10 decimal places."""
    def fmt(n):
        return f'{n//10**10}.{n%10**10:010d}'
    if x is None:
        return 'unreachable', 'unreachable'
    lo, hi = x
    need(0 <= lo <= hi and hi-lo < F(1, 10**15))
    return fmt((lo*10**10)//1), fmt(-((-hi*10**10)//1))


def prove(old, rmin):
    protocol = 'old' if old else 'incremental'
    deadline = F(107, 10) if old else F(737, 100)
    a, b, c = [build(STAR | set(['14', '24'][:i]), e, old)
               for i, e in enumerate(['14', '24', '34'])]
    # For T <= 5b and a grant up to a+.01, funds cannot cover four
    # purchases. This gives away all upkeep and allows free deletion.
    def lower_price(r):
        return (BASE+r) if old else interval(Cost(BASE, 1+r))[0]
    fourth_needed = lower_price(rmin[2])+lower_price(min(rmin.values()))
    fourth_available = F(3, 5)*(2*interval(b)[1]+3*DELTA)
    need(fourth_needed > fourth_available)
    orders = [order for order in permutations(ADD, 3)
              if resistance(STAR | set(order)) <= P]
    need(len(orders) == 6 and all(set(o) == SPOKES for o in orders))
    rows = []
    for extra in (ZERO, DELTA):
        for arm in ARMS:
            times = [schedules(o, arm, old, extra) for o in orders]
            need(all(t == times[0] for t in times))
            time = minimum(times)
            if arm == 'cash2':
                need(time is None)
            else:
                need(time is not None)
                if arm in ('full', 'free_full'):
                    need(time[1] < deadline)
                else:
                    need(deadline < time[0])
            lo, hi = enclose(time)
            rows.append(dict(protocol=protocol, extra_grant=extra, arm=arm,
                             three_step_lo=lo, three_step_hi=hi, cut=deadline,
                             survives=int(time is not None and time[1] <= deadline)))
    # Closed-form endpoints and adverse cases.
    t_full = schedules(orders[0], 'full', old, ZERO)
    t_price3 = schedules(orders[0], 'price3', old, ZERO)
    need(t_full[1] < 5*interval(b)[0])
    need(t_price3 == tuple(5*x for x in interval(b)))
    need(interval(a)[0] > interval(b)[1] and interval(b)[0] > interval(c)[1])
    if not old:
        need(schedules(orders[0], 'price3', old, 2*DELTA)[1] < deadline)
        need(schedules(orders[0], 'full', old, ZERO, F(1, 100))[0] > t_price3[1])
    print(protocol, 'fourth cost remaining above a+b >=',
          enclose((fourth_needed, fourth_needed))[0], 'vs available <=',
          enclose((fourth_available, fourth_available))[1])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    rmin = check_all_states()
    rows = prove(False, rmin) + prove(True, rmin)
    output = as_csv(rows)
    file = HERE / 'survival.csv'
    if args.write:
        file.write_bytes(output.encode())
    else:
        need(file.read_bytes() == output.encode())
    print(output, end='')


if __name__ == '__main__':
    main()
