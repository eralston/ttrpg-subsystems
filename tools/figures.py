"""Generate every figure in the guide as a standalone SVG in assets/.

Run from the repo root:  .venv/bin/python tools/figures.py
(one-time setup: python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt)

One shared style: a light surface, one blue ramp (validated ordinal steps), orange as the
second series, ink-colored text, and a <title>/<desc> in every SVG for screen readers.
Sheets for things are drawn as one printed template (tools/template_sheet.py) filled in by
hand (tools/handwriting.py).
"""
from pathlib import Path
from xml.sax.saxutils import escape
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import template_card  # noqa: E402
import template_sheet  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
SURF, PANEL = "#fcfcfb", "#f3f2ee"
INK, INK2, MUTED, RULE = "#0b0b0b", "#52514e", "#8a8984", "#d9d8d3"
B100, B150, B250, B350, B450, B550, B650 = "#cde2fb", "#b7d3f6", "#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#104281"
ORANGE = "#eb6834"


# ---------------------------------------------------------------- primitives
def t(x, y, s, size=13, weight=400, fill=INK, anchor="start", italic=False, spacing=0):
    st = ' font-style="italic"' if italic else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{st}{ls}>{escape(str(s))}</text>')


def tw(s, size=13, bold=False):
    """Approximate rendered text width."""
    return len(str(s)) * size * (0.56 if bold else 0.5)


def wrap(s, width, size=13, bold=False):
    words, lines, cur = str(s).split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, size, bold) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def para(x, y, s, width, size=13, lh=None, **kw):
    lh = lh or round(size * 1.35)
    lines = wrap(s, width, size, kw.get("weight", 400) >= 600)
    return [t(x, y + i * lh, ln, size, **kw) for i, ln in enumerate(lines)], len(lines) * lh


def rect(x, y, w, h, fill="none", stroke="none", rx=0, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def line(x1, y1, x2, y2, stroke=RULE, sw=1, dash=None, cap="butt"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}"{d}/>'


def circle(cx, cy, r, fill="none", stroke="none", sw=1):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def clock(cx, cy, r, n, filled, fill=B450):
    out = []
    for i in range(n):
        a0 = -90 + 360 * i / n
        a1 = -90 + 360 * (i + 1) / n
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        large = 1 if (a1 - a0) > 180 else 0
        f = fill if i < filled else SURF
        out.append(f'<path d="M{cx:.1f},{cy:.1f} L{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f} Z" '
                   f'fill="{f}" stroke="{INK2}" stroke-width="1.5"/>')
    return out


def doc(w, h, title, desc, parts):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:.0f}" width="{w}" height="{h:.0f}" '
        f'role="img" aria-labelledby="title desc" font-family="{FONT}">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(desc)}</desc>',
        rect(0, 0, w, h, SURF, RULE, 16),
        *parts, "</svg>", ""])


def save(name, svg):
    (ASSETS / name).write_text(svg)
    print("wrote", name)


