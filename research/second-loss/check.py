"""D101. Two losses on cycles learned by D100. Standard library only."""
import argparse
from collections import Counter
import json
from pathlib import Path
from certificate import d100, mute_once, traces
from local import channels, Receiver

HERE = Path(__file__).resolve().parent
SIZES = (3, 4, 6, 8, 12)


def classify(net, s):
    """Use exact recurrence. Refuse to call overflow, timeout or other cycles a death."""
    r = net.settle(s)
    assert r[0] == 'cycle', r[0]
    cycle = r[1]
    if all(not any(u[2]) for u in cycle):
        return 'silent'
    assert len(cycle) == 72
    for j in range(net.n):
        start = net.tri(cycle[0], j)
        orb = d100.M.ORB if start in d100.M.ORBSET else d100.M.MIRORB
        phase = orb.index(start)
        assert all(net.tri(u, j) == orb[(phase + t) % 9] for t, u in enumerate(cycle))
    return 'rotate'


def learned(net, mirror=None):
    s = net.start([(0, j == mirror) for j in range(net.n)])
    assert not any(s[4])
    result = net.settle(s)
    assert result[0] == 'cycle' and result[2] == 73
    cyc = result[1]
    assert len(cyc) == 72 and all(ok for _, ok in net.wiring(cyc))
    return cyc


def cycle_after(net, initial, lost):
    """At each possible first-loss time, compare the *complete* returning cycle."""
    same = None
    times = []
    for s in initial:
        result = net.settle(net.kill(s, lost))
        assert result[0] == 'cycle'
        cyc, t = result[1:]
        times.append(t)
        if same is None:
            same = frozenset(cyc)
            reference = cyc
            assert len(same) == 72 and classify(net, cyc[0]) == 'rotate'
            assert all(ok for _, ok in net.wiring(cyc))
        assert same == frozenset(cyc)
    return reference, min(times), max(times)


def score(net, cyc):
    """Return exact counts of silent outcomes by target. Every other case must rotate."""
    return [sum(classify(net, net.kill(s, [j])) == 'silent' for s in cyc)
            for j in range(net.n)]


def series(n):
    net = d100.ring(n, **d100.BEST)
    base = learned(net)
    control = score(net, base)
    assert control == [0] * n
    records = {'initial_cycle_silent_by_target': control, 'probes_per_cycle': 72 * n}
    for size in (1, n-1):
        block = list(range(size))
        cyc, lo, hi = cycle_after(net, base, block)
        per_site = score(net, cyc)
        if size == 1:
            assert per_site == [24 if j in (1, n-1) else 0 for j in range(n)]
        row = dict(first_block=block, all_first_phases_reach_one_cycle=72,
                   ticks_to_cycle=[lo, hi], offsets=d100.ring_offsets(net, cyc),
                   silent_by_target=per_site, silent=sum(per_site),
                   rotate=72*n-sum(per_site))
        if n == 6:
            # Switch rule only at the second erasure. It stays enabled from then on.
            local = Receiver(n, net.edges, **d100.BEST)
            row['local_silent_by_target'] = score(local, cyc)
        records['after_' + str(size)] = row
    return records


def six_controls():
    net = d100.ring(6, **d100.BEST)
    base = learned(net)
    _, repaired, offset = net.settle(net.kill(base[0], [0]))
    assert offset == 8
    totals = {}
    failed_at = Counter()
    for i, s in enumerate(repaired):
        b = base[(i+offset) % 72]
        assert s[0] == b[0] and all(s[q][3:] == b[q][3:] for q in (1, 2, 3))
        assert all((u >= net.Tc) == (v >= net.Tc) for u, v in zip(s[4], b[4]))
        z = net.kill(s, [1])
        trials = {
            'intact_control': net.kill(b, [1]),
            'repaired': z,
            'replace_cross_weights': z[:4] + (b[4],),
            'replace_triangle_0_state': net.kill(b[:4] + (s[4],), [1]),
            'mute_0_to_1_now': mute_once(net, z, 0, 1),
            'mute_0_to_1_one_tick_later': mute_once(net, net.step(z), 0, 1),
            'mute_2_to_1_now': mute_once(net, z, 2, 1),
        }
        for label, state in trials.items():
            result = classify(net, state)
            totals.setdefault(label, Counter())[result] += 1
            if label == 'repaired' and result == 'silent':
                failed_at[d100.M.ORB.index(net.tri(s, 1))] += 1
    assert failed_at == {1: 8, 4: 8, 7: 8}
    assert totals['mute_0_to_1_now']['rotate'] == 72
    return {'outcomes': totals, 'silent_by_target_phase': dict(failed_at)}


