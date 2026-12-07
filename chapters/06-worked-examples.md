<!-- nav:start -->
**Guide:** [Home](../README.md) · [1 Why](01-what-sub-systems-are-for.md) · [2 Kinds](02-kinds-of-sub-systems.md) · [3 First](03-your-first-sub-system.md) · [4 Ten Common](04-ten-common-sub-systems.md) · [5 Toolbox](05-the-designers-toolbox.md) · **6 Examples** · [7 Prep & Play](07-prep-play-and-wrap-up.md) · [8 Sheet](08-designing-the-sheet.md) · [9 Adapting](09-adapting-to-your-game.md) · [10 Ideas](10-a-menu-of-ideas.md) · [11 Reading](11-further-reading.md)  
**Skeleton:** [1](../skeleton/01-what-sub-systems-are-for.md) · [2](../skeleton/02-the-core-tools.md) · [3](../skeleton/03-your-first-sub-system.md) · [4](../skeleton/04-ten-common-sub-systems.md) · [5](../skeleton/05-the-designers-toolbox.md) · [6](../skeleton/06-worked-examples.md) · [7](../skeleton/07-prep-play-and-wrap-up.md) · [8](../skeleton/08-designing-the-sheet.md) · [9](../skeleton/09-adapting-to-your-game.md) · [10](../skeleton/10-a-menu-of-ideas.md) · [11](../skeleton/11-further-reading.md)  
**Research:** [00 Start](../research/00-start-here.md) · [01 Principles](../research/01-design-principles-and-process.md) · [02 Patterns](../research/02-pattern-library.md) · [03 Survey](../research/03-survey-of-existing-systems.md) · [04 Adapters](../research/04-base-system-adapters.md) · [05 Examples](../research/05-worked-examples.md) · [06 Compendium](../research/06-compendium-of-subsystem-opportunities.md) · [07 Top Ten](../research/07-top-ten-systems-compared.md) · [08 Reading & Video](../research/08-further-reading-and-videos.md) · [09 Media Index](../research/09-media-index.md)

---
<!-- nav:end -->

# 6 · Worked Examples

*The Big Guide · about 12 minutes, including the sheets · five finished designs*

Five complete sub-systems, built with the method from chapter 3 and the parts from chapter 5. They're set in Shadowrun's Seattle, but every one works in any setting with a change of names. Plot elements come first: a plot thread, a place and a relationship, then two organizations.

Each example has the same shape: what it's for, what it borrows, the sheet, the turn as a diagram, and the math. Every roll uses the d6 pool from chapter 9: roll 2 dice per rating point, and each 5 or 6 is a *hit*. All odds were computed in code, and none of these has been playtested yet.

**Read the sheets first. If a sheet makes sense at a glance, the design is probably sound; if you need the rules to understand it, the sheet needs work.**

---

## 1. Plot thread: The Arcology Doesn't Sleep

**What it's for.** A slow-burning mystery the GM doesn't have to script. In 2059 an AI called Deus seized Seattle's Renraku Arcology and trapped its residents for well over a year, and the building later became public housing ([Shadowrun Wiki](https://shadowrun.fandom.com/wiki/Renraku_Arcology?oldid=4934)). This thread asks: what if something in its systems is waking up again?

**Borrowed from:** Apocalypse World's labeled countdowns, Dungeon World's grim portents, the Three Clue Rule's clue tracking, and Sly Flourish's habit of keeping more secrets than you need.

