"""Render the matched transfer with no external plotting dependencies."""
import csv
from html import escape
from pathlib import Path
import sys


def render(folder):
    with (folder / "matched.csv").open(encoding="utf-8") as file:
        data = {r["a"]: r for r in csv.DictReader(file)
                if r["die"] == "8" and r["rounds"] == "48"}

    ink, muted, pale = "#142f41", "#486072", "#e0e7e8"
    colors = {"0211": "#aa451f", "0202": "#006f70"}

    def label(x, y, text, size, color=ink, weight=400, anchor="start"):
        print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
              f'font-size="{size}" font-weight="{weight}">{escape(text)}</text>')

    def line(x1, y1, x2, y2, color=pale, width=1):
        print(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
              f'stroke="{color}" stroke-width="{width}"/>')

    def height(percent):
        return round(466-13*(percent-35), 2)

    print('<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="700" '
          'viewBox="0 0 1040 700" role="img" aria-labelledby="title description">')
    print('<title id="title">The same transfer reverses its effect under two rules</title>')
    print('<desc id="description">Moving one unit from B to A reduces joint survival under '
          '0211 and increases survival under 0202. Both arms face identical losses.</desc>')
    print('<rect width="1040" height="700" fill="#fcfcfa"/>')
    print('<g font-family="DejaVu Sans, sans-serif">')
    label(44, 49, "Ten units, two ways to share them", 32, weight=700)
    label(44, 86, "Chance that both partners survive the next 48 rounds under identical future losses", 21, muted)
    for x, name in ((286, "A gets 4, B gets 6"), (730, "A gets 5, B gets 5")):
        label(x, 142, name, 23, weight=700, anchor="middle")
        line(x, 163, x, 466)
    for pct in range(35, 56, 5):
        y = height(pct)
        line(132, y, 982, y)
        label(108, y+7, f"{pct}%", 19, muted, anchor="end")

    for rule in ("0202", "0211"):
        row = data[rule]
        color = colors[rule]
        initial, final = [100*float(row[name]) for name in ("four_six", "five_five")]
        y1, y2 = height(initial), height(final)
        line(286, y1, 730, y2, color, 5)
        for x, y in ((286, y1), (730, y2)):
            print(f'<circle cx="{x}" cy="{y}" r="9" stroke="#fcfcfa" stroke-width="2" fill="{color}"/>')
        label(266, y1+8, f"{initial:.2f}%", 24, color, 700, "end")
        label(750, y2+8, f"{final:.2f}%", 24, color, 700)
        offset = -21 if rule == "0202" else 40
        label(508, (y1+y2)/2+offset, f"Rule {rule}", 23, color, 700, "middle")
    print('<rect x="38" y="498" width="964" height="162" rx="8" fill="#edf2f2"/>')
    label(63, 536, "A’s rule", 19, muted, 700)
    for x, name in ((450, "Only 5–5 survives"), (700, "Only 4–6 survives"), (975, "Net change")):
        label(x, 536, name, 19, muted, 700, "end")
    for rule, y in (("0202", 584), ("0211", 629)):
        row = data[rule]
        label(63, y, rule, 22, colors[rule], 700)
        for x, col in ((450, "saved"), (700, "lost")):
            label(x, y, f"{float(row[col]):.2%}", 22, ink, 400, "end")
        change = f"{100*float(row['delta']):+.2f} points".replace("-", "−")
        label(975, y, change, 22, colors[rule], 700, "end")
    label(44, 686, "Net changes use unrounded probabilities. B follows the same rule throughout.", 17, muted)
    print("</g></svg>")


if __name__ == "__main__":
    render(Path(sys.argv[1]))
