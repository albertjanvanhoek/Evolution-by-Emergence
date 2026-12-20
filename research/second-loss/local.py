"""Experimental receiver rule using only state already present in D100."""
from certificate import d100


def channels(net, s, j):
    """Previous and current activity per incoming neighbour, through today's mature links."""
    _, prev, now, _, grids = s
    out = {}
    for q in range(3 * j, 3 * j + 3):
        for ci, p in net.inc[q]:
            if grids[ci] >= net.Tc:
                pair = out.setdefault(p // 3, [0, 0])
                if prev[p]:
                    pair[0] |= 1 << (q % 3)
                if now[p]:
                    pair[1] |= 1 << (q % 3)
    return out


class Receiver(d100.M.Net):
    """A blank site can recognise one specific conflict at restart.

    Only when the two incoming bundles propose a double firing in successive
    ticks, take the current signal from the earlier double. Use the normal
    D100 rule on ties, missing inputs and all other states.
    """
    def accept_single(self, s, j, inputs, earlier, later):
        return True

    def step(self, s):
        normal = super().step(s)
        _, prev, now, w, _ = s
        changed = None
        for j in range(self.n):
            k = 3*j
            if (any(now[k:k+3]) or any(prev[k:k+3]) or any(w[k:k+3])):
                continue
            inputs = channels(self, s, j)
            if len(inputs) != 2:
                continue
            earlier = [u for u, (a, b) in inputs.items() if a.bit_count() == 2 and b.bit_count() == 1]
            later = [u for u, (a, b) in inputs.items() if a.bit_count() == 1 and b.bit_count() == 2]
            if (len(earlier) == len(later) == 1
                    and self.accept_single(s, j, inputs, earlier[0], later[0])):
                if changed is None:
                    changed = list(normal[2])
                signal = inputs[earlier[0]][1]
                changed[k:k+3] = [(signal >> bit) & 1 for bit in range(3)]
        if changed is None:
            return normal
        return normal[:2] + (tuple(changed),) + normal[3:]


def contrast(net, s, j, inputs, earlier, later):
    """Compare two drives from the same neighbour through today's mature weights."""
    candidate = inputs[earlier][1]
    extra = inputs[later][1] & ~candidate
    if extra.bit_count() != 1 or not (extra & inputs[earlier][0]):
        return None

    def drive(mask, activity):
        q = 3 * j + mask.bit_length() - 1
        return sum(s[4][ci] for ci, p in net.inc[q]
                   if p // 3 == earlier and activity[p] and s[4][ci] >= net.Tc)

    return drive(candidate, s[2]), drive(extra, s[1])


class StrengthReceiver(Receiver):
    """Accept the single proposal only if its current drive beats the previous
    drive to the disputed node. Keep normal D100 behaviour on a tie.
    """
    def accept_single(self, s, j, inputs, earlier, later):
        comparison = contrast(self, s, j, inputs, earlier, later)
        return comparison is not None and comparison[0] > comparison[1]
