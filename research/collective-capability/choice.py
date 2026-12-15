"""Exploratory follow-up after the sign reversal at eight periods."""
from functools import cache
from fractions import Fraction

from network import ARMS, COMMON, Experiment, HORIZONS, N, menu
from run import save


def policy(e, arm):
    """Terminal pair count. The current offer is known, future offers are not."""
    idx = ARMS.index(arm)

    @cache
    def best(mask, h):
        if not h:
            return Fraction(e.access(mask).bit_count())
        skip = best(mask, h - 1)
        total = 0
        for site in e.offers:
            following = e.advance((mask,) * len(ARMS), site)[idx]
            total += max(skip, best(following, h - 1))
        return total / len(e.offers)

    return best


def diagnostic(e, distribution, control):
    """Reprice the reusable network at its paired control's final upkeep."""
    idx = ARMS.index(control)
    route = upkeep = Fraction(0)
    for state, p in distribution.items():
        a, b = state[0], state[idx]
        standardized = menu(a, e.free(b)).bit_count()
        route += p * (standardized - e.access(b).bit_count())
        upkeep += p * (e.access(a).bit_count() - standardized)
    return route, upkeep


def rows():
    for bg in (0, COMMON):
        e = Experiment(background=bg)
        value = {arm: policy(e, arm) for arm in ARMS}
        for h, distribution in e.distributions(HORIZONS, eventual=False):
            for control in ARMS[1:]:
                realized = e.contrast(distribution, control)
                a, b = realized["reuse_pairs"], realized["control_pairs"]
                va, vb = value["reuse"](bg, h), value[control](bg, h)
                route, upkeep = diagnostic(e, distribution, control)
                assert a - b == route + upkeep
                assert va >= a and vb >= b
                if control == "use_only":
                    assert va >= vb
                yield dict(background=int(bool(bg)), horizon=h, control=control,
                           build_all_reuse=a, build_all_control=b, build_all_delta=a-b,
                           routes_at_control_upkeep=route, upkeep_delta=upkeep,
                           optimal_reuse=va, optimal_control=vb, optimal_delta=va-vb,
                           optimal_per_origin=(va-vb)/N)
        for f in value.values():
            f.cache_clear()


if __name__ == "__main__":
    from pathlib import Path
    import sys

    save(Path(sys.argv[1]), rows(), exact=True)
