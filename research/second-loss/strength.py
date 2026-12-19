"""Exploratory extension of D101. Fix the rule before testing new sizes."""
import argparse
from collections import Counter
import json
from pathlib import Path

from check import classify, learned, same_input
from local import channels, contrast, d100, StrengthReceiver


def representatives(n):
    """One nonempty proper subset per rotation/reflection class."""
    for subset in range(1, (1 << n) - 1):
        block = [t for t in range(n) if (subset >> t) & 1]
        images = {sum(1 << ((a + sign * i) % n) for i in block)
                  for a in range(n) for sign in (-1, 1)}
        if min(images) == subset:
            yield block, len(images)


def compare(net, alt, initial, block):
    result = net.settle(net.kill(initial, block))
    assert result[0] == 'cycle'
    cyc = result[1]
    assert len(cyc) == 72 and classify(net, cyc[0]) == 'rotate'
    assert all(ok for _, ok in net.wiring(cyc))
    record = Counter()
    for s in cyc:
        for j in range(net.n):
            probe = net.kill(s, [j])
            record[classify(net, probe) + '_to_' + classify(alt, probe)] += 1
    assert sum(record.values()) == 72 * net.n
    return dict(block=block, outcomes=dict(record))


def ambiguous_histories():
    net = d100.ring(6, **d100.BEST)
    alt = StrengthReceiver(6, net.edges, **d100.BEST)
    start = learned(net, mirror=4)[0]
    rows = []
    for case in same_input():
        s = net.kill(start, case['first'])
        for _ in range(case['wait']):
            s = net.step(s)
        j = case['next_target']
        z = net.kill(s, [j])
        pair = contrast(net, z, j, channels(net, z, j), j + 1, j - 1)
        assert pair is not None
        rows.append(dict(target=j, drive_now=pair[0], drive_to_extra=pair[1],
                         accept_single=pair[0] > pair[1], outcome=classify(alt, z)))
    return rows


def sweep(n):
    net = d100.ring(n, **d100.BEST)
    alt = StrengthReceiver(n, net.edges, **d100.BEST)
    initial = learned(net)[0]
    if n == 6:
        cases = list(representatives(6))
        assert len(cases) == 11 and sum(size for _, size in cases) == 62
    else:
        cases = [(list(range(k)), None) for k in (1, 2, 3, n-1)]
    records = []
    total = Counter()
    for block, count in cases:
        row = compare(net, alt, initial, block)
        if count is not None:
            row['class_size'] = count
        records.append(row)
        total.update(row['outcomes'])
    return dict(probes=sum(total.values()), totals=dict(total), records=records)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--quick', action='store_true')
    mode.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    data = {'two_histories': ambiguous_histories()}
    if not args.quick:
        data['rings'] = {str(n): sweep(n) for n in (6, 5, 7, 9)}
    if args.emit:
        print(json.dumps(data, indent=2, sort_keys=True))
    else:
        saved = json.loads(Path(__file__).with_name('strength.json').read_text(encoding='utf-8'))
        if args.quick:
            saved.pop('rings')
        if data != saved:
            raise SystemExit('Strength replay differs from saved counts')
        print('Strength comparison passed')
