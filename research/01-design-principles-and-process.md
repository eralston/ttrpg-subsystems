<!-- nav:start -->
**Guide:** [Home](../README.md) · [1 Why](../chapters/01-what-sub-systems-are-for.md) · [2 Kinds](../chapters/02-kinds-of-sub-systems.md) · [3 First](../chapters/03-your-first-sub-system.md) · [4 Ten Common](../chapters/04-ten-common-sub-systems.md) · [5 Toolbox](../chapters/05-the-designers-toolbox.md) · [6 Examples](../chapters/06-worked-examples.md) · [7 Prep & Play](../chapters/07-prep-play-and-wrap-up.md) · [8 Sheet](../chapters/08-designing-the-sheet.md) · [9 Adapting](../chapters/09-adapting-to-your-game.md) · [10 Ideas](../chapters/10-a-menu-of-ideas.md) · [11 Reading](../chapters/11-further-reading.md)  
**Skeleton:** [1](../skeleton/01-what-sub-systems-are-for.md) · [2](../skeleton/02-the-core-tools.md) · [3](../skeleton/03-your-first-sub-system.md) · [4](../skeleton/04-ten-common-sub-systems.md) · [5](../skeleton/05-the-designers-toolbox.md) · [6](../skeleton/06-worked-examples.md) · [7](../skeleton/07-prep-play-and-wrap-up.md) · [8](../skeleton/08-designing-the-sheet.md) · [9](../skeleton/09-adapting-to-your-game.md) · [10](../skeleton/10-a-menu-of-ideas.md) · [11](../skeleton/11-further-reading.md)  
**Research:** [00 Start](00-start-here.md) · **01 Principles** · [02 Patterns](02-pattern-library.md) · [03 Survey](03-survey-of-existing-systems.md) · [04 Adapters](04-base-system-adapters.md) · [05 Examples](05-worked-examples.md) · [06 Compendium](06-compendium-of-subsystem-opportunities.md) · [07 Top Ten](07-top-ten-systems-compared.md) · [08 Reading & Video](08-further-reading-and-videos.md) · [09 Media Index](09-media-index.md)

---
<!-- nav:end -->

# 01 · Design principles and process

## What a sub-system is

A sub-system is a small, self-contained set of rules that takes over when play moves to a part of the fiction the core rules handle badly or collapse into one roll. Pathfinder's GM Core describes subsystems in those terms and warns against using one every time it could apply; they work best used with intention (V). The Alexandrian's "game structures" essays make the same point from the other side: a structure tells players what they are trying to do and what they can do next, and games tend to produce more of whatever they give structure to (V).

Two families, often combined:

- **Entity sheets.** A faction, place, business or relationship gets stats, tracks and assets, like a character. Fate calls this the Bronze Rule or Fate Fractal: anything can be treated as a character (V). Ryan Macklin's caveat is the useful part: only things that can act get skills; passive things get difficulty ratings, aspects and stress (V).
- **Procedures.** A fixed loop for an activity: travel, downtime, negotiation, a faction turn, session zero. The value is the order of steps and the triggers, more than the dice.

## Why bother: the case in brief

Core rules mostly resolve moments: a swing, a spell, a check. They rarely model the particular plot, people and places of one campaign. A bespoke sub-system fills that gap in five ways. Doc 07 makes the full argument with examples.

- **Memory.** The sheet remembers what happened three sessions ago so nobody has to.
- **Commitment.** A clock or ladder commits the GM in advance, so consequences arrive because they were earned, not because the GM felt like it. Apocalypse World frames its clocks as a way to bid on future events without scripting them (V).
- **Legibility.** Players can see stakes and plan around them, which is what makes a choice meaningful.
- **Entanglement.** Numbers produced in one session create opportunities in the next. Heat from Tuesday's job is the reason for Friday's raid.
- **Fairness.** The same procedure applies to the PCs' gang and the rival's.

## Anatomy checklist

Every design in this project should be able to fill in these nine slots.

1. **Purpose.** The tension it creates, in one sentence.
2. **Trigger and exit.** When it switches on, when it switches off, when it is skipped.
3. **Scale and clock.** What one "turn" is (scene, session, week, month) and what one point of a stat means.
4. **Stats.** 4-6 rated qualities. Each must be rolled, spent, or damaged; cut any that are only described.
5. **Tracks.** At most two clocks or meters (progress, heat, stress, countdown).
6. **Actions.** A short menu of things the entity can do on its turn, plus a default action.
7. **Resolution.** How rolls are made and what the outcomes are, including partial results.
8. **Interfaces.** What PCs put in, what they get out, and how the sub-system talks to other sub-systems.
9. **Arc.** How it grows, decays, ends or transforms.

