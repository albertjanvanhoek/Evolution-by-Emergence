"""Print an SVG for the worked example and the eight-period comparison."""
import csv
from fractions import Fraction
from html import escape
from math import cos, sin, pi
from pathlib import Path
import sys

from network import Experiment, N, TEMP

ink, muted, faint = "#102f45", "#455f70", "#c5d3d9"
blue, green, red = "#2457b0", "#007569", "#ac3c29"
paper = "#f8faf8"


def label(x, y, s, size=17, color=ink, weight=400, align="start"):
    print(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" '
          f'font-weight="{weight}" text-anchor="{align}">{escape(str(s))}</text>')


def line(a, b, color=faint, w=2):
    print(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
          f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')


def circle(pt, r, color):
    print(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="{r}" fill="{color}"/>')


def example(stage, x, heading, captions):
    def loc(i):
        theta = 2*pi*i/N
        return x - 96*cos(theta), 264 - 96*sin(theta)

    label(x, 131, heading, 21, ink, 700, "middle")
    for i in range(N):
        line(loc(i), loc(i+1), "#9eb5bf", 3)
    start, color = (0, blue) if stage < 3 else (1, green)
    line(loc(start), loc(start+8), color, 6)
    if stage > 1:
        for i in (start, start+8):
            line(loc(i), loc(i+1), color, 6)
    for i in range(N):
        if i % 8 == start or (stage > 1 and i % 8 == start+1):
            circle(loc(i), 15, paper)
            circle(loc(i), 13, color)
            xx, yy = loc(i)
            label(xx, yy+5, i, 14, "white", 700, "middle")
        else:
            circle(loc(i), 5, "#607e8e")
    for j, caption in enumerate(captions):
        label(x, 403 + 24*j, caption, 17, muted, 400, "middle")


def main(data):
    with (data / "choice.csv").open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["horizon"] == "8" and r["control"] == "use_only"]
    assert [r["background"] for r in rows] == ["0", "1"]
    e = Experiment()
    during = e.access(TEMP).bit_count()
    before = e.access(0).bit_count()
    assert e.advance((0, 0, 0), 1) == (2, 0, 0)
    assert (e.access(2) & ~(e.access(TEMP) | e.access(0))) >> (2*N+10) & 1
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="827" '
          'viewBox="0 0 1160 827" font-family="Arial, Helvetica, sans-serif" '
          'role="img" aria-labelledby="title description">')
    print('<title id="title">What can a temporary link leave behind?</title>')
    print('<desc id="description">A temporary link from town 0 to 8 permits construction '
          'of a link from 1 to 9, which allows messages from 2 to 10 after withdrawal. '
          'The bars show how the effect of reuse depends on which offers are accepted.</desc>')
    print(f'<rect width="1160" height="827" fill="{paper}"/>')
    label(38, 48, "What can a temporary link leave behind?", 33, ink, 700)
    label(38, 80, "Sixteen towns share one network. Each period has a budget of 23 units, including upkeep.", 19, muted)
    example(1, 200, "1   Connect towns 0 and 8",
            (f"Both networks can deliver {during}", f"of 240 possible messages, up from {before}."))
    example(2, 580, "2   Let builders cross",
            ("The route 1 → 0 → 8 → 9 makes", "a permanent link from 1 to 9 affordable."))
    example(3, 960, "3   Remove the first link",
            ("A new message fits the budget.", "Town 2 can now reach 10 via 1 and 9."))
    line((38, 461), (1122, 461))
    label(38, 503, "Extra messages within budget after withdrawal", 26, ink, 700)
    label(38, 533, "Average difference when builders may use the temporary link, over all eight-round offer histories.", 18, muted)
    baseline = 467
    line((baseline, 563), (baseline, 762), "#819ba8", 1.5)
    label(baseline, 557, "0", 14, muted, 400, "middle")
    for i, row in enumerate(rows):
        y = 588+106*i
        label(38, y+5, ["Ring alone", "Ring with another shortcut"][i], 18, ink, 700)
        for j, (field, desc) in enumerate([("build_all_delta", "Build all"), ("optimal_delta", "May decline")]):
            yy = y+36*j
            v = float(Fraction(row[field]))
            color = red if v < 0 else (blue if not j else green)
            edge = baseline + 8.1*v
            label(323, yy+6, desc, 16, muted)
            print(f'<rect x="{min(baseline, edge):.2f}" y="{yy-10}" width="{abs(8.1*v):.2f}" '
                  f'height="20" rx="3" fill="{color}"/>')
            label(edge+10 if v > 0 else baseline+10, yy+6, f"{v:+.2f}".replace("-", "−"), 18, color, 700)
    label(38, 797, "Each message is a separate option. The choice to decline optimizes final access and was examined after the first run.",
          16, muted)
    print("</svg>")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data")
