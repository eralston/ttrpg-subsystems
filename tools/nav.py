"""Insert (or refresh) a draft-phase nav menu at the top of every guide and research doc.

The menu sits between <!-- nav:start --> and <!-- nav:end --> markers, so rerunning
replaces it in place and it can be stripped cleanly before the PDF build.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

guide = [
    ("Home", "README.md"),
    ("1 Why", "chapters/01-what-sub-systems-are-for.md"),
    ("2 Kinds", "chapters/02-kinds-of-sub-systems.md"),
    ("3 First", "chapters/03-your-first-sub-system.md"),
    ("4 Ten Common", "chapters/04-ten-common-sub-systems.md"),
    ("5 Toolbox", "chapters/05-the-designers-toolbox.md"),
    ("6 Examples", "chapters/06-worked-examples.md"),
    ("7 Prep & Play", "chapters/07-prep-play-and-wrap-up.md"),
    ("8 Sheet", "chapters/08-designing-the-sheet.md"),
    ("9 Adapting", "chapters/09-adapting-to-your-game.md"),
    ("10 Ideas", "chapters/10-a-menu-of-ideas.md"),
    ("11 Reading", "chapters/11-further-reading.md"),
]
research = [
    ("00 Start", "research/00-start-here.md"),
    ("01 Principles", "research/01-design-principles-and-process.md"),
    ("02 Patterns", "research/02-pattern-library.md"),
    ("03 Survey", "research/03-survey-of-existing-systems.md"),
    ("04 Adapters", "research/04-base-system-adapters.md"),
    ("05 Examples", "research/05-worked-examples.md"),
    ("06 Compendium", "research/06-compendium-of-subsystem-opportunities.md"),
    ("07 Top Ten", "research/07-top-ten-systems-compared.md"),
    ("08 Reading & Video", "research/08-further-reading-and-videos.md"),
    ("09 Media Index", "research/09-media-index.md"),
]

skeleton = [(p.name.split("-")[0].lstrip("0"), f"skeleton/{p.name}") for p in sorted((root / "skeleton").glob("[0-9]*.md"))]

START, END = "<!-- nav:start -->", "<!-- nav:end -->"
pattern = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n*", re.S)


def row(label, items, here):
    parts = []
    for name, target in items:
        if target == here:
            parts.append(f"**{name}**")  # current page: bold, not a link
        else:
            rel = Path(target).relative_to(Path(here).parent) if Path(target).parent == Path(here).parent \
                else Path("..") / target if Path(here).parent != Path(".") else Path(target)
            parts.append(f"[{name}]({rel.as_posix()})")
    return f"{label} " + " · ".join(parts)


for _, here in guide + skeleton + research:
    path = root / here
    nav = "\n".join([
        START,
        row("**Guide:**", guide, here) + "  ",
        row("**Skeleton:**", skeleton, here) + "  ",
        row("**Research:**", research, here),
        "",
        "---",
        END,
        "",
        "",
    ])
    text = pattern.sub("", path.read_text())
    path.write_text(nav + text)
    print("nav ->", here)
