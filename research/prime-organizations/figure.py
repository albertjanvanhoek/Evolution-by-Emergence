"""Print the five 15-site shapes and every step costing at most five reversals."""
from itertools import combinations
from math import isclose

from polygons import classes, distances, vertices


def draw():
    places = {4681: (120, 265), 0: (381, 265), 1057: (642, 265),
              3171: (910, 144), 5285: (910, 386)}
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="510" '
          'viewBox="0 0 1040 510" role="img" aria-labelledby="title description">')
    print('<title id="title">Five optimal shapes at fifteen sites</title>')
    print('<desc id="description">From the regular polygon three other shapes '
          'are reachable by three reversals per step. A fifth needs five. '
          'Fine lines join pairs one unit apart.</desc>')
    print('<rect width="1040" height="510" rx="14" fill="#f7f9fa"/>')
    print('<g font-family="DejaVu Sans, sans-serif" fill="#18384b">')
    print('<text x="34" y="46" font-size="26" font-weight="bold">'
          '15 sites  ·  5 shapes  ·  1 price</text>')
    print('<text x="34" y="80" font-size="18">'
          'Minimum edge reversals between shapes, up to five per step</text>')
    graph = distances(classes(15))
    for (a, b), d in graph.items():
        if d > 5:
            continue
        x, y = places[a]
        u, v = places[b]
        color = "#006c68" if d == 3 else "#b04418"
        dash = '' if d == 3 else ' stroke-dasharray="9 6"'
        print(f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="3"{dash}/>')
        x, y = (x+u)/2, (y+v)/2
        print(f'<circle cx="{x}" cy="{y}" r="17" fill="{color}"/>')
        print(f'<text x="{x}" y="{y+7}" font-size="19" font-weight="bold" '
              f'fill="white" text-anchor="middle">{d}</text>')
    for code, (x, y) in places.items():
        points = vertices(code, 15)
        mid = sum(points) / 15
        points = [complex(x, y) + 154*(z-mid).conjugate() for z in points]
        coords = " ".join(f"{z.real:.2f},{z.imag:.2f}" for z in points)
        print(f'<polygon points="{coords}" fill="#ffffff" stroke="#18384b" '
              'stroke-width="2.6" stroke-linejoin="round"/>')
        segments = "".join(f"M{a.real:.2f} {a.imag:.2f}L{b.real:.2f} {b.imag:.2f}"
                           for a, b in combinations(points, 2) if isclose(abs(a-b), 154))
        print(f'<path d="{segments}" stroke="#96b1bd" stroke-width="1.25" fill="none"/>')
        for z in points:
            print(f'<circle cx="{z.real:.2f}" cy="{z.imag:.2f}" r="4.3" fill="#18384b"/>')
    print('<text x="381" y="379" font-size="19" text-anchor="middle" '
          'font-weight="bold">Regular</text>')
    print('<text x="34" y="469" fill="#496276" font-size="17">'
          'Fine lines inside each shape join sites at distance one.</text>')
    print('</g></svg>')


if __name__ == "__main__":
    draw()
