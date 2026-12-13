"""Bounds for the paid transfer result. All decisions use exact rational tests."""
import argparse
from fractions import Fraction as F
from census import HERE, as_csv
from network import Cost, ZERO, ONE, need, det
from persistence import H, STAR, P, interval
from fractional import (START, K, END, ROUTE, T, FEE, rate, work, grid, time_range)

B = F(1, 4)
TARGET = F(11, 100)
CAP = F(9, 19)
SCALE = 10**8


def lower_times():
    """Relax all switches, and then also cap net revenue at 9/19."""
    need(work(START)[0] > K[1])
    points = grid(START, END, 1024)
    for cap, minimum in [(ONE, F(409,100)), (CAP, T)]:
        low = sum(int(time_range(x, y, min(cap,rate(y)))[0]*10**12)
                  for x,y in zip(points,points[1:])) * F(1,10**12)
        need(low > minimum)
        print('Time lower bound with cap', cap, 'in billionths:', int(low*10**9))


def universal():
    # 04 resistance if one spoke has size 1/4 and all other edges are full.
    weak = F(2,5) + F(3,4)*F(1,25)/(1-F(3,4)*F(2,5))
    need(weak == F(31,70) and weak > P-FEE)
    # Minimum extra cost per unit lateral conductance in the accumulated graph.
    penalty = F(1,2) + F(2,3)*interval(Cost(ZERO,F(5,2)))[0] - 4*F(3,10)**2
    need(penalty > F(74,100))
    extra = F(3,5)*(T-F(409,100))
    need(extra == F(66,1000) and extra/penalty < F(9,100) < TARGET)
    # Any q > .9 forces this much on each pair of spokes.
    need(CAP == F(9,10)/(1+F(9,10)))
    need(F(9,10)-F(1,2)-F(9,100)/4 > F(3,8))
    R = 2-F(3,8)/(1+F(3,8))
    need(R == F(19,11))
    start = interval(Cost(H+TARGET/2, 1+2*TARGET))[0]
    end = interval(Cost(7*H+TARGET/2, 1+R*TARGET))[1]
    need(start > F(256,1000) > B > F(247,1000) > end)
    print('Base probe cost > 0.256. At high margin, probe cost < 0.247.')


def resist(u, t, pair):
    """Minors computed directly on the weighted graph, independent of the formula."""
    L = [[ZERO]*5 for _ in range(5)]
    for edges, x in [(sorted(STAR),ONE), (['14','24','34'],u/(1-u)), (['12'],t)]:
        for e in edges:
            i,j = map(int,e)
            L[i][i] += x
            L[j][j] += x
            L[i][j] -= x
            L[j][i] -= x
    def minor(removed):
        keep = [i for i in range(5) if i not in removed]
        return det([[L[i][j] for j in keep] for i in keep])
    return minor(list(map(int,pair)))/minor([0])


def probe(u,t):
    return Cost((FEE if u else ZERO)+H+t/2, 1+2*(1-u)*t)


def limits():
    rows = []
    previous = ZERO
    for i, u in enumerate((ZERO,)+ROUTE):
        # The added lateral edge has no benefit on service, even at full size.
        need(resist(u,ZERO,'12') == 2*(1-u))
        for t in (ZERO,TARGET,ONE):
            need(resist(u,t,'04') == 1/(1+3*u))
        low, high = 0, SCALE
        while high-low > 1:
            mid = (high+low)//2
            if probe(u,F(mid,SCALE)).less(Cost(B)):
                low = mid
            else:
                high = mid
        a,b = F(low,SCALE), F(high,SCALE)
        need(interval(probe(u,a))[1] < B < interval(probe(u,b))[0])
        need(previous < a < b < ONE)
        previous = b
        def display(n):
            return f'0.{n:08d}'
        rows.append(dict(state=i, u=u, budget=B, lower=display(low), upper=display(high)))
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    lower_times()
    universal()
    data = as_csv(limits()).encode()
    file = HERE / 'transfer.csv'
    if args.write:
        file.write_bytes(data)
    else:
        need(file.read_bytes() == data)
    print(data.decode(), end='')
