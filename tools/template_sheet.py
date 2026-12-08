"""The guide's printable "sheet for a thing" template, and hand-filled copies of it.

render()          -> the blank, printable template (typeset, as if made in Canva or Word)
render(fill)      -> the same page with handwriting and pen marks laid over it

The fill is a dict (see FIELDS below for what each key writes into). Every filled example in the
guide uses this one template, which is the point: make the template once, then fill it by hand.
"""
from xml.sax.saxutils import escape

import handwriting as hw

W, H = 760, 1000
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
PAPER, LABEL, RULE, FAINT = "#fffefb", "#6b6a65", "#bdbbb3", "#8f8d86"
B100, B250, B550, B650 = "#cde2fb", "#86b6ef", "#1c5cab", "#104281"

HANDS = {
    "gm": hw.Hand("Caveat-Variable.ttf", hw.BLUE, 1.0, seed=3),
    "gm2": hw.Hand("Caveat-Variable.ttf", hw.RED, 1.0, seed=4),
    "ash": hw.Hand("PatrickHand-Regular.ttf", hw.BLACK, 0.8, seed=5),
    "dee": hw.Hand("Kalam-Regular.ttf", hw.PENCIL, 0.9, seed=6),
}

# ---------------------------------------------------------------- layout (shared by blank and filled)
RATING_TOPS = [262, 328, 394]
MENU_TOPS = [496 + 28 * i for i in range(6)]
STEP_TOPS = [606 + 26 * i for i in range(4)]
NOTE_RULES = [846, 872, 898, 924]
CLOCK = (460, 322, 56)
BOX0, BOXS, BOXY = 400, 29, 454


def t(x, y, s, size=10, weight=700, fill=LABEL, anchor="start", spacing=1.0, italic=False):
    it = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{spacing}"{it}>{escape(s)}</text>')


def rule(x1, y, x2, color=RULE, w=1):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="{w}"/>'


def heading(x1, x2, y, label, hint=None):
    out = [f'<rect x="{x1}" y="{y - 9}" width="6" height="10" rx="1" fill="{B250}"/>',
           t(x1 + 12, y, label, 11, 700, B550, spacing=1.3), rule(x1, y + 6, x2, B100, 1.2)]
    if hint:
        out.append(t(x2, y, hint, 8.5, 400, FAINT, "end", 0, True))
    return out


def printed():
    p = [f'<rect width="{W}" height="{H}" rx="14" fill="{PAPER}" stroke="#d9d8d3"/>',
         f'<path d="M14,0 H{W - 14} A14,14 0 0 1 {W},14 V44 H0 V14 A14,14 0 0 1 14,0 Z" fill="{B650}"/>',
         t(24, 28, "SHEET FOR A THING", 14, 700, "#ffffff", spacing=2.2),
         t(736, 28, "template v1 · print it, then fill it in by hand", 10, 400, B100, "end", 0.3)]
    # identity
    p += [t(24, 76, "NAME"), rule(70, 80, 520), t(540, 76, "TYPE"), rule(580, 80, 736),
          t(580, 93, "faction · place · plot thread · relationship · …", 8.5, 400, FAINT, spacing=0, italic=True),
          t(24, 116, "PURPOSE: WHAT TENSION SHOULD THIS CREATE?"), rule(24, 140, 736), rule(24, 164, 736)]
    for x1, x2, lab in ((24, 232, "TURN"), (248, 488, "USED WHEN"), (504, 736, "NOT USED WHEN")):
        p += [t(x1, 190, lab), rule(x1, 214, x2)]
    # ratings
    p += heading(24, 360, 246, "RATINGS (1–6)")
    for top in RATING_TOPS:
        p.append(rule(24, top + 28, 214))
        for j in range(6):
            p.append(f'<circle cx="{236 + 20 * j}" cy="{top + 22}" r="7.5" fill="none" stroke="{FAINT}" stroke-width="1.3"/>')
        p += [t(24, top + 40, "ROLLS FOR / DAMAGED BY", 7.5, 700, FAINT, spacing=0.8), rule(24, top + 60, 360)]
    # next-beat menu
    p += heading(24, 360, 476, "NEXT-BEAT MENU", "✓ used · strike what can't happen · add any time")
    for top in MENU_TOPS:
        p += [f'<rect x="24" y="{top + 2}" width="12" height="12" rx="2" fill="none" stroke="{FAINT}" stroke-width="1.2"/>',
              rule(44, top + 15, 360)]
    # clock
    cx, cy, r = CLOCK
    p += heading(400, 736, 246, "CLOCK")
    p += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{FAINT}" stroke-width="1.4"/>',
          f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="{FAINT}"/>',
          t(cx, 394, "draw the slices you need: 4, 6 or 8", 8.5, 400, FAINT, "middle", 0, True),
          t(532, 266, "NAME"), rule(532, 290, 736),
          t(532, 308, "FILLS WHEN"), rule(532, 330, 736), rule(532, 352, 736),
          t(532, 372, "WHEN FULL"), rule(532, 394, 736), rule(532, 416, 736)]
    # track
    p += heading(400, 736, 436, "TRACK", "use as many boxes as you need")
    for i in range(8):
        x = BOX0 + BOXS * i
        p += [f'<rect x="{x}" y="{BOXY}" width="22" height="22" rx="3" fill="none" stroke="{FAINT}" stroke-width="1.2"/>',
              t(x + 11, 490, str(i + 1), 8.5, 400, FAINT, "middle", 0)]
    p += [t(400, 512, "NAME"), rule(440, 516, 736)]
    for y in (540, 566):
        p += [t(400, y, "AT"), rule(420, y + 4, 444), t(448, y, ":"), rule(458, y + 4, 736)]
    # turn
    p += heading(400, 736, 588, "TURN")
    for i, top in enumerate(STEP_TOPS):
        p += [f'<circle cx="409" cy="{top + 8}" r="8" fill="{B100}"/>',
              t(409, top + 12, str(i + 1), 10, 700, B650, "middle", 0), rule(424, top + 15, 736)]
    # in / out, notes, footer
    p += heading(24, 360, 732, "CHARACTERS PUT IN") + heading(400, 736, 732, "CHARACTERS GET OUT")
    p += [rule(24, 758, 360), rule(24, 782, 360), rule(400, 758, 736), rule(400, 782, 736)]
    p += heading(24, 736, 812, "NOTES, GUESSES AND QUESTIONS", "players: write your theories here")
    p += [rule(24, y, 736) for y in NOTE_RULES]
    p += [rule(24, 944, 736, B100, 1.2),
          t(380, 964, "When the clock fills, play a beat from the menu  ·  Strike beats that can't happen; add new ones any time"
                      "  ·  After three sessions, ask: what did nobody touch?", 8.6, 400, B550, "middle", 0),
          t(380, 982, "The Little Guide to Small Sub-Systems", 8, 700, FAINT, "middle", 1.2)]
    return p


