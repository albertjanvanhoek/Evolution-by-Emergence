"""Print the same three lost roles in two layouts. Units are side-length squared."""
from rebuild import centered, required, travel


def draw():
    print('<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="588" '
          'viewBox="0 0 1040 588" role="img" aria-labelledby="title description">')
    print('<title id="title">Same three lost roles, one deadline</title>')
    print('<desc id="description">Of fifteen sites, roles zero through two are lost. '
          'The regular layout requires 5.827 units. Reversing three edge directions '
          'reduces this to 5.338 units and fits the 5.5 unit transport budget.</desc>')
    print('<rect width="1040" height="588" fill="#f7fafb" rx="14"/>')
    print('<g font-family="DejaVu Sans, sans-serif" fill="#17344a">')
    print('<text x="34" y="46" font-weight="bold" font-size="27">'
          'Rebuild all 15 roles in one slot</text>')
    print('<text x="34" y="80" font-size="18">'
          'After paying for bodies and links, 5.5 units remain for delivery.</text>')
    print('<path d="M520 109V505" stroke="#cfdee3"/>')
    for cx, x, name in [(260, 0, "Regular"), (780, 1057, "Three directions reversed")]:
        points = centered(x, 15)
        rot = -1j*abs(points[1])/points[1].conjugate()
        v = [complex(cx, 305) + 52*z.conjugate()*rot for z in points]
        coords = " ".join(f"{z.real:.2f},{z.imag:.2f}" for z in v)
        print(f'<text x="{cx}" y="132" text-anchor="middle" font-size="21" '
              f'font-weight="bold">{name}</text>')
        print(f'<polygon points="{coords}" fill="white" stroke="#9cb1bf" '
              'stroke-width="2.4"/>')
        for src, dst in [(14, 0), (14, 1), (3, 2)]:
            u = (v[dst]-v[src]) / abs(v[dst]-v[src])
            tip = v[dst]-10*u
            l, r = tip-10*u+5j*u, tip-10*u-5j*u
            print(f'<path d="M{v[src].real:.2f} {v[src].imag:.2f} '
                  f'L{tip.real:.2f} {tip.imag:.2f}" stroke="#00746d" stroke-width="3"/>')
            print(f'<polygon points="{tip.real:.2f},{tip.imag:.2f} {l.real:.2f},{l.imag:.2f} '
                  f'{r.real:.2f},{r.imag:.2f}" fill="#00746d"/>')
        for j, z in enumerate(v):
            style = ('r="7" stroke="#ba4b21" stroke-width="3.5" fill="#fff5ec"'
                     if j < 3 else 'r="6" fill="#17344a"')
            print(f'<circle cx="{z.real:.2f}" cy="{z.imag:.2f}" {style}/>')
        longest = abs(points[14] - points[1])
        print(f'<text x="{cx}" y="295" fill="#476275" text-anchor="middle" '
              'font-size="16">Longest delivery</text>')
        print(f'<text x="{cx}" y="324" font-weight="bold" text-anchor="middle" '
              f'font-size="18">{longest:.3f} sides</text>')
        work = required(travel(x, 15), (0, 1, 2), 1)
        color, outcome = (("#00746d", "fits") if work <= 5.5 else ("#ad3e1a", "falls short"))
        print(f'<text x="{cx}" y="482" fill="{color}" font-weight="bold" '
              f'text-anchor="middle" font-size="22">{work:.3f} units required</text>')
        print(f'<text x="{cx}" y="511" text-anchor="middle" font-size="18">'
              f'Budget {outcome}</text>')
    print('<circle cx="142" cy="556" r="6" fill="#17344a"/>'
          '<circle cx="392" cy="556" r="7" stroke="#ba4b21" stroke-width="3.5" fill="#fff5ec"/>'
          '<path d="M608 556H636" stroke="#00746d" stroke-width="3"/>'
          '<path d="M638 556L628 551V561Z" fill="#00746d"/>')
    print('<g font-size="17"><text x="160" y="562">Surviving producer</text>'
          '<text x="411" y="562">Lost position</text>'
          '<text x="650" y="562">Delivery of a replacement</text></g></g></svg>')


if __name__ == "__main__":
    draw()
