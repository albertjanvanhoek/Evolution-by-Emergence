"""Test the timing explanation proposed in review of D101. Python 3.10+."""
import argparse
from collections import Counter
import json
from pathlib import Path
from certificate import d100, ROOT
from check import classify, learned, score
from healing import PauseRing, lean_rows

HERE = Path(__file__).resolve().parent
LEAN = ROOT / 'formalization' / 'ebe-model' / 'EbEModel' / 'SecondLoss' / 'Healing.lean'


def pair_directions():
    """Preservation of direction AND relative phase for each direction of loss."""
    net = d100.pair(**d100.BEST)
    kept = Counter()
    table = {}
    for spec in d100.PAIR_STARTS:
        cyc = net.settle(net.start(spec))[1]
        assert len(cyc) == 72
        original = d100.relation(net, cyc)
        row = []
        for j in (0, 1):
            relations = set()
            for s in cyc:
                r = net.settle(net.kill(s, [j]))
                assert r[0] == 'cycle' and net.all_rotate(r[1])
                relations.add(d100.relation(net, r[1]))
            assert len(relations) == 1
            new = relations.pop()
            assert new[0] == original[0]
            row.append(new[1])
        a, b = [delta == original[1] for delta in row]
        kept['both' if a and b else 'first_only' if a else 'second_only' if b else 'neither'] += 1
        # The mirror gives the same offsets in its native orientation.
        old = table.setdefault(str(original[1]), row)
        assert old == row
    assert kept == {'first_only': 6, 'second_only': 6, 'neither': 6}
    return {'preserving_starts': dict(kept), 'phase_after_loss_of_0_or_1': table,
            'probes': len(d100.PAIR_STARTS)*2*72}


def original_agreement(net, erased, target):
    """Exactly D100: zero each incoming bundle once. It may subsequently regrow."""
    answers = []
    for src in ((target-1) % net.n, (target+1) % net.n):
        z = d100.cut_into(net, erased, src, target)
        for _ in range(400):
            z = net.step(z)
        seq = []
        for _ in range(9):
            z = net.step(z)
            seq.append(net.tri(z, target)[0])
        answers.append(seq)
    assert all(any(any(v) for v in q) for q in answers)
    return answers[0] == answers[1]


def measure(net, s, j):
    """A phase marker read BEFORE erasure. Only used on learned rotating cycles."""
    def peak(i):
        frame = net.tri(s, i)
        assert frame in d100.M.ORBSET or frame in d100.M.MIRSET
        return max(frame[1])
    same = peak((j-1) % net.n) == peak((j+1) % net.n)
    erased = net.kill(s, [j])
    agreement = original_agreement(net, erased, j)
    assert same == agreement
    return ('agree_' if agreement else 'disagree_') + classify(net, erased)


def agreement():
    rows = {}
    net = d100.ring(6, **d100.BEST)
    original = learned(net)
    for k in (0, 1, 5):
        cycle = net.settle(net.kill(original[0], range(k)))[1]
        per_site = [Counter(measure(net, s, j) for s in cycle) for j in range(6)]
        rows[str(k)] = {'per_site': per_site, 'total': sum(per_site, Counter())}
    # All D100 starts and targets used by its original agreement test.
    other = Counter()
    for n in (3, 4, 6):
        net = d100.ring(n, **d100.BEST)
        for _, spec in d100.ring_starts(n, n):
            c = net.settle(net.start(spec))[1]
            other[measure(net, c[0], 0)] += 1
    assert rows['1']['total'] == {'agree_rotate': 288, 'disagree_rotate': 96, 'disagree_silent': 48}
    assert other == {'agree_rotate': 21, 'disagree_rotate': 12, 'disagree_silent': 30}
    return {'six_ring_by_first_block_size': rows, 'original_D100': other,
            'agreement_tests_matching_prior_peak_comparison': 3*432 + sum(other.values())}


def alternating():
    """Two directions of the same kind of tie in ONE ring, without rewiring."""
    net = d100.ring(6, **d100.BEST)
    original = net.settle(net.start([(i % 2 * 2, False) for i in range(6)]))[1]
    assert len(original) == 72 and all(ok for _, ok in net.wiring(original))
    tested = {}
    rows = []
    for j in range(6):
        final_cycle = None
        exact = 0
        for p, s in enumerate(original):
            r = net.settle(net.kill(s, [j]))
            assert r[0] == 'cycle' and net.all_rotate(r[1]) and len(r[1]) == 72
            exact += r[1][0] == original[(p+r[2]) % 72]
            key = frozenset(r[1])
            if final_cycle is None:
                final_cycle = key
            assert key == final_cycle
            if key not in tested:
                tested[key] = score(net, r[1])
        failures = tested[final_cycle]
        assert (exact, sum(failures)) == ((72, 0) if j % 2 else (0, 96))
        rows.append(dict(first_target=j, first_trials=72, exact_returns=exact,
                         offsets=d100.ring_offsets(net, r[1]), next_silent_by_target=failures))
    return {'initial_offsets': d100.ring_offsets(net, original), 'distinct_cycles': len(tested),
            'probes_per_distinct_cycle': 432, 'rows': rows}


