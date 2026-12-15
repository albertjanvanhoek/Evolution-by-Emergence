"""Print the two equally priced choices and the two survival bounds."""
from math import fsum
from xml.sax.saxutils import escape

from . import certificate as cert
from . import model as m

INK = "#143148"
SLATE = "#476477"
TEAL = "#00766d"
RUST = "#ac4118"


def text(x, y, label, size=17, color=INK, bold=False, align="middle"):
    weight = "bold" if bold else "normal"
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
          f'font-weight="{weight}" fill="{color}">{escape(label)}</text>')


def marker(x, y, kind):
    print(f'<g transform="translate({x:.2f} {y:.2f})">')
    if kind == -1:
        print(f'<circle r="8" fill="{TEAL}" stroke="white" stroke-width="2"/>')
    elif kind == 0:
        print(f'<circle r="6" fill="white" stroke="{SLATE}" stroke-width="3"/>')
    else:
        print(f'<path d="M0 -11L11 0L0 11L-11 0Z" fill="{RUST}" '
              'stroke="white" stroke-width="2"/>')
    print('</g>')


def survival(menu):
    wanted = set(cert.states(menu))
    states = [x for x in m.catalogue("exact") if (x.n, x.code) in wanted]
    matrix = m.kernel(states, m.proposals(states), m.bills(states), 9, float(cert.LOW))
    return m.run(matrix, m.founders(states, "one17"))[1]


def draw():
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="716" '
          'viewBox="0 0 1080 716" role="img" aria-labelledby="title description">')
    print('<title id="title">Same geometric price, different chances of persistence</title>')
    print('<desc id="description">Each dot or diamond marks the middle of a block of three '
          'lost sites. The three-reversal option lowers delivery work in six cases and '
          'ties in nine. The five-reversal option lowers it in ten and raises it in five. '
          'Under the full branching model only the second population has a positive '
          'chance of never going extinct.</desc>')
    print('<rect width="1080" height="716" rx="14" fill="#f5f8fa"/>'
          '<g font-family="DejaVu Sans, sans-serif">')
    text(540, 46, "Same geometric price, different chances of persistence", 29, bold=True)
    text(540, 80, "Both start with a 17-site ring. Only the extra layout offered at 15 sites changes.", 19)
    print('<rect x="28" y="106" width="1024" height="429" rx="12" fill="white"/>'
          '<path d="M540 125V459" stroke="#d3dfe4" stroke-width="2"/>')
    states = {x.code: x for x in m.catalogue("exact") if x.n == 15}
    ring = m.deliveries(states[0], states[0])[0]
    for cx, menu, code, name in [(284, "three", 1057, "Three reversed edges"),
                                  (796, "five", 4681, "Five reversed edges")]:
        _, lower = cert.check(menu)
        text(cx, 146, name, 23, bold=True)
        layout = states[code]
        work = m.deliveries(layout, layout)
        # Work for a loss starting at i belongs to the centre at i+1.
        kinds = [0 if abs(z-ring) < 1e-9 else (1 if z > ring else -1) for z in work]
        points = [complex(cx, 284) + 43*z.conjugate() for z in layout.sites]
        coords = " ".join(f"{z.real:.2f},{z.imag:.2f}" for z in points)
        print(f'<polygon points="{coords}" fill="#f5f8fa" stroke="{INK}" stroke-width="2.5"/>')
        for i, z in enumerate(points):
            marker(z.real, z.imag, kinds[i-1])
        text(cx, 276, "Mean delivery", 16, SLATE)
        text(cx, 305, f"{fsum(work)/15:.3f}", 24, bold=True)
        text(cx, 439, f"{kinds.count(-1)} cheaper   ·   {kinds.count(0)} equal   ·   "
             f"{kinds.count(1)} costlier", 18, bold=True)
        text(cx, 582, f"Alive at generation 100    {survival(menu):.3%}", 18)
        if menu == "three":
            text(cx, 622, "Eventual extinction is certain", 21, RUST, True)
        else:
            if lower < cert.F(28, 100000):
                raise ArithmeticError("figure bound")
            text(cx, 622, "Chance of lasting forever ≥ 0.028%", 21, TEAL, True)
    text(540, 478, "Each mark centres a three-site loss. How much does it cost to copy that layout?", 17, SLATE)
    for x, label, kind in [(254, "Less than the ring", -1), (471, "The same", 0), (624, "More than the ring", 1)]:
        marker(x, 508, kind)
        text(x+17, 514, label, 16, SLATE, align="start")
    print('<path d="M42 649H1038" stroke="#c9d8df"/>')
    text(540, 679, "Harvest rate 12.25, cap 9. Survival includes every size and every allowed change of layout.", 16, SLATE)
    print('</g></svg>')


if __name__ == "__main__":
    draw()