Alexandrian's test for a complete structure is close to this list: clear triggers for each part, a default goal, a default action, and closed loops so that finishing one cycle sets up the next (V).

## The process

1. **Name the fantasy.** "The gang is a hungry animal we have to feed" is a design goal. "Rules for gangs" is not.
2. **Look for precedent.** Check doc 03. Most ideas have been done; borrow the skeleton and change the skin.
3. **Try the cheapest tool first.** In order: a single roll with a consequence, a clock, a victory-point track, an existing sub-system reskinned, an entity sheet, a full new procedure. Stop at the first one that delivers the fantasy.
4. **Pick the loop.** Decide the turn length and the 3-5 steps. Write it as a numbered procedure.
5. **Choose stats from the actions.** List what the entity does, then name the smallest set of stats that those actions roll, spend or damage.
6. **Wire the interfaces.** Write the inputs (PC missions change a stat for one turn, PCs spend coin or downtime) and outputs (gear, backup, information, obligations, trouble).
7. **Set the numbers.** Use the neutral 1-6 scale in doc 04. Compute success chances and expected pacing (how many turns until a clock fills, how long until a resource runs out). Run the math in code.
8. **Add the pressure valve and the death spiral check.** See balance checks below.
9. **Write the one-page sheet and playtest for three turns.** Cut anything nobody touched.

### Introducing and retiring a sub-system

- **Pitch it in one sentence** and get a player to volunteer as keeper of the sheet.
- **Start one step down the accounting ladder** from the final design. Add the second track or the asset list only after the first has been used.
- **Review after three turns** with two questions: what did nobody touch, and what did we argue about?
- **Retire it openly** when its arc is over. Convert what remains into a tag on another sheet so the history is kept.

## Design dials

Most differences between published sub-systems come down to where they set these eight dials. Decide each one on purpose. Examples are from doc 07.

