"""Handwriting and pen marks for SVG figures.

Text is converted to vector outlines from open-license handwriting fonts (tools/fonts, SIL OFL),
with a little per-letter jitter, so it renders identically everywhere (GitHub, VS Code, PDF) and
needs no web fonts. Pen marks (checks, scribbles, hatching, strikes) are wobbly paths.
Everything is seeded, so regenerating a figure gives the same result.
"""
import math
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parent / "fonts"

# Inks
BLUE = "#1f3f99"     # the GM's ballpoint
RED = "#b8322a"      # the GM's second pen, for later edits
BLACK = "#1d1d1f"    # a player's pen
PENCIL = "#5e5e5e"   # another player's pencil


_DEFS = {}


def begin():
    """Start a new SVG document: forget glyphs defined for the previous one."""
    _DEFS.clear()


def defs():
    """The <defs> block holding every glyph outline used since begin()."""
    return f'<defs>{"".join(_DEFS.values())}</defs>' if _DEFS else ""


class Hand:
    """One person's handwriting: a font, an ink and a jitter level."""

    _cache = {}

    def __init__(self, font_file, ink=BLUE, jitter=1.0, seed=1):
        if font_file not in Hand._cache:
            f = TTFont(FONTS / font_file)
            Hand._cache[font_file] = (f, f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
        self.font, self.gs, self.cmap, self.hmtx, self.upem = Hand._cache[font_file]
        self.font_key = Path(font_file).stem.split("-")[0].lower()
        self.ink, self.jitter, self.seed = ink, jitter, seed

    def _adv(self, ch):
        if ch == "→":
            return self.upem * 0.9
        g = self.cmap.get(ord(ch)) or self.cmap.get(ord("?"))
        return self.hmtx[g][0]

    def width(self, s, size):
        return sum(self._adv(c) for c in s) * size / self.upem

    def wrap(self, s, width, size):
        words, lines, cur = s.split(), [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if self.width(trial, size) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        return lines + ([cur] if cur else [])

    def _glyph_id(self, g):
        """Register glyph g once per document (in font units) and return its id."""
        gid = f"{self.font_key}-{g}".replace(".", "_")
        if gid not in _DEFS:
            pen = SVGPathPen(self.gs, ntos=lambda n: str(round(n)))
            self.gs[g].draw(pen)
            _DEFS[gid] = f'<path id="{gid}" d="{pen.getCommands()}"/>'
        return gid

    def text(self, x, y, s, size=20, ink=None, slope=None):
        """Return SVG drawing string s with its baseline starting at (x, y).

        Each letter is a <use> of a glyph outline defined once in the document (see begin()/defs()),
        placed with a little rotation, scale and baseline jitter so no two letters are identical.
        """
        rnd = random.Random(f"{self.seed}|{s}|{x:.0f}|{y:.0f}")
        j = self.jitter
        slope = rnd.uniform(-0.012, 0.012) * j if slope is None else slope
        k = size / self.upem
        uses, extra = [], []
        cx = x
        for ch in s:
            adv = self._adv(ch) * k
            by = y + (cx - x) * slope + rnd.uniform(-0.6, 0.6) * j
            if ch == "→":
                extra.append(arrow(cx + 1, by - size * 0.28, adv - 3, ink or self.ink, size / 14, rnd))
            elif ch != " ":
                g = self.cmap.get(ord(ch)) or self.cmap.get(ord("?"))
                th = math.radians(rnd.uniform(-2.2, 2.2) * j)
                kk = k * rnd.uniform(0.97, 1.03)
                m = (kk * math.cos(th), kk * math.sin(th), kk * math.sin(th), -kk * math.cos(th),
                     cx + rnd.uniform(-0.3, 0.3) * j, by)
                uses.append(f'<use xlink:href="#{self._glyph_id(g)}" transform="matrix('
                            + " ".join(f"{v:.4f}" if i < 4 else f"{v:.1f}" for i, v in enumerate(m)) + ')"/>')
            cx += adv * rnd.uniform(0.985, 1.02)
        out = f'<g fill="{ink or self.ink}">{"".join(uses)}</g>' if uses else ""
        return out + "".join(extra)

    def lines(self, x, ys, width, s, size=20, min_size=13, ink=None):
        """Write s across the given baselines, shrinking the size if needed to fit."""
        while size > min_size and len(self.wrap(s, width, size)) > len(ys):
            size -= 1
        parts = []
        for y, ln in zip(ys, self.wrap(s, width, size)):
            parts.append(self.text(x, y, ln, size, ink))
        return "".join(parts), size


# ---------------------------------------------------------------- pen marks
def _wobble(points, rnd, amp=0.8, steps=3):
    pts = []
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        for i in range(steps):
            t = i / steps
            pts.append((x1 + (x2 - x1) * t + rnd.uniform(-amp, amp), y1 + (y2 - y1) * t + rnd.uniform(-amp, amp)))
    pts.append(points[-1])
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for (ax, ay), (bx, by) in zip(pts[1:], pts[2:] + [pts[-1]]):
        d += f" Q{ax:.1f},{ay:.1f} {(ax + bx) / 2:.1f},{(ay + by) / 2:.1f}"
    return d


def stroke(d, ink, w=1.6, opacity=1):
    return (f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{opacity}"/>')


def line(x1, y1, x2, y2, ink=BLUE, w=1.6, seed=0, amp=0.7):
    rnd = random.Random(f"line{seed}{x1:.0f}{y1:.0f}{x2:.0f}{y2:.0f}")
    return stroke(_wobble([(x1, y1), (x2, y2)], rnd, amp, 4), ink, w)


def arrow(x, y, w, ink, sw, rnd):
    d = _wobble([(x, y), (x + w, y + rnd.uniform(-0.6, 0.6))], rnd, 0.4, 3)
    hx, hy = x + w, y
    head = f"M{hx - w * 0.3:.1f},{hy - w * 0.22:.1f} L{hx:.1f},{hy:.1f} L{hx - w * 0.28:.1f},{hy + w * 0.24:.1f}"
    return stroke(d, ink, sw) + stroke(head, ink, sw)


def check(x, y, s=14, ink=BLUE, seed=0):
    """A quick check mark that overshoots a box at (x, y) of size s."""
    rnd = random.Random(f"check{seed}{x:.0f}{y:.0f}")
    pts = [(x + 1, y + s * 0.5), (x + s * 0.38, y + s * 0.95), (x + s * 1.25, y - s * 0.35)]
    return stroke(_wobble(pts, rnd, 0.6, 2), ink, 2.1)


def strike(x, y, w, ink=RED, seed=0):
    rnd = random.Random(f"strike{seed}{x:.0f}{y:.0f}")
    return stroke(_wobble([(x - 3, y + rnd.uniform(-1, 1)), (x + w + 4, y + rnd.uniform(-2, 1))], rnd, 0.9, 5), ink, 1.8)


def scribble_circle(cx, cy, r, ink=BLUE, seed=0):
    """Fill a printed circle with a quick back-and-forth scribble that slightly overshoots."""
    rnd = random.Random(f"scrib{seed}{cx:.0f}{cy:.0f}")
    pts, n = [], 8
    for i in range(n):
        yy = cy - r + (2 * r) * (i + 0.5) / n
        half = math.sqrt(max(r * r - (yy - cy) ** 2, 0)) * rnd.uniform(0.8, 1.0) + 0.4
        xs = (cx - half, cx + half) if i % 2 == 0 else (cx + half, cx - half)
        pts += [(xs[0] + rnd.uniform(-0.8, 0.8), yy + rnd.uniform(-0.6, 0.6)), (xs[1] + rnd.uniform(-0.8, 0.8), yy + rnd.uniform(-0.6, 0.6))]
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} " + " ".join(f"L{px:.1f},{py:.1f}" for px, py in pts[1:])
    return stroke(d, ink, 1.5, 0.9)


def hatch_wedge(cx, cy, r, a0, a1, ink=BLUE, seed=0, gap=3.6):
    """Hatch one clock slice from angle a0 to a1 (degrees, clockwise from 12 o'clock)."""
    rnd = random.Random(f"hatch{seed}{a0:.0f}")
    cid = f"w{abs(hash((cx, cy, a0, a1, seed))) % 10**8}"
    p = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    clip = (f'<clipPath id="{cid}"><path d="M{cx:.1f},{cy:.1f} L{x0:.1f},{y0:.1f} '
            f'A{r},{r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.1f},{y1:.1f} Z"/></clipPath>')
    strokes = []
    k = -2 * r
    while k < 2 * r:
        o = k + rnd.uniform(-0.8, 0.8)
        strokes.append(f"M{cx - r + o:.1f},{cy + r:.1f} L{cx + r + o:.1f},{cy - r + rnd.uniform(-1, 1):.1f}")
        k += gap
    body = stroke(" ".join(strokes), ink, 1.3, 0.85)
    return f'<defs>{clip}</defs><g clip-path="url(#{cid})">{body}</g>'


def slice_lines(cx, cy, r, n, ink=BLUE, seed=0):
    """Hand-drawn spokes dividing a printed circle into n slices."""
    out = []
    for i in range(n):
        a = math.radians(360 * i / n)
        out.append(line(cx, cy, cx + (r + 1.5) * math.sin(a), cy - (r + 1.5) * math.cos(a), ink, 1.5, seed + i, 0.6))
    return "".join(out)


def loop_around(cx, cy, rx, ry, ink=RED, seed=0):
    """A loose hand-drawn ring around something, not quite closed."""
    rnd = random.Random(f"loop{seed}{cx:.0f}")
    pts = []
    start = rnd.uniform(0, 360)
    for i in range(26):
        a = math.radians(start + i * 15.5)
        pts.append((cx + rx * math.cos(a) * rnd.uniform(0.96, 1.04), cy + ry * math.sin(a) * rnd.uniform(0.94, 1.05)))
    return stroke(_wobble(pts, rnd, 0.3, 1), ink, 1.5)