![Plot-thread sheet for The Arcology Doesn't Sleep: Momentum 2, an eight-segment clock with three filled, a four-step knowledge track, a six-item next-beat menu, a four-step turn, inputs, outputs and player guesses.](../assets/ch6-thread-sheet.svg)

```mermaid
flowchart LR
    A["Downtime"] --> B["Roll 2 × Momentum dice<br/>tick per 5–6"]
    B --> C{"Crossed 2, 4 or 6?"}
    C -- yes --> D["Play a beat<br/>from the menu"]
    C -- no --> E["Runners act:<br/>legwork, runs, lying low"]
    D --> E
    E --> F["Adjust Momentum<br/>and KNOW"]
    F --> G["Curate the menu"]
    G --> A
```

**How it plays.** The clock is the danger, the knowledge track is the investigation, and the menu is the GM's stock of possible beats. The runners choose how loud to be. Working inside the arcology raises Momentum, which speeds the clock but also teaches them more. Every rung of knowledge is something Renraku, Knight Errant or the residents will pay for, so the mystery also pays the bills.

| Momentum | Dice | Chance the clock moves each downtime | Average downtimes to fill the clock |
|---|---|---|---|
| 1 | 2 | 56% | 12.2 |
| 2 | 4 | 80% | 6.4 |
| 3 | 6 | 91% | 4.4 |

**At Momentum 1 it's background flavor for a season. At Momentum 3 it boils over in about a month of game time. The players hold the thermostat.**

---

## 2. Place: The Slag Pit

**What it's for.** A home-away-from-home that stays useful and gets riskier the more the team relies on it. Places don't act, so this sheet has no turn of its own. It has difficulties, an attention track, and features that give the characters things to *do* there.

**Borrowed from:** the Bronze Rule's caveat (places get difficulties, not skills), D&D Bastions' facilities-as-verbs, Blades' heat, and the classic random event table.

![Place sheet for The Slag Pit: Cover 3, Talk 3, Muscle 1, a six-box Attention track with two filled, an owner relationship ladder at +1, features, a visit procedure, an event table, a next-beat menu and player notes.](../assets/ch6-place-sheet.svg)

```mermaid
flowchart LR
    A["Team arrives<br/>after a run"] --> B["Roll Attention dice"]
    B --> C{"Any 5–6?"}
    C -- yes --> D["Roll on the<br/>event table"]
    C -- no --> E["Use one feature"]
    D --> E
    E --> F{"Loud business?"}
    F -- yes --> G["Attention +1"]
    F -- no --> H["Leave"]
    G --> H
```

**How it plays.** Every visit is a small decision: the back room is safe at Cover 3, but each loud deal adds Attention, and Attention brings events. Lying low lowers Attention but costs a favor from Mags, so the relationship ladder moves too. Once Attention reaches 6, the team needs a new bar, which is its own adventure.

| Attention | Chance of an event each visit | Chance of two or more |
|---|---|---|
| 1 | 33% | 0% |
| 2 | 56% | 11% |
| 4 | 80% | 41% |
| 6 | 91% | 65% |

At Talk 3, asking Mags what's moving yields two rumors on average, and nothing at all 9% of the time. Meeting a Johnson unseen at Cover 3 succeeds 65% of the time.

**A good place sheet is a list of verbs with a price tag. If the characters can't *do* anything there, it's scenery, not a sub-system.**

---

## 3. Relationship: Vendetta

**What it's for.** Two characters bound by grievance. The feud has momentum of its own, remembers everything, and gives both sides reasons to scheme. Use it when a player character and a named rival, NPC or PC, have wronged each other at least once on screen. Use one shared sheet per feud.

**Borrowed from:** Pendragon's passions, Xanathar's rivals, Urban Shadows' Debts, Blades' status ladder, Night's Black Agents' response ladder, and the Nemesis system's memory.

![Shared vendetta sheet for Ash versus Rook: Heat 3, an Upper Hand ladder at −1 toward Ash, rungs reached up to Sabotage, Rook's four-segment scheme clock with one filled, leverage held by each side, a next-beat menu and a ledger of grievances.](../assets/ch6-vendetta-sheet.svg)

```mermaid
flowchart TD
    A["A wrong is done"] --> B["Log it: weight 1–3<br/>Heat rises · Upper Hand shifts"]
    B --> C["Each downtime: rival rolls Heat dice<br/>each 5–6 ticks the scheme"]
    C --> D{"Scheme full?"}
    D -- yes --> E["Rival acts at any rung up to Heat"]
    E --> A
    D -- no --> F{"No new wrong this downtime?"}
    F -- yes --> G["Roll d6: higher than Heat?<br/>Heat −1"]
    F -- no --> C
    G --> C
```

**The rules in brief.**

- **Grievance.** Log every wrong with a weight: 1 an insult, 2 a real loss, 3 irreparable. Heat rises by 1 (2 for a weight-3 wrong), and the Upper Hand moves toward whoever struck.
- **Calling on the feud.** Once a session, a character acting against the rival adds Heat as bonus dice. Afterward the rival gains leverage or a tick: obsession makes you predictable.
- **Leverage.** Spend it to force a hard choice: give ground, or take −2 dice on a roll you name.
- **Memory.** A rival who survives a defeat gains a scar, a counter to whatever beat them, and a new scheme aimed at it.
- **Ending.** Only restitution, public submission, death or ruin, a binding judgment, or a shared enemy ends it. At Heat 0 it goes dormant; any new wrong wakes it at Heat 2.

| Heat | Chance the scheme advances | Average downtimes to fill the scheme | Chance it cools if left alone |
|---|---|---|---|
| 1 | 33% | 12.0 | 83% |
| 2 | 56% | 6.2 | 67% |
| 3 | 70% | 4.3 | 50% |
| 4 | 80% | 3.4 | 33% |
| 5 | 87% | 2.8 | 17% |
| 6 | 91% | 2.4 | 0% |

**A cold feud barely moves and usually fades. A hot one produces a hostile act every two or three downtimes and can't cool by itself: someone has to end it. That asymmetry is the design.**

*Between two players:* each player runs their own side and declares acts openly. Agree on the highest rung allowed in session zero, and write it on the sheet.

---

## 4. Organization: The Rust Dogs, a street gang

**What it's for.** The gang is a hungry animal: it needs turf and money, and feeding it draws attention.

**Borrowed from:** the Blades crew sheet and status ladder, Reign's qualities and its bridge from heroes' deeds, Stars Without Number's asset caps, and Mausritter's goal clocks.

![Gang sheet for The Rust Dogs: Muscle 3, Reach 2, Cash 2, Nerve 3, a six-box Heat track with two filled, a six-segment goal clock with two filled, assets, the gang turn, status with rivals, a next-beat menu and what characters put in and get out.](../assets/ch6-gang-sheet.svg)

```mermaid
flowchart LR
    A["Upkeep<br/>Cash vs Size"] --> B["Act<br/>one action"] --> C["Trouble<br/>roll Heat dice"] --> D["Report<br/>as street news"] --> A
```

| Action | Roll | On a success | Cost or risk |
|---|---|---|---|
| Earn | Cash or Reach | +1 Cash next turn, or tick the goal | +1 Heat if the racket is loud |
| Expand | Reach vs the rival's Reach | Take a block; gain an asset | Status −1 with the loser |
| Hit | Muscle vs the rival's Muscle | The rival loses 1 from a rating, or an asset | +2 Heat; status −2 |
| Recruit | Nerve | Tick toward Size (3 ticks = +1 Size) | Upkeep rises with Size |
| Lie low | none | Heat −2 | Lose the turn |
| Parley | Reach or Cash vs their Nerve | Status +1 | Owe a favor on a tie |

**The math.** At Size 2, upkeep passes 65% of turns with Cash 3, but only 41% with Cash 2: growing faster than income hurts, as intended. Heat 1 brings trouble on a third of turns; Heat 3, 70%; Heat 6, 91%, with a 65% chance of losing an asset as well. A six-slice goal ticked only by successful Earns takes about nine turns, so the heroes' jobs are the intended accelerator.

**GM short form for rival gangs:** `Red Sashes · Size 2 · Rating 3 · Want: the docks [ ][ ][ ][ ] · Status −1`. One rating for everything, one roll per turn toward the goal.

**Give the players' gang a full sheet and every rival a single line. Symmetry of rules, asymmetry of paperwork.**

---

## 5. Organization: Lucky Orbit Noodles, a business

**What it's for.** A lifeline with strings attached. It pays for your life, and someone else always has a claim on it.

**Borrowed from:** Pathfinder 1e's capital and standing events, [Red Markets'](https://cannibalhalflinggaming.com/?p=1491) upkeep and dependents, Shadowrun lifestyles and contacts, and Blades' heat.

![Business sheet for Lucky Orbit Noodles: Product 3, Brand 2, Security 2, Capital 3, a six-box Exposure track with two filled, dependents and assets, the monthly turn, a next-beat menu, and what characters put in and get out.](../assets/ch6-business-sheet.svg)

```mermaid
flowchart LR
    A["Overheads"] --> B["Trade<br/>Product + Brand dice"] --> C["Decide<br/>one owner action"] --> D["Event<br/>roll Exposure dice"] --> A
```

**The math.** Product 3 plus Brand 2 is five dice. In a normal market that succeeds 54% of the time, and succeeds well only 5%. Left alone, a small business drifts down about one Capital every two or three months, and that drift is the pressure to take jobs. Exposure 2 produces an event in 56% of months; Exposure 4, in 80%. Borrowing (+2 Capital now, +2 Exposure) is the deliberate temptation: it fixes this month and roughly doubles next month's trouble.

**A business sheet should lose a little money every month on its own. That leak is what makes the characters go to work.**

---

## Next designs to try

A patron or fixer sheet, a shared safehouse, a corporation's attention clock, a contact web, and a rumor mill that carries news between all of the above. Chapter 10 has a few hundred more ideas.

---

> **Further reading, watching and listening**
>
> 1. **[Reign's company rules](https://attacksofopportunity.blogspot.com/2007/12/what-they-didnt-tell-you-about-reign.html).** The cleanest bridge between what heroes do and what organizations can do.
> 2. ***Blades in the Dark*, [heat](https://roll20.net/compendium/BITD/Rules:Heat).** The model for every attention track in this chapter.
> 3. ***Shadowrun*, Fourth Edition, Contacts (core rulebook pp. 278–280).** Two numbers that run every relationship in the setting.
> 4. **[The Nemesis system for the tabletop](https://bommyknocker.bearblog.dev/nemesis/).** How a rival remembers and changes because of what you did.
> 5. ***Red Markets*, [upkeep and dependents](https://cannibalhalflinggaming.com/?p=1491).** Money as horror, and the inspiration for the business sheet.

---

> **Review note (draft 1, 18 Nov 2026). Delete before publishing.**
>
> *Links to check:*
> - ◯ The Shadowrun Wiki's Renraku Arcology page (a fan wiki). Check the dates (seized December 2059, liberated 2063) and the "public housing" detail against *Renraku Arcology: Shutdown* or a 4th-edition Seattle book.
> - ✓ Red Markets (Cannibal Halfling).
>
> *Math:*
> - All odds were recomputed in code for this draft.
> - The vendetta's "downtimes to fill" column is now exact: 12.0, 6.2, 4.3, 3.4, 2.8, 2.4. The research draft rounded these to clock size divided by average ticks (12, 6, 4, 3, 2.4, 2).
>
> *Setting details to confirm:* Knight Errant as Seattle's police contractor in the 2070s; Puyallup, the Redmond Barrens and Tacoma as districts; the Ancients as a gang. The Rust Dogs, Red Sashes, the Slag Pit, Mags, Lucky Orbit Noodles, Ash, Dee and Rook are all invented.
>
> *Open questions:*
> - Five full examples is the longest section of the guide. Move the gang and the business to an appendix, and keep the three plot elements here?
> - Mermaid diagrams render on GitHub, and in VS Code only with the Mermaid preview extension. For the PDF they'll need converting to images at build time.