def decisions(net, s, j):
    """Four choices at this step only. Suppress drive, never learning."""
    l, r = (j-1) % net.n, (j+1) % net.n
    inputs = channels(net, s, j)
    observation = dict(clock=s[0], left=inputs[l], right=inputs[r])
    assert not any(any(s[i][3*j:3*j+3]) for i in (1, 2, 3))
    normal = net.step(s)
    neither = d100.cut_into(net, d100.cut_into(net, s, l, j), r, j)
    choices = dict(both=normal, left=mute_once(net, s, r, j),
                   right=mute_once(net, s, l, j),
                   neither=net.step(neither)[:3] + normal[3:])
    for name, state in choices.items():
        assert state[:2] == normal[:2] and state[3:] == normal[3:]
        readout = sum(state[2][3*j+u] << u for u in range(3))
        left = inputs[l][1] if name in ('both', 'left') else 0
        right = inputs[r][1] if name in ('both', 'right') else 0
        assert readout == left | right
    return observation, {a: classify(net, q) for a, q in choices.items()}


def same_input():
    # One common starting ring. Relabel the two internal nodes of triangle 4
    # at initialisation using D100's mirror option. No relabelling at the probe.
    net = d100.ring(6, **d100.BEST)
    base = learned(net, mirror=4)
    rows = []
    for lost, target, ticks in [([0], 1, 9), ([0, 1, 2, 4, 5], 4, 65)]:
        result = net.settle(net.kill(base[0], lost))
        assert result[0] == 'cycle'
        _, cyc, delay = result
        assert delay <= ticks and classify(net, cyc[0]) == 'rotate'
        s = net.kill(cyc[ticks-delay], [target])
        obs, outcomes = decisions(net, s, target)
        rows.append(dict(first=lost, next_target=target, wait=ticks,
                         signals=obs, action_outcomes=outcomes))
    assert rows[0]['signals'] == rows[1]['signals']
    for action in ('both', 'left', 'right', 'neither'):
        assert {r['action_outcomes'][action] for r in rows} == {'rotate', 'silent'}
    return rows


def witness():
    runs = traces()
    failure, rescue = runs['failure'], runs['rescue']
    assert failure[1][:2] == rescue[0][:2] and failure[1][3:] == rescue[0][3:]
    diff = [i for i, (x, y) in enumerate(zip(failure[1][2], rescue[0][2])) if x != y]
    assert diff == [4]
    first_dark = next(i for i, u in enumerate(failure) if not any(u[2]))
    assert first_dark == 123 and all(not any(u[2]) for u in failure[first_dark:])
    for label, t in dict(base=73, first=8, control=7, failure=159, rescue=27).items():
        assert runs[label][t] == runs[label][-1]
    return dict(first_at=73, second_at=82, first_dark_after_second=first_dark,
                changed_activity_index=diff, rescue_cycle_after_second=28)


def run(quick=False):
    data = {'witness': witness(), 'same_input': same_input(), 'controls': six_controls(),
            'rings': {str(n): series(n) for n in ((6,) if quick else SIZES)}}
    return json.loads(json.dumps(data))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='check the full saved results')
    mode.add_argument('--quick', action='store_true', help='check only the six-triangle tests')
    mode.add_argument('--emit', action='store_true', help='print JSON without modifying files')
    args = parser.parse_args()
    actual = run(args.quick)
    if args.emit:
        print(json.dumps(actual, indent=2, sort_keys=True))
    else:
        saved = json.loads((HERE / 'results.json').read_text(encoding='utf-8'))
        if args.quick:
            saved['rings'] = {'6': saved['rings']['6']}
        if actual != saved:
            raise SystemExit('D101 replay disagrees with results.json')
        print('D101 replay passed for sizes', ', '.join(actual['rings']))