# ---------------------------------------------------------------- handwriting over the template
def handwritten(f):
    gm = HANDS["gm"]
    out = []
    w = lambda hand, x, y, s, size=20: HANDS[hand].text(x, y, s, size)
    if "name" in f:
        out.append(w("gm", 76, 75, f["name"], 30))
    if "type" in f:
        out.append(w("gm", 584, 75, f["type"], 21))
    if "purpose" in f:
        out.append(gm.lines(26, [136, 160], 708, f["purpose"], 22)[0])
    for key, x, width in (("turn", 26, 204), ("used", 250, 236), ("notused", 506, 228)):
        if key in f:
            out.append(gm.lines(x, [210], width, f[key], 20, 14)[0])
    for top, rating in zip(RATING_TOPS, f.get("ratings", [])):
        name, value, rolls = rating
        out.append(gm.lines(26, [top + 24], 186, name, 21, 15)[0])
        out += [hw.scribble_circle(236 + 20 * j, top + 22, 7.5, hw.BLUE, seed=top + j) for j in range(value)]
        out.append(gm.lines(26, [top + 57], 330, rolls, 17, 13)[0])
    for top, item in zip(MENU_TOPS, f.get("menu", [])):
        text, state, hand = item[0], item[1], item[2] if len(item) > 2 else "gm"
        h = HANDS[hand]
        s, size = h.lines(48, [top + 13], 308, text, 19, 14)
        out.append(s)
        if state == "used":
            out.append(hw.check(24, top + 2, 12, hw.BLUE, seed=top))
        if state == "struck":
            out.append(hw.strike(48, top + 7, h.width(text, size), hw.RED, seed=top))
            if len(item) > 3:
                nx = 48 + h.width(text, size) + 10
                out.append(HANDS["gm2"].text(nx, top + 13, item[3], 15))
    if "clock" in f:
        c = f["clock"]
        cx, cy, r = CLOCK
        out.append(hw.slice_lines(cx, cy, r, c["slices"], hw.BLUE, seed=7))
        step = 360 / c["slices"]
        out += [hw.hatch_wedge(cx, cy, r, i * step, (i + 1) * step, hw.BLUE, seed=i) for i in range(c["filled"])]
        out.append(gm.lines(536, [286], 198, c["name"], 22, 15)[0])
        out.append(gm.lines(536, [326, 348], 198, c["fills"], 19, 13)[0])
        out.append(gm.lines(536, [390, 412], 198, c["full"], 18, 13)[0])
    if "track" in f:
        tr = f["track"]
        if tr.get("name"):
            out.append(gm.lines(444, [512], 290, tr["name"], 19, 13)[0])
        for i in range(tr.get("filled", 0)):
            x = BOX0 + BOXS * i
            out += [hw.line(x + 3, BOXY + 3, x + 19, BOXY + 19, hw.BLUE, 1.6, i), hw.line(x + 19, BOXY + 3, x + 3, BOXY + 19, hw.BLUE, 1.6, i + 9)]
        for y, (num, text) in zip((540, 566), tr.get("at", [])):
            out += [w("gm", 424, y, num, 19), gm.lines(460, [y], 274, text, 18, 13)[0]]
    for top, step_text in zip(STEP_TOPS, f.get("steps", [])):
        out.append(gm.lines(428, [top + 12], 306, step_text, 18, 13)[0])
    for key, x in (("put_in", 26), ("get_out", 402)):
        if key in f:
            out.append(gm.lines(x, [754, 778], 330, f[key], 19, 13)[0])
    for y, (text, hand, size) in zip(NOTE_RULES, f.get("notes", [])):
        out.append(HANDS[hand].text(28, y - 4, text, size))
    return out


def render(fill=None, title="Sheet-for-a-thing template", desc=None):
    hw.begin()
    ink = handwritten(fill) if fill else []
    parts = printed() + [hw.defs()] + ink
    desc = desc or ("A printable one-page template titled Sheet for a Thing. Blank fields for name, type, purpose, turn, "
                    "when it is used and not used; three ratings with six circles each; a six-line next-beat menu with "
                    "checkboxes; an empty circle for a clock with fields for its name, when it fills and what happens when "
                    "full; an eight-box track; four turn steps; what characters put in and get out; and lined space for "
                    "notes, guesses and questions. A footer repeats the core rules.")
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-labelledby="title desc" font-family="{FONT}">',
        f'<title id="title">{escape(title)}</title>', f'<desc id="desc">{escape(desc)}</desc>',
        *parts, "</svg>", ""])
