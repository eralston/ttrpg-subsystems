"""Generate the railroad-to-sandbox dial as a standalone SVG (five segments on a semicircle, with a needle)."""
import math
import sys

W, H = 760, 420
CX, CY = 380, 340
R_OUT, R_IN = 290, 140
GAP = 1.2  # degrees between segments

# Validated ordinal blue ramp (steps 250-650); dark ink on the two lightest, white on the rest.
segments = [
    ("1", "Cutscenes", "#86b6ef", "#0b0b0b"),
    ("2", "Guided", "#5598e7", "#0b0b0b"),
    ("3", "Shared", "#2a78d6", "#ffffff"),
    ("4", "Open", "#1c5cab", "#ffffff"),
    ("5", "Emergent", "#104281", "#ffffff"),
]


def pt(r, deg):
    a = math.radians(deg)
    return CX + r * math.cos(a), CY - r * math.sin(a)


def arc(a0, a1):
    # a0 > a1 (degrees, counter-clockwise from +x); draw outer arc a0 -> a1, inner arc back
    x0, y0 = pt(R_OUT, a0); x1, y1 = pt(R_OUT, a1)
    x2, y2 = pt(R_IN, a1); x3, y3 = pt(R_IN, a0)
    return (f"M{x0:.1f},{y0:.1f} A{R_OUT},{R_OUT} 0 0 1 {x1:.1f},{y1:.1f} "
            f"L{x2:.1f},{y2:.1f} A{R_IN},{R_IN} 0 0 0 {x3:.1f},{y3:.1f} Z")


font = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    f'aria-labelledby="t d" font-family="{font}">',
    '<title id="t">The railroad-to-sandbox dial</title>',
    '<desc id="d">A semicircular dial with five settings from left to right: 1 Cutscenes, 2 Guided, 3 Shared, '
    '4 Open, 5 Emergent. The left end is labelled Railroad, more pre-written; the right end is labelled Sandbox, '
    'more emergent. A needle points straight up at the middle setting, with the caption: set it anywhere.</desc>',
    f'<rect width="{W}" height="{H}" rx="16" fill="#fcfcfb" stroke="#d9d8d3"/>',
]
step = 180 / len(segments)
for i, (num, name, fill, ink) in enumerate(segments):
    a0 = 180 - i * step - (GAP / 2 if i else 0)
    a1 = 180 - (i + 1) * step + (GAP / 2 if i < len(segments) - 1 else 0)
    out.append(f'<path d="{arc(a0, a1)}" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
    mid = (a0 + a1) / 2
    lx, ly = pt((R_OUT + R_IN) / 2, mid)
    out.append(f'<text x="{lx:.1f}" y="{ly - 6:.1f}" text-anchor="middle" font-size="26" font-weight="700" fill="{ink}">{num}</text>')
    out.append(f'<text x="{lx:.1f}" y="{ly + 16:.1f}" text-anchor="middle" font-size="15" font-weight="600" fill="{ink}">{name}</text>')

# needle pointing at the middle (90 degrees)
nx, ny = pt(R_IN - 18, 90)
out += [
    f'<line x1="{CX}" y1="{CY}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#1b1f24" stroke-width="5" stroke-linecap="round"/>',
    f'<circle cx="{CX}" cy="{CY}" r="16" fill="#1b1f24"/>',
    f'<circle cx="{CX}" cy="{CY}" r="6" fill="#ffffff"/>',
    f'<text x="{CX}" y="{CY + 46}" text-anchor="middle" font-size="15" font-style="italic" fill="#3a4350">Set it anywhere</text>',
    # end labels
    f'<text x="{CX - R_OUT + 70}" y="{CY + 34}" text-anchor="middle" font-size="17" font-weight="700" fill="#16324f">RAILROAD</text>',
    f'<text x="{CX - R_OUT + 70}" y="{CY + 56}" text-anchor="middle" font-size="14" fill="#3a4350">more pre-written</text>',
    f'<text x="{CX + R_OUT - 70}" y="{CY + 34}" text-anchor="middle" font-size="17" font-weight="700" fill="#1f5c94">SANDBOX</text>',
    f'<text x="{CX + R_OUT - 70}" y="{CY + 56}" text-anchor="middle" font-size="14" fill="#3a4350">more emergent</text>',
    '</svg>',
]
open(sys.argv[1] if len(sys.argv) > 1 else "assets/railroad-sandbox-dial.svg", "w").write("\n".join(out) + "\n")
