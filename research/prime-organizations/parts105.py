"""Cross-check the large-part tail in Hare & Mossinghoff, Table 2.

This program constructs the support of the alternating Reinhardt polynomial.
It counts representatives directly, without using Burnside's formula.
"""
from collections import Counter, defaultdict
from itertools import product

from check105 import residues
from polygons import rotate

N = 105
FULL = (1 << N) - 1
LOW = 20


def anchored():
    """Zero-sum words with an alternating prefix of length LOW starting a run."""
    # Group compatible 15-bit layers by their exact value in Q(zeta_15).
    weights = residues(15)
    groups = defaultdict(lambda: [[] for _ in range(7)])
    prefix = sum(1 << j for j in range(1, LOW, 2))
    fixed = (1 << LOW) - 1 | (1 << (N-1))
    for k in range(7):
        slots = range(k, N, 7)
        free = [j for j in slots if fixed >> j & 1 == 0]
        base = sum(1 << j for j in slots if prefix >> j & 1)
        value = sum(weights[j % 15] for j in slots if prefix >> j & 1)
        options = [(base, value)]
        for j in free:
            options += [(x | (1 << j), v + weights[j % 15]) for x, v in options]
        for x, v in options:
            groups[v][k].append(x)
    for layers in groups.values():
        for words in product(*layers):
            yield sum(words)


def unlabelled(support):
    """Integer encoding of the dihedral class, anchored only at long gaps."""
    # A set bit begins a part. Only starts of parts of length >= LOW can
    # yield the same anchor convention. Check both directions at each.
    starts = support
    for j in range(1, LOW):
        starts &= FULL ^ rotate(support, N, N-j)
    reflected = int(f"{support:0105b}"[::-1], 2)
    rep = FULL
    largest = 0
    while starts:
        first = starts & -starts
        starts ^= first
        index = first.bit_length() - 1
        direct = rotate(support, N, N-index)
        rest = direct ^ 1
        gap = (rest & -rest).bit_length() - 1
        largest = max(largest, gap)
        # Reverse at the far end of this part, sending index + gap to 0.
        backward = rotate(reflected, N, (index + gap + 1) % N)
        rep = min(rep, direct, backward)
    return rep, largest


def tail():
    words = 0
    shapes = {}
    for x in anchored():
        words += 1
        # Equal neighbours in x are jumps in the antiperiodic sign sequence.
        support = FULL ^ (x ^ rotate(x, N, 1))
        if any(rotate(support, N, d) == support for d in (15, 21, 35)):
            continue
        rep, largest = unlabelled(support)
        shapes[rep] = largest
    return words, Counter(shapes.values())


if __name__ == "__main__":
    number, counts = tail()
    print("Anchored words", number)
    for m in sorted(counts):
        print(m, counts[m])
