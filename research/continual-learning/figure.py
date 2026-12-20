"""Two comparisons. Generate an accessible SVG with the standard library."""
from fractions import Fraction as F
from html import escape
from math import sqrt

from learning import World, history, renewal
from schedule import age_gain, uniform_world

INK, GREY, RULE = "#142F42", "#476174", "#DCE6E8"
BLUE, GREEN, RUST = "#1757A5", "#00756A", "#AF4925"


def label(x, y, value, size=16, colour=INK, anchor="start", bold=False):
    style = ' font-weight="bold"' if bold else ''
    print(f'<text x="{x:.2f}" y="{y:.2f}" fill="{colour}" font-size="{size}"'
          f' text-anchor="{anchor}"{style}>{escape(str(value))}</text>')


def line(x1, y1, x2, y2, colour=RULE, width=1.3, extra=""):
    print(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"'
          f' stroke="{colour}" stroke-width="{width}" {extra}/>')


def dot(x, y, colour):
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.6" fill="{colour}"'
          ' stroke="white" stroke-width="2"/>')


def curve(coords, colour, extra=""):
    points = " ".join(f"{x:.2f},{y:.2f}" for x, y in coords)
    print(f'<polyline points="{points}" fill="none" stroke="{colour}"'
          f' stroke-width="3.6" stroke-linejoin="round" {extra}/>')


def losses():
    label(30, 42, "A   How long does each loss matter?", 22, bold=True)
    label(30, 74, "Cumulative benefit of keeping or repairing", 17, GREY)
    x = lambda h: 68 + h * 6.1
    y = lambda v: 371 - 12.2 * float(v)
    for t in (0, 5, 10, 15, 20):
        line(x(0), y(t), x(60), y(t), GREY if not t else RULE)
        label(x(0) - 13, y(t) + 5, t, 15, GREY, "end")
    for h in (0, 15, 30, 45, 60):
        label(x(h), 404, h, 15, GREY, "middle")
    label(x(30), 437, "Rounds", 17, GREY, "middle")
    paths = {a: history(World(), a, 60) for a in ("keep", "freeze", "erase", "repair", "abandon")}
    for a, b, name, colour in (
        ("keep", "freeze", "Checking", BLUE),
        ("keep", "erase", "One record", GREEN),
        ("repair", "abandon", "Repair", RUST),
    ):
        gaps = [u - v for u, v in zip(paths[a], paths[b])]
        curve([(x(h), y(v)) for h, v in enumerate(gaps)], colour)
        last = float(gaps[-1])
        dot(x(60), y(last), colour)
        label(x(60) + 12, y(last) - 2, name, 16, colour, bold=True)
        label(x(60) + 12, y(last) + 18, f"{last:.2f}", 16, colour)


def scheduling():
    label(600, 42, "B   Which schedule earns more?", 22, bold=True)
    label(600, 74, "Uniform minus memory-guided return per round", 17, GREY)
    x = lambda m: 675 + 430 * float(m)
    y = lambda v: 248 - 840 * float(v)
    for i in (-1, 0, 1):
        t = i / 10
        line(x(0), y(t), x(1), y(t), GREY if t == 0 else RULE)
        label(x(0) - 12, y(t) + 5, ["−0.10", "0", "+0.10"][i+1], 15, GREY, "end")
    for m in (0, .25, .5, .75, 1):
        label(x(m), 404, f"{m:.0%}", 15, GREY, "middle")
    label(x(.5), 437, "Chance the target moves each round", 17, GREY, "middle")
    crossover = (240 - sqrt(240**2 - 4*86*77)) / 172
    line(x(crossover), 108, x(crossover), y(0), GREY, 1.4, 'stroke-dasharray="4 5"')
    label(x(crossover) + 10, 119, "Tie at 36.98%", 16, GREY)
    label(x(.98), 156, "Uniform wins", 16, GREEN, "end", True)
    label(x(.02), 309, "Memory-guided wins", 16, RUST, bold=True)

    z = renewal(World())[0].checks
    u = uniform_world(World(), z, False).p
    def point(move, optional=False):
        delta = age_gain(World(m=move), u, z, False, can_decline=optional)
        return x(move), y(delta)

    grid = [F(i, 200) for i in range(201)]
    cross = (x(crossover), y(0))
    curve([point(m) for m in grid if m < crossover] + [cross], GREEN)
    curve([cross] + [point(m) for m in grid if m > crossover], RUST)
    curve([point(m, True) for m in grid if m >= F(29, 100)], BLUE, 'stroke-dasharray="7 6"')
    label(x(.98), 234, "Can decline action", 15, BLUE, "end")
    dot(*cross, INK)
    for m, colour in [(F(1, 8), GREEN), (F(3, 4), RUST)]:
        dot(*point(m), colour)


def main():
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1150" height="468"'
          ' viewBox="0 0 1150 468" role="img" aria-labelledby="title description">')
    print('<title id="title">Forgetting, continued checking and scheduling at equal cost</title>')
    print('<desc id="description">In the three-round model deleting a record costs about'
          ' 6.35 in total. The cumulative cost of losing checks keeps growing. At the same'
          ' observation rate, uniform checking wins below 36.98 percent movement and loses'
          ' above it. Letting both policies decline stale actions removes that loss.</desc>')
    print('<rect width="1150" height="468" rx="12" fill="#FFFFFF"/>')
    print('<g font-family="DejaVu Sans, Arial, sans-serif">')
    line(570, 26, 570, 442)
    losses()
    scheduling()
    print('</g></svg>')


if __name__ == "__main__":
    main()