| Dial | One end | Other end | Notes |
|---|---|---|---|
| Accounting | Tags and one clock (Mausritter factions) | Ledgers and several currencies (PF1 downtime, Kingmaker) | Step up only when the lighter level fails. The ladder is: tag, clock, rating plus clock, assets, currencies |
| Who drives | GM alone (fronts) | Players run the sheet (Blades crew) | Player-run sub-systems survive; GM-only ones get skipped when prep is short |
| Visibility | Hidden (Conspyramid) | On the table (Tension Pool dice, open clocks) | Visible pressure changes behaviour; hidden pressure only produces surprises |
| Tick source | GM judgment (Apocalypse World clocks) | Automatic: every roll, every test, every week (Daggerheart standard countdowns, Torchbearer's grind, Bastion turns) | Automatic ticks are fair and relentless; judged ticks are flexible and easy to forget |
| Randomness | Fixed gains (Blades Deep Cuts downtime) | A roll every turn (Stars Without Number) | Rolls create news; fixed gains create plans |
| Reset rhythm | Never (trauma, Sanity) | Every session (13th Age icon dice) | Threshold resets (heat converting to a wanted level) sit in between |
| Coupling | Sealed off (Bastions as written) | Feeds and is fed by everything (Blades) | Aim for at least one input from and one output to another live sub-system |
| Symmetry | Same rules for PCs and NPCs (SWN, Reign) | Different rules per side (Conspyramid vs agents) | Symmetry is fair and costs GM time; give NPCs a short form |

## Lessons from the second research pass

Patterns that recur across the systems compared in doc 07.

1. **Meters matter at thresholds.** Theros piety pays out at 3, 10, 25 and 50 and takes the benefit away if the score drops below the line (V). Pathfinder reputation changes how a group treats the party at fixed tiers (V). Design the thresholds and what happens at each before choosing the scale.
2. **Two-stage tracks give tactics and an arc.** A fast track that overflows into a slow, lasting one: Blades heat fills at 9, becomes a wanted level and clears (V); the last stress box becomes a permanent trauma (V).
3. **Make the bad meter useful.** Alien's stress dice count toward success as well as triggering panic (V). Blades stress is fuel for pushing and resisting (V). Shadowrun Notoriety helps intimidation (V). Players engage with a meter they can spend or exploit.
4. **Let one sub-system absorb damage for another.** Delta Green agents can spend Willpower to shift Sanity loss onto a Bond, which lowers that relationship's score (V). The trade is the drama.
5. **Scale the tick, not the track.** Ironsworn uses one ten-box track everywhere; the rank decides how much each mark fills, from three boxes down to a single tick (V). Uniform sheets, variable length.
6. **Let player action be the clock.** In Torchbearer a turn passes when a test is made, and every fourth turn costs a condition (V). Time pressure then follows from choices, not from the GM watching a calendar.
7. **Give people jobs.** The One Ring's Guide, Hunter, Look-out and Scout each roll for their part of a journey (V). Roles spread both bookkeeping and spotlight.
8. **Roll for involvement at the start of the session.** 13th Age players roll a d6 per icon relationship point; 5s and 6s must show up in play (V). It guarantees the sub-system appears. The known cost is a session swamped by too many results (V), so cap it.
9. **Pre-commit the antagonist.** The Vampyramid is a ladder of responses the conspiracy makes as agents climb its organisation chart (V). The GM does not decide in the moment how hard to hit back.
10. **Guarantee progress in downtime.** Daggerheart advises that a failed project roll should still move things forward (V); a Blades long-term project ticks even on a poor roll (V); Deep Cuts drops the roll entirely (V). A dead downtime turn teaches players to skip downtime.
11. **Create by playing.** A Song of Ice and Fire houses are built by rolling resources and then historical events that raise and lower them (V), so a new house arrives with scars and hooks.
12. **Fixed slots force choices.** Two downtime activities per score in Blades (V), or one to four hexploration activities a day by Speed in Pathfinder (V). A budget of actions is the simplest way to make a menu interesting.

## Balance checks

- **Pacing math.** For every clock, state the expected number of turns to fill it. If the answer is longer than the campaign arc or shorter than two sessions, change the size.
- **Positive feedback.** If winning makes winning easier (more assets, more dice), add a cost that scales with size: upkeep, heat, attention from bigger rivals. Blades in the Dark does this with tier (rep earned shrinks against weaker targets) and with war status costing hold (V).
- **Negative feedback.** If losing makes losing more likely, add a floor, a comeback action, or let PCs adventure to fix it. Reign's rule that PC deeds can shift a company's quality for one roll is the classic valve (V).
- **Dominant action.** If one action is always best, give it a cost, a cooldown, or a requirement.
- **Bookkeeping budget.** Medium crunch means a turn takes under five minutes per sheet and no arithmetic beyond adding small numbers.
- **Bubble test.** The Alexandrian's criticism of D&D 2024 Bastions is that they sit apart from the rest of the campaign (V). Every sub-system here must be able to be threatened by, and to threaten, the main game.
- **Symmetry test.** Can the GM run a rival sheet with the same rules in under two minutes? If not, give NPC entities a short form (one rating, one goal clock).
- **Dissociation test.** Each player decision should correspond to a decision someone in the fiction is making.

## Common failure modes

- **Spreadsheet creep.** Kingdom rules are the cautionary tale; the Pathfinder 2e Kingmaker rules prompted community rewrites that strip out whole layers (V).
- **Orphaned sub-system.** Nobody remembers to run it. Fix with a hard trigger ("at the start of every downtime") and a visible artifact on the table.
- **GM-only solitaire.** A faction turn the players never see. Fix by reporting results as rumours and by letting PCs spend actions inside it.
- **Stats that only describe.** A number never rolled is a tag; write it as a word.
- **One true path.** A procedure with no decisions is a cutscene. Each step needs a choice or should be automatic.
- **Session swamping.** Too many sub-systems demanding attention at once. 13th Age GMs report sessions crowded by icon results (V). Keep three or four live and cap what each can inject per session.
- **Dead turns.** A turn in which nothing changes. Give every roll a partial result or drop the roll.
- **Unteachable.** If it cannot be explained in two minutes with the sheet in hand, it will not be used. Introduce one track at a time.
- **Replacing roleplay.** Draw Steel's negotiation guidance frames its rules as giving structure, risk and reward to a conversation, not replacing it, and says to skip them for simple asks (V).

## Session zero as a model procedure

Session zero is a good template for a game-agnostic sub-system because it is a procedure with outputs, not a set of stats. Its parts map cleanly onto the anatomy list: a trigger (before the campaign), a checklist of topics, named tools, a written artifact, and rules for revisiting it.

- CATS (Content, Aim, Tone, Subject matter), by Patrick O'Leary, for pitching the game (V).
- Lines and Veils, by Ron Edwards, for content limits; treated as a living list anyone can update (V).
- The Same Page Tool, by Chris Chinn (Bankuei), for play-style expectations (V).
- The X-Card, by John Stavropoulos, for use during play (V).
- Stars and Wishes, by Lu Quade, for feedback after play (V).
- The TTRPG Safety Toolkit, curated by Kienna Shaw and Lauren Bryant-Monk, collects these (V).

Design lesson: a procedure can be robust with no dice at all if it has a trigger, a fixed agenda, an artifact, and a revisit rule.

## Blank template

```
NAME / TYPE:                      SCALE (0-5):        TURN LENGTH:
PURPOSE (one sentence):
USED WHEN:                        NOT USED WHEN:
WANT (goal):                      TABOO / LIMIT:
TAGS (2-3 words each):

STATS (1-6)      current / max    what it rolls / pays for / what damages it
1.
2.
3.
4.
TRACKS: [clock name, size, fills when, effect when full] x2 max
ASSETS (cap = ___):
RELATIONSHIPS (-3..+3):

TURN PROCEDURE
1.  2.  3.  4.  5.
ACTIONS MENU (cost, roll, result):
PC INPUTS:                        PC OUTPUTS:
GROWTH / DECAY / END CONDITIONS:
PACING MATH (expected turns per clock; checked on ___):
```

## Sources

- Pathfinder 2e GM Core, Chapter 4: Subsystems. https://2e.aonprd.com/Rules.aspx?ID=1187
- The Alexandrian, Game Structures series. https://thealexandrian.net/?p=15126 and Part 11 https://thealexandrian.net/?p=15203
- The Alexandrian, "D&D 2024: The Bastion Bubble". https://thealexandrian.net/?p=52045
- Fate SRD, The Bronze Rule. https://fate-srd.com/fate-system-toolkit/bronze-rule and Macklin, "The Limitations of the Bronze Rule" https://fate-srd.com/odds-ends/limitations-bronze-rule
- Draw Steel, Creating and Running Negotiations. https://drawsteel-toolkit.pages.dev/heroes/ch16-for-the-director/creating-and-running-negotiations
- Blades in the Dark, The Faction Game. https://roll20.net/compendium/BITD/The%20Faction%20Game
- Reign company rules summary. https://attacksofopportunity.blogspot.com/2007/12/what-they-didnt-tell-you-about-reign.html
- Daggerheart, Session Zero. https://www.daggerheart.com/sessionzero/
- Safety tools list with authors. https://thegiftofgabes.itch.io/safety-tools-and-wellbeing-a-curated-list
- Domainkeeper (Kingmaker kingdom rewrite). https://paizo.com/threads/rzs5agp3
- Apocalypse World countdown clocks. https://daily-apocalypse.com/daily-apocalypse/85-threat-countdown-clocks
- Theros piety. https://www.nerdsandscoundrels.com/piety-5e-theros/
- PF2 Reputation. https://2e.aonprd.com/Rules.aspx?ID=1234
- Blades heat and stress. https://roll20.net/compendium/BITD/Rules:Heat ; https://roll20.net/compendium/BITD/Rules:Stress%20and%20Trauma ; downtime https://roll20.net/compendium/BITD/Downtime%20activities
- Alien RPG stress. https://www.enworld.org/goto/post?id=7943458
- Delta Green Bonds. https://scottmortimer.notion.site/Delta-Green-Basics-258d535ac1e580e2be96ec16f0e81073
- Ironsworn ranks. https://celestialisle.pages.dev/systems/Ironsworn/Undertake-a-Journey
- Torchbearer grind. https://necropraxis.com/?p=3442
- The One Ring journey roles. https://tor2025.pages.dev/Notes/Cheat-Sheet
- 13th Age icon rolls. https://slyflourish.com/icon_rolls.html ; swamping complaint https://www.enworld.org/goto/post?id=6253105
- Vampyramid. https://www.enworld.org/threads/nights-black-agents-review.476957
- Daggerheart projects. https://en.daggerheart.su/rule/using-downtime
- A Song of Ice and Fire house creation. https://midasintelligence.blogspot.com/2019/05/building-noble-house-for-game-of.html
- PF2 Hexploration. https://2e.aonprd.com/Rules.aspx?ID=3103
