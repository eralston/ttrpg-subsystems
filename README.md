<!-- nav:start -->
**Guide:** **Home** · [1 Why](chapters/01-what-sub-systems-are-for.md) · [2 Kinds](chapters/02-kinds-of-sub-systems.md) · [3 First](chapters/03-your-first-sub-system.md) · [4 Ten Common](chapters/04-ten-common-sub-systems.md) · [5 Toolbox](chapters/05-the-designers-toolbox.md) · [6 Examples](chapters/06-worked-examples.md) · [7 Prep & Play](chapters/07-prep-play-and-wrap-up.md) · [8 Sheet](chapters/08-designing-the-sheet.md) · [9 Adapting](chapters/09-adapting-to-your-game.md) · [10 Ideas](chapters/10-a-menu-of-ideas.md) · [11 Reading](chapters/11-further-reading.md)  
**Skeleton:** [1](skeleton/01-what-sub-systems-are-for.md) · [2](skeleton/02-the-core-tools.md) · [3](skeleton/03-your-first-sub-system.md) · [4](skeleton/04-ten-common-sub-systems.md) · [5](skeleton/05-the-designers-toolbox.md) · [6](skeleton/06-worked-examples.md) · [7](skeleton/07-prep-play-and-wrap-up.md) · [8](skeleton/08-designing-the-sheet.md) · [9](skeleton/09-adapting-to-your-game.md) · [10](skeleton/10-a-menu-of-ideas.md) · [11](skeleton/11-further-reading.md)  
**Research:** [00 Start](research/00-start-here.md) · [01 Principles](research/01-design-principles-and-process.md) · [02 Patterns](research/02-pattern-library.md) · [03 Survey](research/03-survey-of-existing-systems.md) · [04 Adapters](research/04-base-system-adapters.md) · [05 Examples](research/05-worked-examples.md) · [06 Compendium](research/06-compendium-of-subsystem-opportunities.md) · [07 Top Ten](research/07-top-ten-systems-compared.md) · [08 Reading & Video](research/08-further-reading-and-videos.md) · [09 Media Index](research/09-media-index.md)

---
<!-- nav:end -->

# The Little Guide to Small Sub-Systems

Your campaign's gangs, grudges, safehouses and slow-burning plots deserve their own small rules: a sheet, a clock, or a short procedure that remembers what happened, shows what is at stake, and suggests what could happen next. This guide shows you how to make them.

> **Work in progress.** Chapters are being written one at a time. The finished guide will be a single PDF in this folder.

## The Little Guide: for everyone, about 10 minutes

Read these three and you can design your first sub-system tonight.

1. [What Sub-Systems Are For](chapters/01-what-sub-systems-are-for.md)
2. [Kinds of Sub-Systems](chapters/02-kinds-of-sub-systems.md)
3. [Your First Sub-System](chapters/03-your-first-sub-system.md)

## The Big Guide: for game masters and designers, about an hour of reference

Mostly reference. Dip in when you're designing or running a sub-system.

