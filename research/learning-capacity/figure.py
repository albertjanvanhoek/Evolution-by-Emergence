"""Print the study figure as SVG from the saved tables. Standard library only."""
import csv
from html import escape
from pathlib import Path
import sys

data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data")


def rows(name):
    with (data / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


ink, grey, teal, ochre, grid = "#132940", "#495F72", "#006E69", "#A44B0D", "#DDE5E9"


def text(x, y, label, size=17, fill=ink, align="start", bold=400):
    print(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" font-size="{size}" '
          f'font-weight="{bold}" fill="{fill}">{escape(str(label))}</text>')


def line(x, y, x1, y1, color=grid, width=1, dash="none"):
    print(f'<path d="M{x:.2f},{y:.2f} L{x1:.2f},{y1:.2f}" stroke="{color}" '
          f'stroke-width="{width}" stroke-dasharray="{dash}"/>')


def dot(x, y, r, color, hollow=False):
    fill = "white" if hollow else color
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" '
          f'stroke="{color}" stroke-width="2.5"/>')


print('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="540" '
      'viewBox="0 0 1200 540" font-family="DejaVu Sans, sans-serif" role="img">')
print("<title>Paid tests widen immediate coverage. The mean advantage peaks at 0.321.</title>")
print('<rect width="1200" height="540" fill="white"/>')
text(34, 49, "What changes when the robot keeps a learned test?", 29, bold=700)
text(34, 82, "Twelve terminals, two hidden contacts and the same 43 work units per generation.", 18, grey)
line(34, 103, 1164, 103)
line(538, 127, 538, 505)
text(34, 146, "A   One round", 21, bold=700)
text(34, 176, "Wirings identified out of 66 in seven pulses", 16, grey)
text(570, 146, "B   The following generations", 21, bold=700)
text(570, 176, "Extra distinct methods per first method kept, on average", 16, grey)

def bar(value):
    return 183 + value * 9.0


for k in (0, 10, 20, 30):
    line(bar(k), 209, bar(k), 423)
    text(bar(k), 447, k, 15, grey, "middle")
names = {"bare": "Singles", "one": "One probe", "touch": "Two touching",
         "disjoint": "Two disjoint"}
for i, row in enumerate(r for r in rows("decision_trees.csv") if r["depth"] == "7"):
    y = 233 + i * 55
    g, best = int(row["greedy"]), int(row["optimum"])
    text(34, y + 5, names[row["menu"]], 16)
    line(183, y, bar(g), y, teal, 14)
    line(bar(best), y - 12, bar(best), y + 12, ink, 3)
    text(bar(best) + 10, y + 5, str(g), 16, teal, bold=700)
line(34, 485, 58, 485, teal, 11)
text(70, 490, "Fixed rule", 15)
line(212, 475, 212, 495, ink, 3)
text(224, 490, "Best possible tree", 15)


def x(t):
    return 623 + t * 16


def y(v):
    return 424 - v * 562


for i in range(5):
    yy = y(i / 10)
    line(x(0), yy, x(32), yy)
    text(610, yy + 5, f"{i / 10:.1f}", 14, grey, "end")
for t in range(0, 33, 4):
    text(x(t), 447, t, 14, grey, "middle")
curve = rows("bound.csv")
points = " ".join(f"{x(int(r['rounds']))},{y(float(r['mean'])):.2f}" for r in curve)
print(f'<polyline points="{points}" stroke="{teal}" stroke-width="4" fill="none"/>')
peak = max(curve, key=lambda r: float(r["mean"]))
px, py = x(int(peak["rounds"])), y(float(peak["mean"]))
line(px, py, px, 424, grey, 1, "3 5")
for r in rows("histories.csv"):
    if (r["group"], r["vs"], r["measure"]) != ("enrolled", "erase", "useful_issued"):
        continue
    xx = x(int(r["rounds"]))
    for yi in [y(float(r["lo"])), y(float(r["hi"]))]:
        line(xx - 4, yi, xx + 4, yi, ochre, 2)
    line(xx, y(float(r["lo"])), xx, y(float(r["hi"])), ochre, 2)
    dot(xx, y(float(r["delta"])), 4.5, ochre, True)
dot(px, py, 4, teal)
text(px + 13, py - 17, f"Peak {float(peak['mean']):.3f} at round {peak['rounds']}", 16, teal, bold=700)
line(570, 485, 595, 485, teal, 4)
text(605, 490, "Exact", 15)
dot(698, 485, 4.5, ochre, True)
text(711, 490, "Simulation ± 1.96 SE", 15)
text(1136, 490, "Rounds since fork", 15, grey, "end")
print("</svg>")