def matched_replacement():
    """Release back to D100 before any next loss. Compare with time-matched copies."""
    net = d100.ring(6, **d100.BEST)
    base = learned(net)
    _, scar, delay = net.settle(net.kill(base[0], [0]))
    out = {}
    for label in ('triangle_0', 'all_cross_weights'):
        durations = []
        for i, s in enumerate(scar):
            b = base[(i+delay) % 72]
            assert s[0] == b[0] and all(s[k][3:] == b[k][3:] for k in (1, 2, 3))
            if label == 'triangle_0':
                z = b[:4] + (s[4],)
                ref, p = base, i + delay
            else:
                z = s[:4] + (b[4],)
                ref, p = scar, i
            kind, cycle, t = net.settle(z)
            assert kind == 'cycle' and cycle[0] == ref[(p+t) % 72]
            durations.append(t)
        out[label] = {'matches': len(durations), 'ticks': [min(durations), max(durations)],
                      'matches_which': 'original' if label == 'triangle_0' else 'scarred'}
    return out


def returns(rule, cycle, sources, ref_shift=0):
    """Check all coordinates including cross weights, counter and previous activity."""
    summary = Counter()
    times = []
    for i, s in enumerate(sources):
        result = rule.settle(s)
        assert result[0] == 'cycle'
        _, c, t = result
        if c[0] == cycle[(ref_shift+i+t) % 72]:
            assert len(c) == 72 and frozenset(c) == frozenset(cycle)
            summary['exact'] += 1
            times.append(t)
        else:
            summary['other_rotation' if classify(rule, c[0]) == 'rotate' else 'silent'] += 1
    return {'outcomes': summary, 'ticks_to_exact': [min(times), max(times)] if times else None}


def local_tests():
    net = d100.ring(6, **d100.BEST)
    base = learned(net)
    alt = net.settle(net.start([(i % 2 * 2, False) for i in range(6)]))[1]
    rule = PauseRing(6)
    out = {}
    for tag, cycle in [('in_phase', base), ('alternating', alt)]:
        assert all(rule.step(s) == net.step(s) for s in cycle)
        _, altered, delay = net.settle(net.kill(cycle[0], [0]))
        out[tag + '_already_repaired'] = returns(rule, cycle, altered, delay)
        out[tag + '_all_but_one'] = returns(rule, cycle, [net.kill(s, range(5)) for s in cycle])
    for tag, variant in [('no_messages', PauseRing(6, messages=False)),
                         ('weak_guard', PauseRing(6, guard=False))]:
        out[tag + '_in_phase'] = returns(variant, base, [net.kill(s, [0]) for s in base])
        out[tag + '_healthy_alternating'] = returns(variant, alt, alt)
    out['all_targets'] = [returns(rule, base, [net.kill(s, [j]) for s in base]) for j in range(6)]
    for v in out['all_targets']:
        assert v['outcomes'] == {'exact': 72}
    return out


def other_sizes():
    results = {}
    for n in (3, 4, 5, 7, 8, 9, 12):
        ordinary = d100.ring(n, **d100.BEST)
        rule = PauseRing(n)
        cycle = learned(ordinary)
        assert all(rule.step(s) == ordinary.step(s) for s in cycle)
        _, altered, delay = ordinary.settle(ordinary.kill(cycle[0], [0]))
        results[str(n)] = {'already_repaired': returns(rule, cycle, altered, delay),
                           'from_erasure': returns(rule, cycle, [rule.kill(s, [0]) for s in cycle])}
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--quick', action='store_true', help='skip 400-tick comparisons and extra sizes')
    mode.add_argument('--emit', action='store_true')
    mode.add_argument('--rows', action='store_true', help='emit the short Lean certificate')
    args = parser.parse_args()
    if args.rows:
        print(lean_rows())
        return
    if lean_rows() not in LEAN.read_text(encoding='utf-8'):
        raise SystemExit('Healing.lean disagrees with the Python rule')
    data = {'pair': pair_directions(), 'alternating': alternating(),
            'replacement': matched_replacement(), 'local': local_tests()}
    if not args.quick:
        data.update(agreement=agreement(), other_sizes=other_sizes())
    if args.emit:
        print(json.dumps(data, sort_keys=True, indent=2))
    else:
        expected = json.loads((HERE / 'scar.json').read_text(encoding='utf-8'))
        if args.quick:
            expected.pop('agreement')
            expected.pop('other_sizes')
        if data != expected:
            raise SystemExit('D101 scar replay differs from saved counts')
        print('D101 scar tests passed, including the seven-step Lean trace.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()
