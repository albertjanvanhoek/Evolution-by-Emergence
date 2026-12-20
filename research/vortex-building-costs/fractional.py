"""Bounds for fractional upgrades, computed with rational enclosures."""
import argparse
from fractions import Fraction as F
from functools import cache
from network import ZERO, ONE, Cost, build, log_interval, need
from census import HERE, as_csv
from persistence import STAR, H, P, enclose, interval

K = interval(build(STAR, '14'))
T = F(21, 5)
FEE = 3*H
START = F(210514, 1000000)  # Deliberately gives the competing policies a head start
END = (1/(P-FEE)-1)/3
FREE_END = (1/P-1)/3
GRID = 1024
SCALE = 10**12
ROUTE = tuple(map(F, ('0.21051', '0.2306', '0.2523', '0.2758', '0.3011',
                      '0.3282', '0.3571', '0.3877', '0.4202')))


def saving(u):
    return 3*u/(1+3*u)


def rate(u):
    return saving(u)-FEE


def grid(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


@cache
def work(u, alpha=ONE):
    """Cumulative work at the symmetric frontier with discount fraction alpha."""
    need(isinstance(u, F) and 0 <= u <= F(1,2))
    material = F(3,2)*u/(1-u)
    # Split the log terms to keep the series fast and the enclosures narrow.
    base = log_interval(1/(1-u), 36)
    common = log_interval(1+3*u, 36)
    separate = log_interval(1+u, 36)
    return tuple(material + 3*x + alpha*y + 3*(1-alpha)*z
                 for x, y, z in zip(base, common, separate))


def time_range(a, b, v, alpha=ONE):
    lo, hi = work(a, alpha)
    end_lo, end_hi = work(b, alpha)
    need(v > 0 and end_lo > hi)
    return (end_lo-hi)/v, (end_hi-lo)/v


def bypass():
    # Stand-alone pricing, two full spokes plus one half.
    c = interval(Cost(F(1,4), F(2)))
    result = tuple(x/(F(1,3)-H)+y/(F(1,2)-2*H) for x,y in zip(K,c))
    need(result[1] < F(737,100) and F(3,7)+FEE < P)
    return result


def continuous_bounds():
    """Lower sums for all competitors, with free upkeep and arbitrary banking."""
    out = []
    for j in range(11):
        alpha = F(j,10)
        a = F(201+j,1000)
        need(work(a, alpha)[0] > K[1])
        u = grid(a, FREE_END, 32)
        # Each earnings interval is priced at its most favourable (right) end.
        block = [time_range(x, y, saving(y), alpha) for x,y in zip(u,u[1:])]
        lower = sum(r[0] for r in block)
        upper = sum(r[1] for r in block)  # upper bound on the SUM, not on optimum
        if j in (0,1):
            need(lower > T)
        if j == 10:
            need(lower/T > F(893,1000))
        out.append(dict(feedback=alpha, start_u=a,
                        time_lower=enclose((lower,upper))[0],
                        reinvestment_lower=enclose((lower/T,upper/T))[0]))
    return out


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def relaxed(n=GRID, stages=7):
    """Lower bounds, in integer ticks of 1/SCALE. No sampling of strategies."""
    need(START > ROUTE[0] and END == F(223,531) and FREE_END == F(11,27))
    need(work(START)[0] > K[1] and rate(ROUTE[0]) > F(3,8))
    us = grid(START, END, n)
    wl, wh, v = [], [], []
    for u in us:
        lo, hi = work(u)
        wl.append(floor(lo*SCALE))
        wh.append(ceil(hi*SCALE))
        v.append(ceil(rate(u)*SCALE))
    need(all(wl[i+1] > wh[i] and v[i+1] > v[i] > 0 for i in range(n)))
    # Prefix i gets the rate of grid point i+1. Rounding a continuous
    # switch down in WORK moves the higher rate earlier. See FRACTIONAL.md.
    previous = [0] + [10**30]*n
    lows = []
    for _ in range(stages):
        current = previous.copy()  # at most this many stages
        for i in range(n):
            cost_before = previous[i]
            if cost_before >= 10**30:
                continue
            start_work, velocity = wh[i], v[i+1]
            for j in range(i+1, n+1):
                ticks = (wl[j]-start_work)*SCALE//velocity
                candidate = cost_before + ticks
                if candidate < current[j]:
                    current[j] = candidate
        previous = current
        lows.append(F(current[n], SCALE))
    return lows


def construct():
    need(work(ROUTE[0])[1] <= K[0] and ROUTE[-1] >= END)
    low = high = ZERO
    rows = []
    for n, (x, y) in enumerate(zip(ROUTE, ROUTE[1:]), 1):
        need(rate(y) > rate(x) > 0)
        lo, hi = time_range(x, y, rate(x))
        low += lo
        high += hi
        rows.append(dict(stage=n, earn_at=x, build_to=y, net_rate=rate(x),
                         duration_upper=enclose((lo,hi))[1],
                         finish_upper=enclose((low,high))[1]))
    need(high < T and len(rows) == 8)
    return rows, (low, high)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    print('Bypass at 7.37:', enclose(bypass()))
    bounds = continuous_bounds()
    print('First, second and last feedback rows:', bounds[0], bounds[1], bounds[-1])
    rows, times = construct()
    print('Eight stages:', enclose(times))
    lower = relaxed()
    need(lower[-1] > T)
    dp = [dict(stages=i+1, grid=GRID, lower=enclose((v,v))[0])
          for i,v in enumerate(lower)]
    print(as_csv(dp), end='')
    for name, data in [('schedule.csv', rows), ('feedback.csv', bounds),
                       ('stages.csv', dp)]:
        path = HERE / name
        expected = as_csv(data).encode()
        if args.write:
            path.write_bytes(expected)
        else:
            need(expected == path.read_bytes(), name)


if __name__ == '__main__':
    main()
