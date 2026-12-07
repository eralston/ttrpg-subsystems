"""The guide's index-card template: the first sheet a reader meets.

Five areas only: name and a one-line purpose, two ratings, a clock (with a small optional track),
a three-line next-beat menu, and notes, guesses and questions. Proportioned like a 6 x 4 inch card.

render_card()      -> the blank, printable card
render_card(fill)  -> the same card filled in by hand
"""
from xml.sax.saxutils import escape

import handwriting as hw
from template_sheet import B100, B550, B650, FAINT, FONT, HANDS, PAPER, heading, rule, t

W, H = 760, 500
RATING_TOPS = (160, 200)
MENU_TOPS = (350, 378, 406)
NOTE_RULES = (330, 356, 382, 408)
CLOCK = (450, 212, 46)
BOX0, BOXS, BOXY, NBOX = 24, 29, 274, 6


def printed():
    p = [f'<rect width="{W}" height="{H}" rx="14" fill="{PAPER}" stroke="#d9d8d3"/>',
         f'<path d="M14,0 H{W - 14} A14,14 0 0 1 {W},14 V34 H0 V14 A14,14 0 0 1 14,0 Z" fill="{B650}"/>',
         t(24, 23, "CARD FOR A THING", 13, 700, "#ffffff", spacing=2.2),
         t(736, 23, "template v1 · fits a 6 × 4 card · print it, fill it in by hand", 9.5, 400, B100, "end", 0.3)]
    # 1 · name and purpose
    p += [t(24, 66, "NAME"), rule(70, 70, 736),
          t(24, 100, "PURPOSE"), rule(96, 104, 736),
          t(736, 117, "one line: what tension should this create?", 8.5, 400, FAINT, "end", 0, True)]
    # 2 · ratings
    p += heading(24, 372, 146, "RATINGS (1–6)", "one is often enough")
    for top in RATING_TOPS:
        p.append(rule(24, top + 26, 214))
        p += [f'<circle cx="{236 + 20 * j}" cy="{top + 18}" r="7.5" fill="none" stroke="{FAINT}" stroke-width="1.3"/>'
              for j in range(6)]
    # 3 · clock (and an optional track)
    cx, cy, r = CLOCK
    p += heading(400, 736, 146, "CLOCK")
    p += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{FAINT}" stroke-width="1.4"/>',
          f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="{FAINT}"/>',
          t(cx, 274, "draw 4, 6 or 8 slices", 8.5, 400, FAINT, "middle", 0, True),
          t(512, 162, "NAME"), rule(512, 186, 736),
          t(512, 204, "TICKS WHEN"), rule(512, 224, 736),
          t(512, 242, "WHEN FULL"), rule(512, 262, 736)]
    p += heading(24, 372, 258, "TRACK", "optional · use as many boxes as you need")
    for i in range(NBOX):
        x = BOX0 + BOXS * i
        p += [f'<rect x="{x}" y="{BOXY}" width="22" height="22" rx="3" fill="none" stroke="{FAINT}" stroke-width="1.2"/>',
              t(x + 11, 310, str(i + 1), 8.5, 400, FAINT, "middle", 0)]
    p += [t(204, 282, "NAME", 7.5, 700, FAINT, spacing=0.8), rule(204, 300, 372)]
    # 4 · next-beat menu
    p += heading(24, 372, 338, "NEXT-BEAT MENU", "✓ used · strike · add any time")
    for top in MENU_TOPS:
        p += [f'<rect x="24" y="{top + 2}" width="12" height="12" rx="2" fill="none" stroke="{FAINT}" stroke-width="1.2"/>',
              rule(44, top + 15, 372)]
    # 5 · notes, guesses and questions
    p += heading(400, 736, 300, "NOTES, GUESSES, QUESTIONS", "players write here too")
    p += [rule(400, y, 736) for y in NOTE_RULES]
    p += [rule(24, 444, 736, B100, 1.2),
          t(380, 464, "When the clock fills, play a beat from the menu  ·  Strike beats that can't happen  ·  Add new ones any time",
            8.6, 400, B550, "middle", 0),
          t(380, 484, "The Little Guide to Small Sub-Systems", 7.5, 700, FAINT, "middle", 1.2)]
    return p