def arrow_marker(id_="arr", color=INK2):
    return (f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>')


# ---------------------------------------------------------------- sheets for things
W, PAD, GAP = 760, 24, 20
COLW = (W - 2 * PAD - GAP) / 2


def heading(x, y, label, w):
    return [t(x, y, label.upper(), 11, 700, B550, spacing=1.2), line(x, y + 6, x + w, y + 6, RULE)], 24


def sec_ratings(x, y, w, items):
    out, h = [], 0
    for name, val, desc in items:
        out.append(t(x, y + h + 13, name, 13, 700))
        for i in range(6):
            cx = x + w - 6 * 18 + i * 18 + 7
            out.append(circle(cx, y + h + 8, 7, B450 if i < val else SURF, INK2, 1.3))
        p, ph = para(x, y + h + 32, desc, w, 12, fill=INK2)
        out += p
        h += 22 + ph + 10
    return out, h


def sec_track(x, y, w, tr):
    kind, name, n, filled, desc = tr["kind"], tr["name"], tr.get("n", 6), tr.get("filled", 0), tr.get("desc", "")
    out = []
    if kind == "clock":
        r = 32
        out += clock(x + r + 2, y + r + 4, r, n, filled)
        out.append(t(x + 2 * r + 18, y + 14, name, 13, 700))
        p, ph = para(x + 2 * r + 18, y + 33, desc, w - 2 * r - 18, 12, fill=INK2)
        return out + p, max(2 * r + 14, 24 + ph) + 8
    out.append(t(x, y + 13, name, 13, 700))
    if kind == "boxes":
        for i in range(n):
            out.append(rect(x + i * 27, y + 22, 21, 21, B450 if i < filled else SURF, INK2, 3, 1.3))
            out.append(t(x + i * 27 + 10.5, y + 57, i + 1, 10, 400, MUTED, "middle"))
        top = 70
    else:  # ladder -3..+3
        left, right = tr.get("ends", ("", ""))
        lx = x + (tw(left, 11, True) + 8 if left else 0)
        for i, v in enumerate(range(-3, 4)):
            on = v == tr.get("value", 0)
            out.append(rect(lx + i * 30, y + 22, 27, 24, B450 if on else SURF, INK2, 3, 1.3))
            out.append(t(lx + i * 30 + 13.5, y + 39, f"{v:+d}" if v else "0", 11, 700 if on else 400,
                         "#ffffff" if on else INK2, "middle"))
        if left:
            out.append(t(x, y + 39, left, 11, 700, INK2))
        if right:
            out.append(t(lx + 7 * 30 + 6, y + 39, right, 11, 700, INK2))
        top = 60
    p, ph = para(x, y + top + 6, desc, w, 12, fill=INK2) if desc else ([], 0)
    return out + p, top + ph + 12


def sec_list(x, y, w, items, blanks=0, boxes=True):
    out, h = [], 0
    for text, state in items:
        tx = x + (20 if boxes else 12)
        lines = wrap(text, w - (tx - x), 13)
        if boxes:
            out.append(rect(x, y + h + 3, 12, 12, B450 if state == "used" else SURF, INK2, 2, 1.2))
            if state == "used":
                out.append(f'<path d="M{x+2.5:.1f},{y+h+9:.1f} l3,3 l5,-6" fill="none" stroke="#ffffff" stroke-width="1.8"/>')
        else:
            out.append(circle(x + 4, y + h + 9, 2.5, INK2))
        for i, ln in enumerate(lines):
            out.append(t(tx, y + h + 13 + i * 17, ln, 13, 400, INK2 if state == "struck" else INK))
            if state == "struck":
                out.append(line(tx, y + h + 8.5 + i * 17, tx + tw(ln, 13) * 0.94, y + h + 8.5 + i * 17, INK2, 1.2))
        h += len(lines) * 17 + 6
    for _ in range(blanks):
        if boxes:
            out.append(rect(x, y + h + 3, 12, 12, SURF, INK2, 2, 1.2))
        out.append(line(x + 20, y + h + 15, x + w, y + h + 15, RULE, 1, "3 3"))
        h += 23
    return out, h


def sec_steps(x, y, w, steps):
    out, h = [], 0
    for i, s in enumerate(steps, 1):
        out.append(circle(x + 9, y + h + 9, 9, B100))
        out.append(t(x + 9, y + h + 13, i, 11, 700, B650, "middle"))
        p, ph = para(x + 26, y + h + 13, s, w - 26, 13)
        out += p
        h += max(22, ph + 6)
    return out, h


def sec_notes(x, y, w, entries, blanks=2):
    out, h = [], 0
    for e in entries:
        lines = wrap(e, w - 14, 13)
        out.append(rect(x, y + h + 1, 3, len(lines) * 17 + 2, ORANGE, rx=1))
        for i, ln in enumerate(lines):
            out.append(t(x + 12, y + h + 13 + i * 17, ln, 13, 400, INK2, italic=True))
        h += len(lines) * 17 + 8
    for _ in range(blanks):
        out.append(line(x, y + h + 16, x + w, y + h + 16, RULE, 1))
        h += 24
    return out, h


def section(x, y, w, s):
    out, hh = heading(x, y, s["title"], w) if s.get("title") else ([], 0)
    k = s["type"]
    if k == "ratings":
        b, bh = sec_ratings(x, y + hh, w, s["items"])
    elif k == "tracks":
        b, bh = [], 0
        for tr in s["items"]:
            p, ph = sec_track(x, y + hh + bh, w, tr)
            b += p
            bh += ph
    elif k == "list":
        b, bh = sec_list(x, y + hh, w, s["items"], s.get("blanks", 0), s.get("boxes", True))
    elif k == "steps":
        b, bh = sec_steps(x, y + hh, w, s["items"])
    elif k == "notes":
        b, bh = sec_notes(x, y + hh, w, s.get("items", []), s.get("blanks", 2))
    elif k == "text":
        b, bh = para(x, y + hh + 13, s["text"], w, 13)
    elif k == "inout":
        half = (w - GAP) / 2
        b, bh = [], 0
        for i, (lab, items) in enumerate(s["cols"]):
            cx = x + i * (half + GAP)
            hp, hph = heading(cx, y, lab, half)
            lp, lph = sec_list(cx, y + hph, half, [(it, "open") for it in items], boxes=False)
            b += hp + lp
            bh = max(bh, hph + lph)
        return out + b, bh + 14
    return out + b, hh + bh + 14


def sheet(spec):
    parts = [rect(0, 0, W, 76, B650, rx=16), rect(0, 40, W, 36, B650)]
    parts.append(t(PAD, 28, spec["kind"].upper(), 11, 700, B100, spacing=1.5))
    parts.append(t(PAD, 60, spec["name"], 24, 700, "#ffffff"))
    y = 104
    p, ph = para(PAD, y, spec["purpose"], W - 2 * PAD, 15, italic=True, fill=INK2)
    parts += p
    y += ph + 2
    if spec.get("meta"):
        p, ph = para(PAD, y, spec["meta"], W - 2 * PAD, 12, fill=MUTED)
        parts += p
        y += ph
    y += 14
    ys = []
    for i, col in enumerate(("left", "right")):
        cy = y
        for s in spec.get(col, []):
            p, ph = section(PAD + i * (COLW + GAP), cy, COLW, s)
            parts += p
            cy += ph
        ys.append(cy)
    y = max(ys)
    for s in spec.get("full", []):
        p, ph = section(PAD, y, W - 2 * PAD, s)
        parts += p
        y += ph
    return doc(W, y + 10, spec["title"], spec["desc"], parts)


# ---------------------------------------------------------------- sheet content
DOUBLE_CROSS = dict(
    title="Example sheet: The Double-Cross",
    desc="A one-page plot-thread sheet. A six-segment clock called The Setup has two segments filled. "
         "Johnson's Reach is rated 3 of 6. A next-beat menu lists four possible beats: one used, one struck out. "
         "Player guesses are written at the bottom.",
    kind="Plot thread · a tiny example", name="THE DOUBLE-CROSS",
    purpose="The Johnson who hired you last month is setting you up. You don't know it yet.",
    meta="Turn: each session · Used when: the team works for this Johnson again · Retire: when the trap springs or is exposed",
    left=[dict(type="ratings", title="Rating", items=[("JOHNSON'S REACH", 3, "The money and muscle he can bring when the trap springs.")]),
          dict(type="list", title="Next-beat menu", blanks=1, items=[
              ("A contact warns you off him", "used"), ("Payment arrives as marked nuyen", "open"),
              ("Knight Errant is waiting at the drop", "open"), ("He sells your names to the target", "struck")])],
    right=[dict(type="tracks", title="Clock", items=[dict(kind="clock", name="THE SETUP", n=6, filled=2,
              desc="Tick when the team takes another job from him or ignores a warning sign. When full: play a beat from the menu at Reach 3.")]),
           dict(type="inout", cols=[("Characters put in", ["Legwork on him: each success erases a tick or reveals a beat"]),
                                     ("Characters get out", ["Expose him first and he owes you a debt"])])],
    full=[dict(type="notes", title="Player guesses", blanks=1, items=[
        '"He paid too fast. Nobody pays that fast." (Ash)', '"Is he even working for Ares?" (Dee)'])],
)

BLANK = dict(
    title="Blank sheet for a thing",
    desc="A blank one-page sheet with spaces for name, type, purpose, when it is used, three ratings, a clock, "
         "a track, a turn procedure, a next-beat menu, what player characters put in and get out, and notes.",
    kind="Type: faction · place · plot thread · relationship · …", name="NAME ______________________",
    purpose="Purpose, in one sentence: what tension should this create at the table?",
    meta="Turn: ____________ · Used when: ____________________ · Not used when: ____________________",
    left=[dict(type="ratings", title="Ratings (1–6)", items=[("______________", 0, "Rolls for / pays for / damaged by: ______________")] * 3),
          dict(type="list", title="Next-beat menu", blanks=5, items=[])],
    right=[dict(type="tracks", title="Clock and track", items=[
               dict(kind="clock", name="CLOCK: __________", n=6, filled=0, desc="Fills when: __________  When full: __________"),
               dict(kind="boxes", name="TRACK: __________", n=6, filled=0, desc="At ___: __________   At ___: __________")]),
           dict(type="steps", title="Turn", items=["____________________", "____________________", "____________________"])],
    full=[dict(type="inout", cols=[("Characters put in", ["", ""]), ("Characters get out", ["", ""])]),
          dict(type="notes", title="Notes and guesses", blanks=3)],
)

THREAD = dict(
    title="Plot thread sheet: The Arcology Doesn't Sleep",
    desc="Plot-thread sheet. Momentum is rated 2. An eight-segment clock, Something Stirs, has three segments filled. "
         "A four-step track, What the Runners Know, has one filled. A next-beat menu lists six beats, one used and one struck. "
         "A four-step turn, inputs, outputs and player guesses follow.",
    kind="Plot thread", name="THE ARCOLOGY DOESN'T SLEEP",
    purpose="Something in the old Renraku Arcology's systems is waking up. Whoever understands it first decides what it becomes.",
    meta="Turn: each downtime · Used when: the runners work in or near the arcology · Not used: if the table isn't curious (let it go dormant)",
    left=[dict(type="ratings", title="Rating", items=[("MOMENTUM", 2, "How hard the thread pushes. Each downtime, roll 2 × Momentum dice; each 5–6 ticks the clock.")]),
          dict(type="tracks", title="Track", items=[dict(kind="boxes", name="WHAT THE RUNNERS KNOW", n=4, filled=1,
               desc="1 something is wrong · 2 it lives in the building's systems · 3 it's tied to the 2059 shutdown · 4 they know what it wants")]),
          dict(type="list", title="Next-beat menu", blanks=1, items=[
              ("Stairwell lights spell out a runner's name", "used"),
              ("A Renraku extraction team is seen on the lower levels", "open"),
              ("A technomancer contact starts dreaming in code", "open"),
              ("An old Renraku access code works again", "open"),
              ("A Knight Errant patrol vanishes on the upper floors", "struck"),
              ("The building's public grid offers the runners a job", "open")])],
    right=[dict(type="tracks", title="Clock", items=[dict(kind="clock", name="SOMETHING STIRS", n=8, filled=3,
               desc="At 2, 4 and 6: play a beat from the menu. At 8: the building makes its move, built from whatever is on this sheet.")]),
           dict(type="steps", title="Turn (each downtime)", items=[
               "Roll 2 × Momentum dice. Tick once per 5–6.",
               "Crossed 2, 4 or 6? Play a menu beat as news or a scene.",
               "Runners worked inside? Momentum +1 (max 3). Laid low? –1 (min 1).",
               "Curate the menu: strike what's impossible, add one idea."])],
    full=[dict(type="inout", cols=[
              ("Characters put in", ["Legwork: each success raises KNOW by 1", "At KNOW 2+, a run against the source erases 2 ticks",
                              "Working inside raises Momentum"]),
              ("Characters get out", ["Each KNOW level is intel that Renraku, Knight Errant or the residents will pay for",
                               "At KNOW 4: bargain with it, or end it"])]),
          dict(type="notes", title="Player guesses", blanks=1, items=[
              '"It\'s Deus. It never really left." (Ash)', '"Someone is faking it to scare the residents out." (Dee)'])],
)

PLACE = dict(
    title="Place sheet: The Slag Pit",
    desc="Place sheet for a dive bar. Ratings: Cover 3, Talk 3, Muscle 1. A six-box Attention track has two filled. "
         "The owner relationship ladder sits at +1. Lists of features, a visit procedure, a d6 event table, a next-beat menu "
         "and player notes follow.",
    kind="Place · a dive bar in the Redmond Barrens", name="THE SLAG PIT",
    purpose="The team's meeting spot: safe, useful, and a little more dangerous every time you do business there.",
    meta="Turn: each visit after a run · Used when: the team meets, hides or hears news here · Not used: for a one-off drink",
    left=[dict(type="ratings", title="Ratings", items=[
              ("COVER", 3, "Resists surveillance and searches. Roll it to meet a Johnson unseen."),
              ("TALK", 3, "Rumors and faces on hand. Roll it; each 5–6 is one rumor."),
              ("MUSCLE", 1, "The bouncers: enough for drunks, not for a gang.")]),
          dict(type="tracks", title="The owner", items=[dict(kind="ladder", name="MAGS, THE OWNER", value=1, ends=("bans you", "hides you"),
               desc="Moves with favors, trouble brought in, and tabs left unpaid.")])],
    right=[dict(type="tracks", title="Track", items=[dict(kind="boxes", name="ATTENTION", n=6, filled=2,
               desc="+1 for each loud deal here. At 2: a new regular watches you. At 4: a raid or a gang tax. At 6: the place is burned and Mags cuts you off.")]),
           dict(type="list", title="Features (things to do here)", boxes=False, items=[
               ("Back room: meet a Johnson (roll Cover)", "open"), ("Mags: hear what's moving (roll Talk)", "open"),
               ("Basement: stash one item, safe from searches", "open"), ("Lie low: Attention –1, owe Mags a favor", "open")]),
           dict(type="steps", title="Each visit", items=[
               "Roll Attention dice. Each 5–6: roll on the event table.", "Use one feature.", "Loud business? Attention +1."])],
    full=[dict(type="list", title="Event table (d6)", boxes=False, items=[
              ("1 A fixer with a job · 2 An old enemy walks in · 3 Knight Errant asks questions", "open"),
              ("4 A gang wants its cut · 5 A free rumor · 6 A fight breaks out", "open")]),
          dict(type="list", title="Next-beat menu", blanks=1, items=[
              ("A regular turns up dead in the alley", "used"), ("Mags is selling information about you too", "open"),
              ("A corp buys the block", "open"), ("A rival crew starts drinking here", "open")]),
          dict(type="notes", title="What we think about this place", blanks=1, items=['"Mags knows more than she says." (Dee)'])],
)

VENDETTA = dict(
    title="Relationship sheet: Vendetta, Ash versus Rook",
    desc="Shared vendetta sheet. Heat is 3 of 6. The Upper Hand ladder sits at -1, toward Ash. Rungs reached: slights and sabotage. "
         "Rook's four-segment scheme clock has one segment filled. Leverage, a next-beat menu and a ledger of grievances follow.",
    kind="Relationship · one shared sheet per feud", name="VENDETTA: ASH vs. ROOK",
    purpose="Two people bound by grievance. The feud has momentum of its own and remembers everything.",
    meta="Turn: each downtime, plus triggers in play · Origin: Rook sold out Ash's last crew",
    left=[dict(type="tracks", title="Tracks", items=[
              dict(kind="boxes", name="HEAT", n=6, filled=3, desc="How hot it burns. No act may go above the current Heat."),
              dict(kind="ladder", name="UPPER HAND", value=-1, ends=("ASH", "ROOK"), desc="Moves one step toward whoever struck last.")]),
          dict(type="list", title="Rungs reached", items=[
              ("1 Slights", "used"), ("2 Sabotage", "used"), ("3 Threats", "open"), ("4 Violence", "open"),
              ("5 Blood", "open"), ("6 To the end", "open")])],
    right=[dict(type="tracks", title="Clock", items=[dict(kind="clock", name="ROOK'S SCHEME", n=4, filled=1,
               desc="Each downtime roll Heat dice; each 5–6 ticks. Full: Rook acts at any rung up to Heat.")]),
           dict(type="list", title="Leverage", boxes=False, items=[
               ("Ash holds: Rook's real name", "open"), ("Rook holds: where Ash's sister lives", "open")]),
           dict(type="list", title="Next-beat menu", blanks=1, items=[
               ("Rook hires Ash's favorite fixer away", "open"), ("Rook's new crew wears Ash's old colors", "open"),
               ("A Johnson offers a job against Rook", "open")])],
    full=[dict(type="notes", title="Ledger (who · what · weight 1–3)", blanks=1, items=[
        "Rook → Ash: sold out the crew · 3", "Ash → Rook: burned his safehouse · 2", "Rook → Ash: badmouthed Ash to every fixer in Tacoma · 1"])],
)

GANG = dict(
    title="Organization sheet: The Rust Dogs street gang",
    desc="Gang sheet. Ratings: Muscle 3, Reach 2, Cash 2, Nerve 3. A six-box Heat track has two filled. A six-segment goal clock, "
         "Own the docks, has two filled. Assets, status with other gangs, a next-beat menu, the gang turn and PC inputs and outputs follow.",
    kind="Organization · street gang", name="THE RUST DOGS",
    purpose="The gang is a hungry animal: it needs turf and money, and feeding it draws attention.",
    meta="Turn: each downtime (about a week) · Size 2 (about 25 members) · Turf: six blocks of Puyallup",
    left=[dict(type="ratings", title="Ratings", items=[
              ("MUSCLE", 3, "Violence, intimidation, holding ground."), ("REACH", 2, "Turf, eyes on the street, connections."),
              ("CASH", 2, "Income, bribes, gear."), ("NERVE", 3, "Cohesion. At 0 the gang breaks up.")]),
          dict(type="list", title="Assets (max Size + 2)", blanks=2, items=[("Chop shop under the overpass", "open"), ("Rooftop lookout net", "open")])],
    right=[dict(type="tracks", title="Track and goal", items=[
               dict(kind="boxes", name="HEAT", n=6, filled=2, desc="Roll Heat dice each turn: any 5–6, the law or a bigger faction moves; two or more, lose an asset too. Then Heat –1."),
               dict(kind="clock", name="GOAL: OWN THE DOCKS", n=6, filled=2, desc="Ticks on a successful Earn or a PC job.")]),
           dict(type="steps", title="Gang turn", items=["Upkeep: roll Cash vs Size.", "Act: one action (two at Size 3+).",
                                                       "Trouble: roll Heat dice.", "Report: tell it as street news."]),
           dict(type="list", title="Status (−3 war … +3 allied)", boxes=False, items=[("Red Sashes −1", "open"), ("Ancients 0", "open")])],
    full=[dict(type="list", title="Next-beat menu", blanks=1, items=[
              ("The Red Sashes push into the docks", "open"), ("A lieutenant wants the leader's job", "open"),
              ("Knight Errant leans on your fence", "open")]),
          dict(type="inout", cols=[("Characters put in", ["A PC-led job before the roll: +2 dice", "A spectacular job sets the result outright", "A botched job: −2 dice"]),
                                   ("Characters get out", ["Backup: Muscle as a dice pool, once a session", "Gear and bribes up to Cash", "Rumors and safe passage up to Reach"])])],
)

BUSINESS = dict(
    title="Organization sheet: Lucky Orbit Noodles, a business",
    desc="Business sheet. Ratings: Product 3, Brand 2, Security 2, Capital 3. A six-box Exposure track has two filled. "
         "Dependents, assets, the monthly turn, a next-beat menu and PC inputs and outputs follow.",
    kind="Organization · business", name="LUCKY ORBIT NOODLES",
    purpose="A lifeline with strings attached: it pays for your life, and someone else always has a claim on it.",
    meta="Turn: monthly · Trade: noodles upstairs, a street-doc clinic downstairs · Who holds the paper: a yakuza loan shark",
    left=[dict(type="ratings", title="Ratings", items=[
              ("PRODUCT", 3, "Capacity and quality of what it sells."), ("BRAND", 2, "Reputation, customers, market position."),
              ("SECURITY", 2, "Physical, Matrix and legal protection."), ("CAPITAL", 3, "Reserves; pays for everything. At 0, insolvent.")]),
          dict(type="list", title="Dependents and assets", boxes=False, items=[
              ("Auntie Wen, the cook (dependent)", "open"), ("Doc Ilse's apprentice (dependent)", "open"),
              ("Clinic license, forged (asset)", "open"), ("Back-door SIN scanner (asset)", "open")])],
    right=[dict(type="tracks", title="Track", items=[dict(kind="boxes", name="EXPOSURE", n=6, filled=2,
               desc="Debts, secrets, corp attention. Each month roll Exposure dice: any 5–6, the creditor, a rival or a regulator acts.")]),
           dict(type="steps", title="Monthly turn", items=["Overheads: pay 1 Capital if Dependents + Assets > Capital × 2.",
                                                          "Trade: roll Product + Brand vs the market.",
                                                          "Decide: Invest, Market, Harden, Borrow or Cut.",
                                                          "Event: roll Exposure dice."]),
           dict(type="list", title="Next-beat menu", blanks=1, items=[
               ("The loan shark wants a favor, not money", "open"), ("A corp clinic opens across the street", "open"),
               ("A patient turns out to be a corp defector", "open")])],
    full=[dict(type="inout", cols=[("Characters put in", ["Sabotage a rival or land a contract: market threshold −1 for a month", "Bury a secret: Exposure −1"]),
                                   ("Characters get out", ["Lifestyle paid at a tier equal to Capital", "A contact: Connection = Brand", "Launders one job's pay a month"])])],
)


# ---------------------------------------------------------------- other figures
def fig_kinds():
    w, h = 760, 520
    cw, ch, gx, gy = 228, 222, 14, 16
    cards = [
        ("Progress", "How close are we?", ["Blades progress clocks", "Apocalypse World countdowns", "PF2 Victory Points"], "clock"),
        ("Pressure", "What does waiting cost?", ["The Tension Pool", "Torchbearer's grind", "The usage die"], "dice"),
        ("Threats and plots", "What happens if nobody stops it?", ["Dungeon World fronts", "13th Age icon dice", "The Vampyramid"], "stairs"),
        ("Organizations and places", "What can it do, and what does it need?", ["Blades crew sheet", "Reign companies", "D&D Bastions"], "sheet"),
        ("Relationships and reputation", "Who owes whom, and who remembers?", ["Shadowrun contacts", "Urban Shadows Debts", "Blades heat"], "link"),
        ("Routines and inner state", "What do time and the work cost us?", ["Blades downtime", "The One Ring journeys", "Alien stress dice"], "loop"),
    ]
    parts = [arrow_marker("k", B550)]
    x0 = (w - 3 * cw - 2 * gx) / 2
    for i, (title, q, trio, icon) in enumerate(cards):
        x, y = x0 + (i % 3) * (cw + gx), 22 + (i // 3) * (ch + gy)
        parts.append(rect(x, y, cw, ch, "#ffffff", RULE, 12))
        ix, iy = x + 18, y + 18
        if icon == "clock":
            parts += clock(ix + 22, iy + 22, 22, 6, 3)
        elif icon == "dice":
            for j in range(3):
                dx = ix + j * 16
                parts.append(rect(dx, iy + 10 + (j % 2) * 6, 22, 22, B150 if j < 2 else B450, INK2, 4, 1.2))
        elif icon == "stairs":
            for j in range(4):
                parts.append(rect(ix + j * 12, iy + 34 - j * 10, 12, 10 + j * 10, [B150, B250, B350, B450][j], INK2, 1, 1))
        elif icon == "sheet":
            parts.append(rect(ix, iy, 36, 44, "#ffffff", INK2, 3, 1.2))
            for j in range(3):
                for k in range(4):
                    parts.append(circle(ix + 7 + k * 7.5, iy + 12 + j * 11, 2.6, B450 if k < 3 - j % 2 else SURF, INK2, 0.8))
        elif icon == "link":
            parts.append(line(ix + 10, iy + 22, ix + 46, iy + 22, INK2, 2))
            parts.append(circle(ix + 10, iy + 22, 10, B250, INK2, 1.2))
            parts.append(circle(ix + 46, iy + 22, 10, B450, INK2, 1.2))
        elif icon == "loop":
            parts.append(f'<path d="M{ix+6},{iy+22} a16,16 0 0 1 32,0" fill="none" stroke="{B550}" stroke-width="2.5" marker-end="url(#k)"/>')
            parts.append(f'<path d="M{ix+38},{iy+26} a16,16 0 0 1 -32,0" fill="none" stroke="{B350}" stroke-width="2.5" marker-end="url(#k)"/>')
        parts.append(t(x + 18, y + 90, title, 15, 700))
        p, ph = para(x + 18, y + 112, q, cw - 36, 13, italic=True, fill=INK2)
        parts += p
        for j, name in enumerate(trio):
            parts.append(circle(x + 22, y + 118 + ph + j * 22, 3, B450))
            parts.append(t(x + 32, y + 122 + ph + j * 22, name, 12.5, 400, INK))
    return doc(w, h, "Six kinds of sub-system",
               "Six cards. Progress (how close are we?): Blades clocks, Apocalypse World countdowns, PF2 Victory Points. "
               "Pressure (what does waiting cost?): Tension Pool, Torchbearer's grind, usage die. Threats and plots "
               "(what happens if nobody stops it?): Dungeon World fronts, 13th Age icon dice, Vampyramid. Organizations and "
               "places (what can it do, and what does it need?): Blades crew sheet, Reign companies, D&D Bastions. Relationships "
               "and reputation (who owes whom?): Shadowrun contacts, Urban Shadows Debts, Blades heat. Routines and inner state "
               "(what do time and the work cost us?): Blades downtime, The One Ring journeys, Alien stress dice.", parts)


def fig_weights():
    rows = [
        ("Progress trackers", (0, "4e skill challenge"), (1.5, "PF2 Victory Points")),
        ("Pressure and time", (0, "Usage die"), (2, "Torchbearer grind")),
        ("Threats and fronts", (1, "AW threats"), (2, "Conspyramid")),
        ("Organizations", (1, "Mausritter factions"), (3, "Ice and Fire houses")),
        ("Bases and domains", (2, "D&D Bastions"), (3, "PF2 Kingmaker")),
        ("Relationships", (1, "all five entries"), None),
        ("Reputation and heat", (1, "all five entries"), None),
        ("Downtime and projects", (1, "Daggerheart projects"), (3, "PF1 downtime")),
        ("Journeys", (1, "UVG caravans"), (2, "Classic hexcrawl")),
        ("Inner state", (0, "Alien stress dice"), (2, "Unknown Armies")),
    ]
    w, top, rh = 760, 70, 48
    xs = {0: 300, 1: 430, 2: 560, 3: 690}
    X = lambda v: xs[0] + (xs[3] - xs[0]) * v / 3
    h = top + rh * len(rows) + 20
    parts = []
    for v, lab in zip(range(4), ["Minimal", "Light", "Medium", "Heavy"]):
        parts.append(line(X(v), top - 10, X(v), h - 24, RULE, 1, "2 4"))
        parts.append(t(X(v), top - 22, lab, 12, 700, INK2, "middle"))
    parts.append(t(24, top - 22, "How much there is to track", 12, 700, INK2))
    for i, (cat, lo, hi) in enumerate(rows):
        y = top + i * rh + 14
        parts.append(t(24, y + 4, cat, 13, 600))
        if hi:
            parts.append(line(X(lo[0]), y, X(hi[0]), y, B450, 3, cap="round"))
        for j, pt in enumerate([lo, hi] if hi else [lo]):
            px = X(pt[0])
            parts.append(circle(px, y, 6, B450, SURF, 2))
            lw = tw(pt[1], 11)
            anchor, lx = "middle", px
            if px + lw / 2 > w - 12:
                anchor, lx = "end", w - 12
            parts.append(t(lx, y + 21, pt[1], 11, 400, INK2, anchor))
    return doc(w, h, "How heavy are the ten common sub-systems?",
               "Range chart. For each of ten categories, a bar runs from the lightest to the heaviest published system "
               "compared in chapter 4, on a scale of Minimal, Light, Medium, Heavy. Progress: 4e skill challenge (minimal) to "
               "PF2 Victory Points (light to medium). Pressure: usage die (minimal) to Torchbearer grind (medium). Threats: AW threats "
               "(light) to Conspyramid (medium). Organizations: Mausritter factions (light) to ASoIaF houses (heavy). Bases: Bastions "
               "(medium) to Kingmaker (heavy). Relationships and reputation: all light. Downtime: Daggerheart projects (light) to PF1 "
               "downtime (heavy). Journeys: UVG caravans (light) to classic hexcrawl (medium). Inner state: Alien stress dice (minimal) "
               "to Unknown Armies (medium).", parts)


def fig_dials():
    # (letter, name, highlight) -- placements below follow this order
    systems = [("D", "D&D 2024 Bastions", True), ("S", "Stars Without Number faction turns", False),
               ("A", "Apocalypse World fronts", False), ("P", "Pathfinder 2e Victory Points", False)]
    dials = [  # name, low end, high end, placements on a 0-4 scale in the order of `systems`
        ("Accounting", "Tags and one clock", "Ledgers and currencies", (2.7, 3.8, 0.9, 0.2)),
        ("Who drives", "GM alone", "Players run it", (3.9, 0.9, 0.1, 1.4)),
        ("Visibility", "Hidden", "On the table", (3.9, 1.0, 0.2, 2.4)),
        ("Tick source", "GM judgment", "Automatic", (3.6, 3.9, 0.4, 2.9)),
        ("Randomness", "Fixed gains", "A roll every turn", (1.2, 3.9, 0.2, 2.0)),
        ("Reset rhythm", "Never resets", "Resets every session", (0.1, 0.3, 1.0, 3.6)),
        ("Coupling", "Sealed off", "Feeds everything", (2.1, 1.8, 3.0, 0.6)),
        ("Symmetry", "Same rules for all", "Different per side", (3.2, 0.1, 3.7, 1.6)),
    ]
    w, rh, r = 760, 74, 9
    x0, x1 = 230, 720
    X = lambda v: x0 + (x1 - x0) * v / 4
    parts = []
    for i, (letter, name, hot) in enumerate(systems):  # legend: two columns
        lx, ly = 24 + (i % 2) * 372, 30 + (i // 2) * 24
        parts += [circle(lx + r, ly - 4, r, ORANGE if hot else B550, SURF, 2),
                  t(lx + r, ly, letter, 10.5, 700, "#ffffff", "middle"), t(lx + 26, ly + 1, name, 13)]
    top = 30 + (len(systems) + 1) // 2 * 24 + 22
    parts.append(t(w - 24, top - 16, "Placements are illustrative", 12, 400, MUTED, "end", italic=True))
    for i, (name, lo, hi, vals) in enumerate(dials):
        y = top + i * rh + 26
        parts += [t(24, y + 5, name, 14, 700), line(x0, y, x1, y, RULE, 4, cap="round"),
                  t(x0, y - 16, lo, 11, 400, INK2), t(x1, y - 16, hi, 11, 400, INK2, "end")]
        lanes = []  # x positions already used in each lane, so overlapping markers stack downward
        for k in sorted(range(len(systems)), key=lambda k: vals[k]):
            mx = X(vals[k])
            lane = next(j for j in range(len(systems)) if j >= len(lanes) or all(abs(mx - q) > 2 * r + 3 for q in lanes[j]))
            if lane == len(lanes):
                lanes.append([])
            lanes[lane].append(mx)
            my = y + lane * (2 * r + 3)
            letter, _, hot = systems[k]
            parts += [circle(mx, my, r, ORANGE if hot else B550, SURF, 2),
                      t(mx, my + 3.8, letter, 10.5, 700, "#ffffff", "middle")]
    h = top + rh * len(dials) + 6
    names = ", ".join(f"{n} ({l})" for l, n, _ in systems)
    return doc(w, h, "Eight design dials, with four sub-systems placed on them",
               "Eight horizontal sliders, one per design dial, each with its two ends labeled. Four published sub-systems are "
               f"placed on each slider as lettered circles: {names}. D&D is highlighted in orange. They spread across every dial: "
               "Stars Without Number sits at the heavy, automatic, roll-every-turn end; Apocalypse World fronts at the light, "
               "GM-only, hidden, judgment-driven end; D&D Bastions are run by the players and kept on the table; "
               "Pathfinder Victory Points reset with each encounter while the others never do. Placements are illustrative.",
               parts)


def fig_cycle():
    w, h = 760, 600
    cx, cy, RX, RY = 380, 300, 250, 205
    nodes = [
        ("Prep", 270, "Check what's true on each sheet", "Pick two or three beats to have ready"),
        ("Play", 0, "Tick clocks as things happen", "Say yes to offers; jot new ideas"),
        ("Wrap-up", 90, "Update ratings; log the ledger", "Ask what players expect and fear"),
        ("Between sessions", 180, "Run each sub-system's turn", "Curate menus: keep, cut, add"),
    ]
    off = {270: 40, 90: 40, 0: 22, 180: 22}
    P = lambda a: (cx + RX * math.cos(math.radians(a)), cy + RY * math.sin(math.radians(a)))
    parts = [arrow_marker("c", B550)]
    for i in range(4):
        a0 = nodes[i][1] + off[nodes[i][1]]
        nxt = nodes[(i + 1) % 4][1]
        a1 = nxt - off[nxt] + (360 if nxt < a0 else 0)
        p0, p1 = P(a0), P(a1)
        parts.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{RX},{RY} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" '
                     f'stroke="{B350}" stroke-width="3" marker-end="url(#c)"/>')
    parts.append(circle(cx, cy, 84, B100))
    parts.append(t(cx, cy - 22, "One sheet,", 17, 700, B650, "middle"))
    parts.append(t(cx, cy - 2, "two jobs", 17, 700, B650, "middle"))
    parts.append(t(cx, cy + 22, "Accounts: what's true now", 11, 400, INK, "middle"))
    parts.append(t(cx, cy + 38, "Workshop: what might be next", 11, 400, INK, "middle"))
    for name, ang, acc, wk in nodes:
        nx, ny = P(ang)
        bw, bh = 236, 92
        bx, by = nx - bw / 2, ny - bh / 2
        parts.append(rect(bx, by, bw, bh, "#ffffff", B450, 12, 1.5))
        parts.append(t(bx + 14, by + 24, name, 15, 700, B650))
        parts.append(t(bx + 14, by + 46, "Accounts", 10.5, 700, MUTED, spacing=0.8))
        parts.append(t(bx + 78, by + 46, acc, 11.5, 400, INK))
        parts.append(t(bx + 14, by + 70, "Workshop", 10.5, 700, MUTED, spacing=0.8))
        parts.append(t(bx + 78, by + 70, wk, 11.5, 400, INK))
    return doc(w, h, "The life cycle of a sheet",
               "A loop of four stages: Prep, Play, Wrap-up, Between sessions, then back to Prep. At the center: one sheet, two jobs: "
               "accounts (what's true now) and workshop (what might be next). Prep: check what's true; pick two or three beats. "
               "Play: tick clocks; say yes to offers and jot ideas. Wrap-up: update ratings and log the ledger; ask players what they "
               "expect. Between sessions: run each sub-system's turn; curate menus.", parts)


def fig_diamond():
    w, h = 760, 300
    parts = []
    d = [(24, 372, "Discover", "Define", "Gather loose threads, guesses and notes",
          "Choose the threads that matter now"),
         (388, 736, "Develop", "Deliver", "Brainstorm many possible beats, without judging",
          "Keep three to six on each menu")]
    for i, (xa, xb, l1, l2, s1, s2) in enumerate(d):
        mx, my, top, bot = (xa + xb) / 2, 160, 70, 250
        parts.append(f'<polygon points="{xa},{my} {mx},{top} {mx},{bot}" fill="{B100}" stroke="{B450}" stroke-width="1.5"/>')
        parts.append(f'<polygon points="{mx},{top} {xb},{my} {mx},{bot}" fill="{B150}" stroke="{B450}" stroke-width="1.5"/>')
        parts.append(t((xa + mx) / 2 + 20, 48, f"{l1}: diverge", 13, 700, B650, "middle"))
        parts.append(t((mx + xb) / 2 - 20, 48, f"{l2}: converge", 13, 700, B650, "middle"))
        p, _ = para(xa + 70, my - 10, s1, 96, 11.5, fill=INK)
        parts += p
        p, _ = para(mx + 12, my - 10, s2, 96, 11.5, fill=INK)
        parts += p
    parts.append(t(w / 2, 282, "Between sessions: widen, then narrow. Twice.", 13, 400, INK2, "middle", italic=True))
    return doc(w, h, "The double diamond, for a GM's between-session prep",
               "Two diamonds side by side. First diamond: discover (diverge) — gather loose threads, player guesses and notes — "
               "then define (converge) — choose the threads that matter now. Second diamond: develop (diverge) — brainstorm many "
               "possible beats without judging — then deliver (converge) — keep three to six on each menu.", parts)


def fig_anatomy():
    w, h = 760, 548
    sx, sy, sw = 24, 24, 330
    zones = [
        (1, "Identity", 0, 54, B650, "Name, type and a one-line purpose. Says what this sheet is for at a glance."),
        (2, "Numbers", 64, 120, B450, "Ratings, tracks and clocks. Biggest on the page: they change most often."),
        (3, "Reminders", 194, 64, B350, "The turn in a few steps, and what happens when each track fills."),
        (4, "Workshop", 268, 84, B250, "The next-beat menu and open questions. What might happen next."),
        (5, "Notes and guesses", 362, 74, B150, "Lined space for players' theories, plans and questions to the GM."),
        (6, "History", 446, 44, B100, "A short ledger: what happened, when. Keeps the past from vanishing."),
    ]
    parts = [rect(sx - 6, sy - 6, sw + 12, 502, "#ffffff", INK2, 8, 1.2)]
    for n, name, oy, zh, col, text in zones:
        parts.append(rect(sx, sy + oy, sw, zh, col, rx=6))
        ink = "#ffffff" if col in (B650, B450) else INK
        parts.append(circle(sx + 22, sy + oy + zh / 2, 13, "#ffffff"))
        parts.append(t(sx + 22, sy + oy + zh / 2 + 5, n, 13, 700, B650, "middle"))
        parts.append(t(sx + 46, sy + oy + zh / 2 + 5, name, 14, 700, ink))
    lx = 390
    for i, (n, name, oy, zh, col, text) in enumerate(zones):
        y = 44 + i * 76
        parts.append(circle(lx + 13, y, 13, B100))
        parts.append(t(lx + 13, y + 5, n, 13, 700, B650, "middle"))
        parts.append(t(lx + 36, y + 5, name, 14, 700))
        p, _ = para(lx + 36, y + 25, text, w - lx - 60, 12.5, fill=INK2)
        parts += p
    return doc(w, h, "Anatomy of a sheet for a thing",
               "A sheet divided into six zones from top to bottom: 1 identity, 2 numbers (largest), 3 reminders, 4 workshop, "
               "5 notes and guesses, 6 history. A legend beside it explains each zone.", parts)


def fig_player_gm():
    w, h = 760, 470
    parts = []
    cols = [(24, "Player version", "On the table", [
                ("Clock: Something Stirs", "shared", 70), ("Ratings the runners know", "pub", 52),
                ("What we think is going on", "pub", 70), ("Guesses and plans", "pub", 90), ("Rule reminders", "pub", 44)]),
            (400, "GM version", "Behind the screen", [
                ("Clock: Something Stirs", "shared", 70), ("All ratings, including hidden ones", "sec", 52),
                ("When full: what really happens", "sec", 52), ("Full next-beat menu", "sec", 70),
                ("Event table", "sec", 44), ("Rival's short form", "sec", 34)])]
    for x, title, sub, zones in cols:
        parts.append(t(x, 34, title, 16, 700))
        parts.append(t(x + 336, 34, sub, 12, 400, MUTED, "end", italic=True))
        parts.append(rect(x, 48, 336, 400, "#ffffff", INK2, 8, 1.2))
        y = 60
        for name, kind, zh in zones:
            fill = {"shared": B450, "pub": B100, "sec": PANEL}[kind]
            ink = "#ffffff" if kind == "shared" else INK
            dash = "4 3" if kind == "sec" else None
            parts.append(rect(x + 12, y, 312, zh, fill, INK2 if kind == "sec" else "none", 6, 1, dash))
            if kind == "shared":
                parts += clock(x + 40, y + zh / 2, 20, 8, 3, B100)
                parts.append(t(x + 72, y + zh / 2 + 5, name, 13, 700, ink))
            else:
                parts.append(t(x + 24, y + 22, name, 13, 600, ink))
            y += zh + 8
    parts.append(f'<path d="M360,95 L398,95" stroke="{B550}" stroke-width="2" stroke-dasharray="4 3"/>')
    parts.append(t(379, 85, "same", 10.5, 700, B550, "middle"))
    return doc(w, h, "Player and GM versions of the same sheet",
               "Two sheets side by side. Both share the same clock at the top. The player version adds the ratings the runners "
               "know, what we think is going on, guesses and plans, and rule reminders. The GM version, drawn with dashed secret "
               "zones, adds all ratings including hidden ones, what really happens when the clock fills, the full next-beat menu, "
               "an event table, and the rival's short form.", parts)


def fig_odds():
    w, h = 760, 372
    panels = [("Standard difficulty", [11, 41, 65, 80, 90, 95], [45, 55, 65, 75, 85, 95], "2 hits on the pool · DC 14 on the d20"),
              ("Hard difficulty", [0, 11, 32, 53, 70, 82], [25, 35, 45, 55, 65, 75], "3 hits on the pool · DC 18 on the d20")]
    parts = [circle(30, 30, 5, B450, SURF, 2), line(18, 30, 42, 30, B450, 2), t(50, 35, "d6 pool (2 × rating dice, hits on 5–6)", 12.5),
             rect(328, 25, 10, 10, ORANGE, rx=1), line(321, 30, 345, 30, ORANGE, 2), t(353, 35, "d20 + 2 × rating", 12.5)]
    pw, top, ph = 310, 92, 200
    for i, (title, pool, d20, sub) in enumerate(panels):
        x0 = 64 + i * (pw + 62)
        X = lambda r: x0 + 58 + (pw - 76) * (r - 1) / 5
        Y = lambda p: top + ph - ph * p / 100
        parts.append(t(x0, top - 20, title, 14, 700))
        parts.append(t(x0 + pw - 10, top - 20, sub, 11, 400, MUTED, "end"))
        for g in (0, 25, 50, 75, 100):
            parts.append(line(x0, Y(g), x0 + pw - 10, Y(g), RULE, 1))
            parts.append(t(x0 - 8, Y(g) + 4, f"{g}%", 11, 400, INK2, "end"))
        for r in range(1, 7):
            parts.append(t(X(r), top + ph + 20, r, 11, 400, INK2, "middle"))
        parts.append(t(x0 + (pw - 10) / 2, top + ph + 40, "Rating", 11.5, 700, INK2, "middle"))
        for series, col, mark in ((d20, ORANGE, "sq"), (pool, B450, "ci")):
            pts = " ".join(f"{X(r):.1f},{Y(p):.1f}" for r, p in zip(range(1, 7), series))
            parts.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
            for r, p in zip(range(1, 7), series):
                if mark == "ci":
                    parts.append(circle(X(r), Y(p), 5, col, SURF, 2))
                else:
                    parts.append(rect(X(r) - 5, Y(p) - 5, 10, 10, col, SURF, 1.5, 2))
        parts.append(t(X(1) - 12, Y(d20[0]) + 4, "d20", 11.5, 700, INK, "end"))
        parts.append(t(X(1) - 12, Y(pool[0]) + 4, "pool", 11.5, 700, INK, "end"))
    return doc(w, h, "Chance of success by rating: d6 pool versus d20",
               "Two line charts, Standard and Hard difficulty, chance of success against rating 1 to 6. Standard: pool 11, 41, 65, "
               "80, 90, 95 percent; d20 45, 55, 65, 75, 85, 95 percent. Hard: pool 0, 11, 32, 53, 70, 82 percent; d20 25, 35, 45, 55, "
               "65, 75 percent. The two engines agree at rating 3 on Standard; the pool is harsher on low ratings and kinder to high ones.", parts)


# ---------------------------------------------------------------- hand-filled templates
DOUBLE_CROSS_CARD = dict(
    name="The Double-Cross",
    purpose="The Johnson who hired them last month is setting them up.",
    ratings=[("Johnson's Reach", 3)],
    clock=dict(slices=6, filled=2, name="The Setup",
               ticks="they take his job, or ignore a warning",
               full="play a menu beat. It hits at Reach 3."),
    track=dict(boxes=4, filled=1, name="What they know"),
    marks=[(206, 323, "at 4: they see it coming", "gm", 14)],
    menu=[("A contact warns them off him", "used"),
          ("Sells their names to the target", "struck", "gm", "target's dead"),
          ("His fixer stops answering", "open", "gm2")],
    notes=[('"He paid too fast. Nobody pays that fast." -Ash', "ash", 18),
           ("is he even working for Ares?? -Dee", "dee", 17),
           ("Ash is close → added the fixer beat", "gm2", 18)],
)

DOUBLE_CROSS_CARD_DESC = (
    "The printed index-card template filled in by hand in blue pen. Name: The Double-Cross. Purpose: the Johnson who "
    "hired them last month is setting them up. One rating, Johnson's Reach, has three circles scribbled in; the second "
    "rating row is blank. The clock circle is divided by hand into six slices with two hatched; it's named The Setup, "
    "ticks when they take his job or ignore a warning, and when full a menu beat hits at Reach 3. The track, What they "
    "know, uses four boxes with one crossed off and the rest scratched out, with a note that at 4 they see it coming. "
    "The three-line menu has one beat checked, one struck through in red with the note target's dead, and one added "
    "later in red. In the notes, one player writes that he paid too fast, another asks whether he works for Ares, and "
    "the GM notes in red that Ash is close and a beat was added.")


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    save("ch2-six-kinds.svg", fig_kinds())
    save("ch3-card-template.svg", template_card.render_card())
    save("ch3-double-cross-card.svg", template_card.render_card(DOUBLE_CROSS_CARD, "Example card: The Double-Cross, filled in by hand", DOUBLE_CROSS_CARD_DESC))
    save("sheet-template-full-page.svg", template_sheet.render())  # the full page, for the Big Guide's bigger sheets
    save("ch4-weights.svg", fig_weights())
    save("ch5-dials.svg", fig_dials())
    save("ch6-thread-sheet.svg", sheet(THREAD))
    save("ch6-place-sheet.svg", sheet(PLACE))
    save("ch6-vendetta-sheet.svg", sheet(VENDETTA))
    save("ch6-gang-sheet.svg", sheet(GANG))
    save("ch6-business-sheet.svg", sheet(BUSINESS))
    save("ch7-life-cycle.svg", fig_cycle())
    save("ch7-double-diamond.svg", fig_diamond())
    save("ch8-anatomy.svg", fig_anatomy())
    save("ch8-player-gm.svg", fig_player_gm())
    save("ch9-odds.svg", fig_odds())
