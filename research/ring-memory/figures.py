"""Generate the two diagrams in this note using the pulse simulator."""
import argparse
from math import cos, sin, tau, hypot
from pathlib import Path

from check import A, B, episode, eventual, ring

NAVY, BLUE, GOLD, DIM = "#102a43", "#00665e", "#b64916", "#c5d3df"


def label(x, y, text, size, colour=NAVY, weight=600):
    return (f'<text x="{x:.1f}" y="{y+size*.34:.1f}" font-size="{size}" '
            f'fill="{colour}" font-weight="{weight}">{text}</text>')


def segment(x, y, u, v, colour, width=3, arrow=False):
    end = f' marker-end="url(#c{colour[1:]})"' if arrow else ''
    return (f'<path d="M{x:.1f},{y:.1f} L{u:.1f},{v:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{end}/>')


def canvas(title, content):
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="452" '
             'viewBox="0 0 880 452" font-family="Arial, sans-serif" text-anchor="middle">',
             f'<title>{title}</title>', '<defs>']
    for c in [NAVY, GOLD, DIM]:
        lines.append(f'<marker id="c{c[1:]}" markerUnits="userSpaceOnUse" markerWidth="12" '
                     'markerHeight="12" refX="10" refY="6" orient="auto">'
                     f'<path d="M0,1 L11,6 L0,11 Z" fill="{c}"/></marker>')
    lines.extend(['</defs>', '<rect width="880" height="452" rx="14" fill="#f7fafc"/>',
                  segment(440, 26, 440, 426, "#dce6ee", 2)])
    return "\n".join(lines + content + ['</svg>', ''])


def rings():
    out = []
    for cx, slot, name, path in [(220, A, "A", [0, 1, 3, 4, 5, 6, 7]),
                                 (660, B, "B", [0, 1, 2, 3, 4, 5, 6, 7, 1])]:
        target = path[-1]
        edges = ring(8) | {slot}
        t = eventual(edges, 0)[target]
        walked = set(zip(path, path[1:]))
        assert len(path) - 1 == t and walked <= edges
        out.append(label(cx, 34, f"Only {name} survives", 25))
        pts = [(cx + 130*sin(i*tau/8), 224 - 130*cos(i*tau/8)) for i in range(8)]
        for a, b in sorted(edges):
            x, y = pts[a]
            u, v = pts[b]
            length = hypot(u-x, v-y)
            dx, dy = (u-x)/length, (v-y)/length
            colour = GOLD if (a, b) == slot else NAVY if (a, b) in walked else DIM
            out.append(segment(x+23*dx, y+23*dy, u-26*dx, v-26*dy, colour,
                               5 if (a, b) == slot else 3, True))
        for i, (x, y) in enumerate(pts):
            colour = BLUE if i == target else NAVY
            fill = colour if i in (0, target) else "white"
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{fill}" '
                       f'stroke="{colour}" stroke-width="2.5"/>')
            out.append(label(x, y, i, 21, "white" if i in (0, target) else colour))
        out.append(label(cx, 214, f"{name}   {slot[0]} → {slot[1]}", 20, GOLD))
        out.append(label(cx, 247, f"Tick {t}", 24, BLUE))
        out.append(label(cx, 413, f"Site {target} can restore {'B' if slot == A else 'A'}", 21, BLUE))
    return canvas("Each shortcut lets the other site write at an even tick", out)


def grids():
    out = []
    base = {(i, j) for i in range(25) for j in range(25)
            if abs(i//5-j//5) + abs(i%5-j%5) == 1}
    for cx, extra in [(220, set()), (660, {(18, 24), (24, 18)})]:
        edges = base | extra
        seen = eventual(edges, 10)
        assert seen == episode(edges, 10, 49)[0]
        title = "One extra diagonal" if extra else "Ordinary grid"
        out.append(label(cx, 34, title, 25))
        pts = [(cx+(i%5-2)*66, 224+(i//5-2)*66) for i in range(25)]
        for a, b in sorted(edges):
            if a < b:
                diagonal = (a, b) in extra
                out.append(segment(*pts[a], *pts[b], GOLD if diagonal else DIM, 6 if diagonal else 3))
        for i, (x, y) in enumerate(pts):
            colour = NAVY if i == 10 else BLUE if i in seen else "#ebf0f5"
            out.append(f'<circle cx="{x}" cy="{y}" r="21" fill="{colour}" '
                       f'stroke="{DIM if i not in seen else colour}" stroke-width="2"/>')
            out.append(label(x, y, seen.get(i, "–"), 20, "white" if i in seen else NAVY))
            if i in (11, 1):
                out.append(f'<circle cx="{x+19}" cy="{y-18}" r="11" fill="{GOLD}"/>')
                out.append(label(x+19, y-18, "X" if i == 11 else "Y", 14, "white"))
        out.append(label(cx, 413, f"{len(seen)} of 25 sites can write", 21, BLUE))
    return canvas("Earliest even arrival at each site. A dash means no such arrival.", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, result in [("repair.svg", rings()), ("grid.svg", grids())]:
        file = Path(__file__).with_name(name)
        if args.check:
            if file.read_text() != result:
                raise SystemExit(f"Regenerate {name}")
        else:
            file.write_text(result)