def handwritten(f):
    gm = HANDS["gm"]
    out = []
    if "name" in f:
        out.append(gm.text(76, 66, f["name"], 30))
    if "purpose" in f:
        out.append(gm.lines(102, [100], 632, f["purpose"], 21, 14)[0])
    for top, (name, value) in zip(RATING_TOPS, f.get("ratings", [])):
        out.append(gm.lines(26, [top + 22], 186, name, 21, 15)[0])
        out += [hw.scribble_circle(236 + 20 * j, top + 18, 7.5, hw.BLUE, seed=top + j) for j in range(value)]
    if "clock" in f:
        c = f["clock"]
        cx, cy, r = CLOCK
        out.append(hw.slice_lines(cx, cy, r, c["slices"], hw.BLUE, seed=7))
        step = 360 / c["slices"]
        out += [hw.hatch_wedge(cx, cy, r, i * step, (i + 1) * step, hw.BLUE, seed=i) for i in range(c["filled"])]
        out.append(gm.lines(516, [182], 218, c["name"], 20, 15)[0])
        out.append(gm.lines(516, [220], 218, c["ticks"], 17, 12)[0])
        out.append(gm.lines(516, [258], 218, c["full"], 17, 12)[0])
    if "track" in f:
        tr = f["track"]
        for i in range(tr.get("filled", 0)):
            x = BOX0 + BOXS * i
            out += [hw.line(x + 3, BOXY + 3, x + 19, BOXY + 19, hw.BLUE, 1.6, i),
                    hw.line(x + 19, BOXY + 3, x + 3, BOXY + 19, hw.BLUE, 1.6, i + 9)]
        used = tr.get("boxes", NBOX)
        if used < NBOX:  # scratch out the boxes this thing doesn't need
            x0, x1 = BOX0 + BOXS * used - 3, BOX0 + BOXS * (NBOX - 1) + 25
            out.append(hw.line(x0, BOXY + 15, x1, BOXY + 7, hw.BLUE, 1.6, 31))
        if tr.get("name"):
            out.append(gm.lines(206, [296], 164, tr["name"], 17, 12)[0])
    for top, item in zip(MENU_TOPS, f.get("menu", [])):
        text, state = item[0], item[1]
        h = HANDS[item[2] if len(item) > 2 else "gm"]
        s, size = h.lines(48, [top + 13], 320, text, 19, 14)
        out.append(s)
        if state == "used":
            out.append(hw.check(24, top + 2, 12, hw.BLUE, seed=top))
        if state == "struck":
            out.append(hw.strike(48, top + 7, h.width(text, size), hw.RED, seed=top))
            if len(item) > 3:
                out.append(HANDS["gm2"].text(48 + h.width(text, size) + 10, top + 13, item[3], 15))
    for y, (text, hand, size) in zip(NOTE_RULES, f.get("notes", [])):
        out.append(HANDS[hand].lines(402, [y - 4], 332, text, size, 12)[0])
    for x, y, text, hand, size in f.get("marks", []):
        out.append(HANDS[hand].text(x, y, text, size))
    return out


def render_card(fill=None, title="Card-for-a-thing template", desc=None):
    hw.begin()
    ink = handwritten(fill) if fill else []
    parts = printed() + [hw.defs()] + ink
    desc = desc or ("A printable index-card template titled Card for a Thing, with five areas: a name and a one-line "
                    "purpose; two ratings with six circles each; an empty circle for a clock with lines for its name, when it "
                    "ticks and what happens when it's full, plus an optional six-box track; a three-line next-beat menu with "
                    "checkboxes; and four lines for notes, guesses and questions. A footer repeats the core rules.")
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc" font-family="{FONT}">',
        f'<title id="title">{escape(title)}</title>', f'<desc id="desc">{escape(desc)}</desc>',
        *parts, "</svg>", ""])