4. [Ten Common Sub-Systems](chapters/04-ten-common-sub-systems.md): how published games solve the same ten problems
5. [The Designer's Toolbox](chapters/05-the-designers-toolbox.md): reusable parts, design dials, balance checks, failure modes
6. [Worked Examples](chapters/06-worked-examples.md): a plot thread, a place, a vendetta, a gang and a business
7. [Prep, Play, and Wrap-Up](chapters/07-prep-play-and-wrap-up.md): sheets for bookkeeping and brainstorming across a campaign
8. [Designing the Sheet](chapters/08-designing-the-sheet.md): layout, player and GM versions, room to think, accessibility
9. [Adapting to Your Game](chapters/09-adapting-to-your-game.md): D&D 5e, Pathfinder, Shadowrun 4e and Anarchy, Blades in the Dark, Daggerheart, Fate
10. [A Menu of Ideas](chapters/10-a-menu-of-ideas.md): hundreds of things you could build a sub-system around
11. [Further Reading, Watching, and Listening](chapters/11-further-reading.md): the essays, videos, podcasts and games this guide draws on

## Reading time (draft 1, 18 Nov 2026; chapter 3 re-measured after the index-card redraw)

Measured at 238 words a minute, an average adult reading speed for nonfiction. Prose, tables and the words inside figures all count; the review notes and menus don't.

| Chapter | Words (prose and tables) | Words in figures | Minutes |
|---|---|---|---|
| 1 What Sub-Systems Are For | 1,024 | 19 | 4.4 |
| 2 Kinds of Sub-Systems | 690 | 102 | 3.3 |
| 3 Your First Sub-System | 1,220 | 314 | 6.4 |
| **Little Guide** | **2,934** | **435** | **14.1** (target 10) |
| 4 Ten Common Sub-Systems | 1,964 | 75 | 8.6 |
| 5 The Designer's Toolbox | 1,677 | 75 | 7.4 |
| 6 Worked Examples | 1,442 | 1,420 | 12.0 |
| 7 Prep, Play, and Wrap-Up | 1,260 | 111 | 5.8 |
| 8 Designing the Sheet | 956 | 150 | 4.6 |
| 9 Adapting to Your Game | 1,394 | 63 | 6.2 |
| 10 A Menu of Ideas | 1,466 | 56 | 6.4 |
| 11 Further Reading, Watching, and Listening | 773 | 67 | 3.5 |
| **Big Guide** | **10,932** | **2,017** | **54.4** (target 60) |

## What's in this folder

- `chapters/`: the guide's chapters, in Markdown.
- `skeleton/`: the chapter outlines as first agreed (18 Nov 2026), frozen so you can compare a finished chapter with its plan.
- `research/`: the original research notes the guide was written from, kept for reference.
- `assets/`: every figure, as SVG. Don't edit these by hand. Regenerate them with `.venv/bin/python tools/figures.py` (one-time setup: `python3 -m venv .venv && .venv/bin/pip install -r tools/requirements.txt`) and `python3 tools/dial.py` for the dial.
- `tools/`: the figure generators and `nav.py`, which refreshes the draft navigation menus.

## Style sheet

How every chapter is written. It applies to drafts in `chapters/`, not to the archived notes in `research/`.

### Voice

- **A persuasive summary, not a rulebook.** Each section makes one claim, gives one vivid example, and points to the source that explains it fully. The guide exists to make readers want to try the ideas and read the sources.
- **Succinct.** If a sentence explains how a published mechanic works in detail, replace it with a link to the source.
- **Warm and plain.** Write for someone who has played a few RPGs and never designed anything. Use second person ("you") and short sentences. Explain any jargon the first time it appears, or cut it.
- **American spelling.** "Sub-system" keeps its hyphen. Use "GM" for game master and "PC" for player character.

### The takeaway rule

Every section ends with something the reader couldn't get from any single source: a principle, a synthesis, or a rule of thumb, such as "a clock commits the GM in advance". Links are the evidence. The takeaways are the guide.

### Links

- **Two to five links per page in the prose** (about one per 100-200 words). These are the sources the chapter's argument rests on.
- **Every chapter ends with a "Further reading, watching and listening" box** of five. Each gets one line on why it's worth the time. The box invites readers further; the inline links are evidence. They may overlap, but the box shouldn't just repeat them.
- **Link text names the source**, so it survives being printed: "the Alexandrian's *Don't Prep Plots*", never "here" or "this video".
- **Check before publishing.** Every link in a draft is listed in the chapter's review note until a person has read, watched or listened to it. `research/09-media-index.md` tracks status: ✓ checked, ◯ not yet checked, ? unconfirmed.

### Length

| Part | Chapters | Target | Reading time |
|---|---|---|---|
| Little Guide | 1-3 | about 650, 600 and 900 words | under 10 minutes |
| Big Guide | 4-11 | 1,000-2,500 words each, about 12,800 in all | about an hour |

Tables, sheets and diagrams don't count against prose length, but keep them lean.

### Shape of a chapter

1. Title and a line giving its part and reading time.
2. Short sections, each starting with a heading that states its point.
3. The takeaway at the end of each section, in **bold** or as the closing sentence.
4. The "Further reading, watching and listening" box.
5. While drafting only: a review note listing links to check and open questions. Deleted before publishing.

### Formatting

- **Tables:** four columns at most, so they fit a PDF page.
- **Diagrams:** Mermaid, which renders on GitHub. VS Code's preview needs the "Markdown Preview Mermaid Support" extension. Use a diagram where a picture beats a paragraph: clocks, dials, turn loops, sheets. For shapes Mermaid can't draw, such as the dial in chapter 1, use a simple SVG in `assets/` with a written description inside it for screen readers.
- **Examples** are generic Shadowrun-flavored unless a different game makes the point better.
- **Sheets for things** are always drawn as one of the guide's two printed templates, filled in by hand: the index card (`tools/template_card.py`) in the Little Guide, and the full page (`tools/template_sheet.py`) for bigger things in the Big Guide. Handwriting comes from `tools/handwriting.py`. The GM writes in blue pen and makes later edits in red; players write in their own pen or pencil. Handwriting is drawn as outlines from open-license fonts in `tools/fonts/`, so it looks the same everywhere. The message of every sheet figure: make the template once, then filling it in is a few marks with a pen.
- **Navigation menus** sit between ``. They exist only for drafting and are stripped from the PDF.
