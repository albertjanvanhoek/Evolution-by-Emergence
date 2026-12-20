"""Single fixed loss under two histories. Draw from the model and saved counts."""
import csv
from html import escape
from pathlib import Path
import sys

from hidden import ABC, DORMANT
from renewal import roles, table, without


def trace(rules, extend):
    f = table(rules)
    g = without(rules, 1, 5)  # permanently suppress AC to B at t=1
    states = [3, f[3] | (2 if extend else 0)]
    for _ in range(3):
        states.append(g[states[-1]])
    return states


def draw(folder):
    with (folder / "challenges.csv").open(encoding="utf-8") as file:
        data = list(csv.DictReader(file))
    ink, gray = "#182f41", "#455d6d"
    paper, muted, alert = "#fcfcfa", "#dce5e7", "#ad451e"
    colors = {"A": "#235583", "B": "#007367", "C": "#764580"}

    def text(x, y, msg, size=20, color=ink, weight=400, anchor="start"):
        print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
              f'font-weight="{weight}" fill="{color}">{escape(msg)}</text>')

    def line(x1, y1, x2, y2, color=muted, width=1, dash="none"):
        print(f'<line x1="{x1}" x2="{x2}" y1="{y1}" y2="{y2}" '
              f'stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def show(x, y, mask, extra):
        if not mask:
            text(x, y+6, "Empty", 20, gray, anchor="middle")
            return
        for j, r in enumerate("ABC"):
            pos = x+39*(j-1)
            if extra and r == "B":
                print(f'<circle cx="{pos}" cy="{y}" r="20" fill="none" stroke="#007367" stroke-width="2"/>')
            if r in roles(mask):
                print(f'<circle cx="{pos}" cy="{y}" r="16" fill="{colors[r]}"/>')
                text(pos, y+6, r, 17, "#ffffff", 700, "middle")
            else:
                print(f'<circle cx="{pos}" cy="{y}" r="14" fill="none" stroke="#bdcbce" stroke-width="1.5"/>')

    print('<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="692" '
          'viewBox="0 0 1180 692" role="img" aria-labelledby="title description">')
    print('<title id="title">One extra round lets a hidden backup work</title>')
    print('<desc id="description">All histories start with A and B. When A and C can no longer make B, '
          'only the history with both an extra round of B and a second route from B and C persists.</desc>')
    print(f'<rect width="1180" height="692" fill="{paper}"/>')
    print('<g font-family="DejaVu Sans, sans-serif">')
    text(35, 48, "One extra round lets a hidden backup work", 34, weight=700)
    text(35, 85, "A and C normally make B. In the second network, B and C together can also make B.", 21, gray)
    text(35, 136, "History", 20, weight=700)
    xs = [385, 552, 733, 899, 1065]
    for j, x in enumerate(xs):
        text(x, 136, "Start" if j == 0 else f"Round {j}", 20, weight=700, anchor="middle")
    line(35, 155, 1145, 155)
    line(642, 164, 642, 443, alert, 2, "6 6")
    for j, (name, note, rules, extra) in enumerate((
        ("Both networks", "No extra time", DORMANT, False),
        ("First network", "B lasts one extra round", ABC, True),
        ("Second network", "B lasts one extra round", DORMANT, True),
    )):
        y = 206+95*j
        text(35, y-5, name, 21, weight=700)
        text(35, y+22, note, 19, gray)
        for t, (x, mask) in enumerate(zip(xs, trace(rules, extra))):
            show(x, y, mask, extra and t == 1)
        if j != 2:
            line(35, y+48, 610, y+48)
            line(670, y+48, 1145, y+48)
    text(642, 469, "After round 1, withdraw all extra time and permanently block the route from A and C to B.",
         19, alert, 700, "middle")
    print('<rect x="30" y="500" width="1120" height="160" rx="8" fill="#ecf2f3"/>')
    text(51, 536, "How many of the 16 combinations of permanent losses can the network survive?", 22, weight=700)
    for x, name, model, state in (
        (51, "Either network, taking turns", "visible", "AB"),
        (466, "First, all present", "visible", "ABC"),
        (797, "Second, all present", "extra_BC_to_B", "ABC"),
    ):
        count = sum(int(r[state]) for r in data if r["model"] == model)
        text(x, 577, name, 19, gray)
        for i in range(16):
            shade = "#007367" if i < count else "#cddadc"
            print(f'<rect x="{x+i*13}" y="596" width="10" height="31" rx="2" fill="{shade}"/>')
        text(x+225, 623, str(count), 29, "#00685f", 700)
    text(35, 683, "Each count includes the case with no loss. The four routes tested are the same in both networks.", 16, gray)
    print("</g></svg>")


if __name__ == "__main__":
    draw(Path(sys.argv[1]))
