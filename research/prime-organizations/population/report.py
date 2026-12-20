"""Generate all numerical evidence. Run from the note directory as a module."""
import csv
from functools import lru_cache
from math import fsum
from pathlib import Path
import sys

from . import model as m
from .diagnostics import means, mix_bills, sensitivity

# Each variant is paired with regular polygons at its own physical settings.
CASES = (
    ("exact", "exact", {}),
    ("equal_menu", "templates", {}),
    ("unit_side", "exact", {"scale": "side"}),
    ("low_harvest", "exact", {"harvest": 9}),
    ("high_harvest", "exact", {"harvest": 15}),
    ("start_17", "exact", {"start": "one17"}),
    ("biased_proposals", "exact", {"bias": True}),
    ("free_transport", "exact", {"rate": 0}),
)


@lru_cache(None)
def outcome(menu, cap, **settings):
    if menu == "regular":
        settings.pop("bias", None)
    shares, mass, alive = m.experiment(menu, cap, **settings)
    return (m.fraction(shares), mass, mass**(1/m.HORIZON), alive,
            max(shares, key=shares.get), *(shares[n] for n in m.SIZES))


def comparisons():
    for name, menu, settings in CASES:
        for cap in m.CAPS:
            base = outcome("regular", cap, **settings)
            trial = outcome(menu, cap, **settings)
            yield name, cap, base, trial


def avg(values):
    return fsum(values)/len(values)


def summarize(rows):
    for name, _, _ in CASES:
        pairs = [(r, x) for tag, _, r, x in rows if tag == name]
        delta = [100*(x[0]-r[0]) for r, x in pairs]
        yield (name, 100*avg([r[0] for r, _ in pairs]), 100*avg([x[0] for _, x in pairs]),
               avg(delta), min(delta), max(delta), sum(v > 1e-9 for v in delta),
               sum(r[4] != x[4] for r, x in pairs),
               100*avg([x[3]-r[3] for r, x in pairs]))


def pooling(rows):
    """Exploratory alternative. Pool expected counts before computing shares."""
    for name in ("exact", "equal_menu"):
        pairs = [(r, x) for tag, _, r, x in rows if tag == name]
        stats = []
        for arm in zip(*pairs):
            total = fsum(x[1] for x in arm)
            stats.append((100*fsum(x[0]*x[1] for x in arm)/total, 100*arm[-1][1]/total))
        (base, top_base), (trial, top_trial) = stats
        yield name, base, trial, trial-base, top_base, top_trial


def diagnostics():
    ref, alive0 = means(m.catalogue("regular"), m.cost_rows("regular", "diameter", 1))
    for menu in ("exact", "templates"):
        states = m.catalogue(menu)
        for label in ("copied", "changed", "wire", "delivery", "full"):
            costs = (m.cost_rows(menu, "diameter", 1) if label == "full"
                     else mix_bills(menu, label))
            share, alive = means(states, costs)
            yield (menu, label, 100*(share-ref), 100*(alive-alive0))


def neutral():
    states = m.catalogue("exact")
    for bias in (False, True):
        q = m.proposals(states, bias=bias)
        matrix = tuple(tuple((j, w, 0) for j, w in row) for row in q)
        for t in (0, 1, 10, 100):
            counts, _ = m.run(matrix, m.founders(states), t)
            yield (int(bias), t, m.fraction(m.aggregate(states, counts)))


def tables():
    rows = list(comparisons())
    yield ("outcomes.csv", ["comparison", "cap", "arm", "composite_share",
                            "expected_networks", "growth_factor", "survival", "mode",
                            *(f"share_{n}" for n in m.SIZES)],
           ((name, cap, arm, *values) for name, cap, r, x in rows
            for arm, values in (("regular", r), ("variant", x))))
    yield ("summary.csv", ["comparison", "regular_pct", "variant_pct", "change_pp",
                           "min_pp", "max_pp", "positive_caps", "mode_changes",
                           "survival_change_pp"], summarize(rows))
    yield ("neutral.csv", ["biased", "generation", "composite_share"], neutral())
    yield ("pooled.csv", ["comparison", "regular_pct", "variant_pct", "change_pp",
                          "max_cap_weight_regular_pct", "max_cap_weight_variant_pct"],
           pooling(rows))
    yield ("channels.csv", ["menu", "costs_replaced", "change_pp", "survival_change_pp"],
           diagnostics())
    yield ("tolerance.csv", ["max_price_shortfall", "admitted_size", "curve_corners",
                             "composite_share", "change_pp", "survival_change_pp"],
           sensitivity())


def presentation(row, name):
    # Suppress only roundoff in contrasts. A tiny surviving population is meaningful.
    contrast = name in ("summary.csv", "channels.csv")
    for x in row:
        if isinstance(x, float):
            yield "0" if contrast and abs(x) < 1e-12 else f"{x:.10g}"
        else:
            yield x


def write(directory):
    directory.mkdir(parents=True, exist_ok=True)
    for name, header, rows in tables():
        with (directory/name).open("w", newline="") as stream:
            out = csv.writer(stream, lineterminator="\n")
            out.writerow(header)
            out.writerows(presentation(row, name) for row in rows)


if __name__ == "__main__":
    write(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data")
