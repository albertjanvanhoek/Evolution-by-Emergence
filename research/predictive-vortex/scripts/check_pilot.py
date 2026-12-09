#!/usr/bin/env python3
"""CI checks for the pilot: accounting, information boundary, tensor witness,
reproducibility. No check requires the hypothesis to pass (PLAN.md)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pilot as P  # noqa: E402


def main():
    # 1. Exact tensor witness.
    P.hadamard_witness()
    # 2. Information boundary: forecast labels cannot be read before release.
    w = P.build_world(0, "shared")
    ep = w["passes"][0][0]
    for attempt in (lambda: list(ep._forecast_y), lambda: len(ep._forecast_y), lambda: ep._forecast_y.anything):
        try:
            attempt()
        except RuntimeError:
            pass
        else:
            raise AssertionError("forecast labels were readable before predictions were committed")
    # 3. Accounting on a sample of conditions, all worlds and arms.
    for kind in P.WORLDS:
        for budget, h in P.CONDITIONS:
            r = P.run_condition(0, kind, budget, h)
            for arm in P.ARMS:
                for e in r["arms"][arm]["episodes"]:
                    assert e["work"] <= budget + 1e-9, "work above the gross budget"
                    assert (e["mask"] is None) == (e["kind"] in ("exhausted", "upkeep_exhausted", "not_found", "inconsistent", "none")), e
                    if arm != "retained":
                        assert not e["promoted"], "only the retained learner promotes"
                    if e["price"] is not None:
                        assert e["price"]["price"] <= e["price"]["wire_upper_bound"] + 1e-9
            assert r["arms"]["retained"]["dictionary_final"] <= P.DICT_MAX
    # 3b. Ledger completeness (after review): the declared elimination bound holds,
    # and source checking is charged.
    import random as _r
    rng = _r.Random(7)
    for _ in range(300):
        recs = [(rng.randrange(1 << P.N), rng.randrange(2)) for _ in range(16)]
        led = P.Ledger(1e9)
        P.gauss(recs, led)
        assert led.spent <= P.gauss_bound(16), "elimination exceeded its declared bound"
    w0 = P.build_world(0, "shared")
    src, _, _ = P.learn_sources(w0)
    for s, ep in zip(src, w0["sources"]):
        if s["mask"] is not None:
            led = P.Ledger(1e9)
            P.gauss(ep.fit, led)
            assert s["work"] > led.spent, "source checking must be charged"
    # 4. The price audit does not change anything else.
    a = P.run_condition(1, "shared", 128, 0.1, audit=True)
    b = P.run_condition(1, "shared", 128, 0.1, audit=False)
    for arm in P.ARMS:
        for ea, eb in zip(a["arms"][arm]["episodes"], b["arms"][arm]["episodes"]):
            assert {k: v for k, v in ea.items() if k != "price"} == {k: v for k, v in eb.items() if k != "price"}
    print("pilot checks passed")


if __name__ == "__main__":
    main()
