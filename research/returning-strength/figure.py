"""Rebuild handovers.svg with the same tick used in check.py. No packages."""
from pathlib import Path
from check import A, B, C, AB, AC, BC, ABC, INPUT1, INPUT2, prepare, tick

INK, SOFT, LINE = '#112939', '#425a65', '#c4d2d3'
TEAL, SEA, RUST, PEACH = '#006b67', '#d2f0e8', '#9c3d14', '#fbe3d3'
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="814" viewBox="0 0 1040 814">
<title>How the time between handovers changes their joint order</title>
<desc>Four network snapshots show a link fading to zero and being rebuilt. The networks rotate through the same active pairs at different rates. After removing waiting time, the first thirteen intervals of the second network contain 1, 2, 3, 4, 7, 8, 12, 18, 24, 36, 49, 70 and 100 handovers of the first.</desc>
<rect width="1040" height="814" fill="#ffffff"/>
<g font-family="DejaVu Sans, sans-serif">''']


def text(x, y, label, size=17, col=INK, bold=False, align='middle'):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
               f'font-weight="{700 if bold else 400}" fill="{col}">{label}</text>')


def line(x, y, x1, y1, col=LINE, w=1):
    svg.append(f'<line x1="{x}" y1="{y}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="{w}"/>')


def rect(x, y, w, h, color):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')


def states(seq, g):
    s = prepare(seq, g)
    out, times = [], [0]
    for t in range(60000):
        if t < 50:
            out.append(s)
        if s[0] == ABC:
            times.append(t+1)
        s = tick(s, gain=g)
    return out, times


def triangle(cx, s, t):
    x, ab, ac, bc = s
    nodes = [(cx, 98), (cx-65, 202), (cx+65, 202)]
    text(cx, 65, f'Step {t}', 17, SOFT, True)
    for i, j, w, dx, dy in [(0, 1, ab, -20, 1), (0, 2, ac, 20, 1), (1, 2, bc, 0, 24)]:
        a, b = nodes[i]
        c, d = nodes[j]
        if w:
            line(a, b, c, d, TEAL, w*1.7)
        text((a+c)/2+dx, (b+d)/2+dy, w, 18, INK if w else RUST, True)
    for (a, b), mask, name in zip(nodes, (A, B, C), 'ABC'):
        color = TEAL if x & mask else '#fff'
        svg.append(f'<circle cx="{a}" cy="{b}" r="16" stroke="{TEAL}" stroke-width="2" fill="{color}"/>')
        text(a, b+6, name, 17, '#fff' if x & mask else INK, True)


u, first = states(INPUT1, 1)
v, second = states(INPUT2, 2)
text(30, 34, 'One link disappears just before it is rebuilt', 24, bold=True, align='start')
for cx, t in zip((138, 392, 646, 900), (0, 2, 3, 4)):
    triangle(cx, u[t], t)
for x, label in zip((138, 392, 646, 900), ('AB stays on', 'BC reaches zero', 'C joins via A', 'A drops out')):
    text(x, 260, label, 17, SOFT)

line(30, 284, 1010, 284)
text(30, 322, 'Both networks visit AB, BC, CA in the same order', 24, bold=True, align='start')
text(30, 351, 'Each dark strip is one step with all three nodes active. The next pair starts immediately after it.',
     16, SOFT, align='start')
for y, rows, color, faint, tag in [(375,u,TEAL,SEA,'Gain 1'),(430,v,RUST,PEACH,'Gain 2')]:
    text(32, y+27, tag, 18, color, True, 'start')
    for t in range(44):
        rect(128+20*t, y, 20, 40, color if rows[t][0] == ABC else faint)
    left = 0
    for t in range(45):
        if t == 44 or rows[t][0] == ABC:
            if t-left >= 2:
                label = {AB:'AB',BC:'BC',AC:'CA'}[rows[left][0]]
                text(128+10*(t+left), y+26, label, 16, color, True)
            left = t+1
for t in range(0,45,4):
    text(128+20*t, 495, t, 14, SOFT)
text(32, 495, 'Step', 15, SOFT, align='start')
line(30, 519, 1010, 519)
text(30, 557, 'Remove waiting times and count who changes next', 24, bold=True, align='start')
text(30, 586, 'Number of Gain 1 handovers strictly between successive Gain 2 handovers. Ties are excluded.',
     16, SOFT, align='start')
gaps = [sum(a < t < b for t in first) for a,b in zip(second,second[1:])]
for j, num in enumerate(gaps):
    cx = 168+67*j
    rect(cx-20, 748-num*1.25, 40, num*1.25, TEAL)
    text(cx, 739-num*1.25, num, 17, TEAL, True)
    text(cx, 777, j+1, 15, RUST)
line(134,748,1008,748)
text(30, 777, 'Interval', 16, RUST, True, 'start')
svg.append('</g></svg>')
Path(__file__).with_name('handovers.svg').write_text('\n'.join(svg)+'\n', encoding='utf-8')
