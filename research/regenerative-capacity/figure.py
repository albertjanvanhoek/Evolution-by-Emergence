"""An SVG derived from the fixed-price expansion path and the two continuations."""
import csv
from fractions import Fraction as F
from html import escape
from pathlib import Path
import sys

INK, SECOND, LINE = "#132c41", "#486071", "#c5d2d8"
BILL, FREE, LOSS = "#4269a5", "#158471", "#aa3b26"


def label(x, y, value, size=17, color=INK, bold=False, anchor="start"):
    weight = 700 if bold else 400
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" '
          f'font-size="{size}" fill="{color}">{escape(str(value))}</text>')


def box(x, y, w, h, color):
    print(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')


def table(name):
    with (directory / (name+".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def draw():
    levels = table("commitments")
    damage = table("damage")[0]
    recovery = table("retirement")[-1]
    assert (damage["phase"], damage["lost"]) == ("0", "A")
    assert [r["q"] for r in levels] == list("2345678")
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="776" '
          'viewBox="0 0 1120 776" font-family="Arial, Helvetica, sans-serif" '
          'role="img" aria-labelledby="title description">')
    print('<title id="title">When expansion uses up the margin for recovery</title>')
    print('<desc id="description">Maximum surplus rises with storage but the bill for keeping '
          'the extra cells grows faster. The minimum viable cycle rises from two to eight '
          'rounds. At level eight a loss from A leaves at most fifteen funded rounds. '
          'Retiring the last layer makes the damaged system viable.</desc>')
    box(0, 0, 1120, 776, "#fbfcfa")
    label(38, 48, "When expansion uses up the margin for recovery", 32, INK, True)
    label(38, 82, "Two partners buy storage whenever they can. Each extra cell costs 1/24 of a unit per round.", 19, SECOND)
    label(38, 133, "Maximum output per round", 20, INK, True)
    for x, name, color in [(465, "Storage upkeep", BILL), (695, "Available after upkeep", FREE)]:
        box(x, 118, 17, 17, color)
        label(x+26, 132, name, 17)
    for tick in range(5):
        y = 425 - tick*64
        box(196, y, 869, 1, LINE)
        label(177, y+5, f"{tick/4:g}", 16, SECOND, False, "end")
    label(37, 460, "Storage level", 17, SECOND)
    label(37, 491, "Round reached", 17, SECOND)
    label(37, 528, "Shortest cycle", 17, INK, True)
    for i, row in enumerate(levels):
        x = 253 + 125*i
        bill, net = float(F(row["bill"])), float(F(row["net"]))
        top = 425-256*(bill+net)
        box(x-36, 425-256*bill, 72, 256*bill, BILL)
        box(x-36, top, 72, 256*net, FREE)
        label(x, round(top)-10, row["best_output"], 18, INK, True, "middle")
        label(x, 460, row["q"], 18, SECOND, False, "middle")
        label(x, 491, row["round"], 18, SECOND, False, "middle")
        label(x, 528, row["shortest_at_fixed_bill"], 20, INK, True, "middle")
    label(37, 560, "Each cycle length is the fewest rounds a repeating routine needs to cover that level’s bill.", 16, SECOND)
    box(37, 582, 1040, 1, LINE)
    label(37, 619, "One unit is lost from A just after the upgrade at round 94", 23, INK, True)
    for x, title, outcome, color in [
        (38, "Keep all cells", "At most "+damage["max_paid_rounds"]+" more funded rounds", LOSS),
        (562, "Retire the three empty cells", "A "+recovery["round_after_loss"]+"-round cycle can repeat indefinitely", FREE)]:
        label(x, 658, title, 18, SECOND)
        label(x, 692, outcome, 22, color, True)
    label(38, 737, "Same damaged reserves in both cases. Retirement is free and gives no refund. All results are for this model.", 16, SECOND)
    print("</svg>")


if __name__ == "__main__":
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data"
    draw()
