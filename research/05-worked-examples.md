<!-- nav:start -->
**Guide:** [Home](../README.md) · [1 Why](../chapters/01-what-sub-systems-are-for.md) · [2 Kinds](../chapters/02-kinds-of-sub-systems.md) · [3 First](../chapters/03-your-first-sub-system.md) · [4 Ten Common](../chapters/04-ten-common-sub-systems.md) · [5 Toolbox](../chapters/05-the-designers-toolbox.md) · [6 Examples](../chapters/06-worked-examples.md) · [7 Prep & Play](../chapters/07-prep-play-and-wrap-up.md) · [8 Sheet](../chapters/08-designing-the-sheet.md) · [9 Adapting](../chapters/09-adapting-to-your-game.md) · [10 Ideas](../chapters/10-a-menu-of-ideas.md) · [11 Reading](../chapters/11-further-reading.md)  
**Skeleton:** [1](../skeleton/01-what-sub-systems-are-for.md) · [2](../skeleton/02-the-core-tools.md) · [3](../skeleton/03-your-first-sub-system.md) · [4](../skeleton/04-ten-common-sub-systems.md) · [5](../skeleton/05-the-designers-toolbox.md) · [6](../skeleton/06-worked-examples.md) · [7](../skeleton/07-prep-play-and-wrap-up.md) · [8](../skeleton/08-designing-the-sheet.md) · [9](../skeleton/09-adapting-to-your-game.md) · [10](../skeleton/10-a-menu-of-ideas.md) · [11](../skeleton/11-further-reading.md)  
**Research:** [00 Start](00-start-here.md) · [01 Principles](01-design-principles-and-process.md) · [02 Patterns](02-pattern-library.md) · [03 Survey](03-survey-of-existing-systems.md) · [04 Adapters](04-base-system-adapters.md) · **05 Examples** · [06 Compendium](06-compendium-of-subsystem-opportunities.md) · [07 Top Ten](07-top-ten-systems-compared.md) · [08 Reading & Video](08-further-reading-and-videos.md) · [09 Media Index](09-media-index.md)

---
<!-- nav:end -->

# 05 · Worked examples

Three first-draft designs built with the process in doc 01, on the neutral 1-6 scale using the d6 pool (doc 04, Engine 1). They are starting points for iteration and have not been playtested. Probabilities were computed in code on 16 Nov 2026.

---

## Example 1: Street gang sheet

**Purpose.** The gang is a hungry animal: it needs turf and money, and feeding it draws attention.
**Borrowed from.** Blades crew sheet and status ladder; Reign qualities and PC-deed bridge; SWN asset caps; Mausritter goal clocks.
**Used when** the PCs lead, belong to, or fight a gang over more than one session. **Not used** for one-off thugs.
**Turn.** One gang turn per downtime (about a week).

### Sheet

```
NAME:                 COLOURS / SIGN:            TURF:
LEADER:               WANT:                      TABOO (line they won't cross):
TAGS (2-3):

SIZE 0-5   0 a handful · 1 ~10 · 2 ~25 · 3 ~75 · 4 hundreds · 5 thousands

RATINGS (1-6)
MUSCLE   violence, intimidation, holding ground
REACH    turf, eyes on the street, connections
CASH     income, bribes, gear
NERVE    cohesion and morale; at 0 the gang breaks up

HEAT  [ ][ ][ ][ ][ ][ ]      GOAL: ____________  [ ][ ][ ][ ][ ][ ]
ASSETS (max Size + 2):
STATUS with others (-3 war ... +3 allied):
```

### Gang turn

1. **Upkeep.** Roll CASH against a threshold of Size (minimum 1, maximum 4). Fail: lose 1 CASH or 1 NERVE, leader's choice.
2. **Act.** Choose one action (two at Size 3+).
3. **Trouble.** Roll one d6 per point of HEAT. Any 5-6: the law or a bigger faction moves (raid, shakedown, arrest). Two or more: lose an asset as well. Then HEAT drops by 1.
4. **Report.** Tell the table what changed, as street news.

### Actions

| Action | Roll | On success | Cost / risk |
|---|---|---|---|
| Earn | CASH or REACH, Standard | +1 CASH for next turn, or tick Goal | +1 HEAT if the racket is loud |
| Expand | REACH vs rival's REACH | Take a block: gain an asset | Status -1 with the loser |
| Hit | MUSCLE vs rival's MUSCLE | Rival loses 1 from a rating you name, or an asset | +2 HEAT; status -2 |
| Recruit | NERVE, Standard | +1 Size clock tick (3 ticks = +1 Size) | Upkeep rises with Size |
| Lie low | none | HEAT -2 | Lose the turn |
| Parley | REACH or CASH vs their NERVE | Status +1 | Owe a favour on a tie |

Succeeding well (2+ net hits) doubles the effect or waives the cost.

### PC interface

- **In:** a PC-led job before the roll gives that action +2 dice; a spectacular one sets the result without rolling. A botched job gives -2 dice.
- **Out:** backup (Muscle rating as a dice pool once per session), gear and bribes up to Cash, rumours and safe passage up to Reach.

### Pacing math

- Upkeep at Size 2: Cash 3 passes 65% of turns, Cash 2 only 41%. Growing faster than income hurts, as intended.
- Heat 3 causes trouble on 70% of turns; Heat 1 on 33%. Heat 6 is 91% with a 65% chance of also losing an asset.
- A 6-segment goal ticked once per successful Earn (65% at rating 3) takes about nine turns alone; PC jobs are the intended accelerator.

### GM short form for rival gangs

`Red Sashes · Size 2 · Rating 3 · Want: the docks [ ][ ][ ][ ] · Status -1`. One rating for everything; one roll per turn toward the goal.

---

## Example 2: Cyberpunk business sheet

**Purpose.** The business is a lifeline with strings attached: it pays for your life, and someone else always has a claim on it.
**Borrowed from.** PF1 capital and standing rivalry events; Red Markets upkeep and dependents; SR4 lifestyle and contacts; Blades heat.
**Turn.** One business turn per month.

### Sheet

```
NAME:                 TRADE:                     FRONT FOR:
OWNER(S):             WHO HOLDS THE PAPER (creditor / patron):
TAGS (2-3):

RATINGS (1-6)
PRODUCT    capacity and quality of what it sells
BRAND      reputation, customers, market position
SECURITY   physical, Matrix and legal protection
CAPITAL    reserves; pays for everything; at 0 the business is insolvent

EXPOSURE [ ][ ][ ][ ][ ][ ]   debts, secrets, liabilities, corporate attention
DEPENDENTS (people it supports):
ASSETS (licences, premises, key staff, contracts):
```

### Monthly turn

1. **Overheads.** Pay 1 CAPITAL if the number of Dependents plus Assets exceeds CAPITAL x 2. Otherwise overheads are covered.
2. **Trade.** Roll PRODUCT + BRAND dice (not doubled) against the Market threshold: quiet market 1, normal 2, crowded 3, hostile 4. Fail: -1 CAPITAL. Succeed: hold. Succeed well: +1 CAPITAL, or bank a Windfall (one-off purchase at Capital + 1).
3. **Decide.** One owner action: Invest (spend 1 CAPITAL, +1 to another rating after two months), Market (BRAND roll to lower next month's threshold), Harden (SECURITY roll to remove 1 EXPOSURE), Borrow (+2 CAPITAL now, +2 EXPOSURE), Cut (drop a Dependent or Asset).
4. **Event.** Roll one d6 per point of EXPOSURE. Any 5-6: the creditor, a rival or a regulator acts. Resist with SECURITY (Standard) or accept the consequence. Two or more hits: the event is a standing problem that repeats monthly until resolved in play.

### PC interface

- **In:** runs that sabotage a rival, land a contract or bury a secret change the Market threshold by 1 for a month, remove EXPOSURE, or add an Asset.
- **Out:** the business pays each owner's lifestyle at a tier matching CAPITAL (1 street ... 6 luxury), acts as a contact with Connection equal to BRAND and Loyalty equal to the owner's stake, and launders one job's payout per month.
- **Trouble out:** every standing event is an adventure hook by design.

### Pacing math

- Product 3 + Brand 2 (5 dice) in a normal market: succeed 54%, succeed well (4+ hits) 5%. A typical small business drifts down by about one Capital every two to three months unless the owners act. That drift is the pressure to run jobs.
- Exposure 2 produces an event 56% of months; Exposure 4, 80%.
- Borrowing is a strong short-term fix that roughly doubles event frequency from a low base. Intended dominant-action check: it should feel tempting and expensive.

---

## Example 3: Vendetta system

**Purpose.** Two characters are bound by grievance. The feud has momentum of its own, remembers everything, and gives both sides reasons to scheme.
**Borrowed from.** Pendragon passions; Xanathar's rivals; Strings and Debts; Blades status; Night's Black Agents response ladder; Nemesis continuity; Daggerheart long-term countdowns.
**Used when** a PC and a named character (NPC or another PC) have wronged each other at least once on screen. One shared sheet per feud.
**Turn.** One vendetta step per downtime, plus triggers during play.

### Sheet

```
VENDETTA between ____________ and ____________
ORIGIN (the first wrong):

HEAT (0-6)  [ ][ ][ ][ ][ ][ ]      how hot the feud burns
UPPER HAND  A  -3 -2 -1  0  +1 +2 +3  B     who is currently winning

LADDER (highest rung reached; acts may not exceed HEAT)
 1 Slights   2 Sabotage   3 Threats   4 Violence   5 Blood   6 To the end

LEVERAGE held by A:                 LEVERAGE held by B:
(secrets, debts, hostages, evidence)

RIVAL'S SCHEME: ______________  [ ][ ][ ][ ]

LEDGER (date · who · what · weight 1-3)
```

### Rules

1. **Grievance.** When one side wrongs the other, log it with a weight: 1 insult or inconvenience, 2 real loss, 3 irreparable. HEAT rises by 1, or by 2 for a weight-3 wrong. UPPER HAND moves one step toward whoever struck.
2. **Scheming (each downtime).** The rival rolls one d6 per point of HEAT. Each 5-6 ticks the Scheme clock. When the clock fills, the rival acts at any rung up to current HEAT, the act is logged as a grievance, and a new scheme starts. Rule 1's Heat increase applies only if the act is at a higher rung than any before; otherwise Heat holds.
3. **Calling on the feud.** Once per session, a PC acting directly against the rival may add HEAT as bonus dice (or advantage, or +HEAT/2 on a d20). Afterward the rival gains 1 Leverage or ticks the Scheme clock once: obsession makes you predictable.
4. **Leverage.** Spend 1 Leverage to force a hard choice: the target gives ground (UPPER HAND moves a step) or takes a penalty of -2 dice on a roll you name. Leverage is gained by discovery in play, by the upper hand reaching +2, or from rule 3.
5. **Cooling.** After a downtime with no new grievance from either side, roll a d6. If it is higher than HEAT, HEAT drops by 1.
6. **Memory.** A rival who survives a defeat gains a scar (a visible change), a counter (a specific defence against whatever beat them), and the next scheme targets the method or ally that hurt them.
7. **Ending.** A vendetta ends only by restitution accepted, public submission, death or ruin, a binding third-party judgment, or a shared enemy that both sides rate above the feud. At HEAT 0 with no ending, it goes dormant: keep the sheet. Any new grievance wakes it at HEAT 2.

### PC vs PC

Both players run their own side. Each rolls the scheming step for themselves and declares acts openly. Agree the maximum rung in session zero and write it on the sheet as a line.

### Pacing math

| Heat | Chance the scheme advances this downtime | Avg ticks | Avg downtimes to fill a 4-clock | Chance to cool if left alone |
|---|---|---|---|---|
| 1 | 33% | 0.33 | 12 | 83% |
| 2 | 56% | 0.67 | 6 | 67% |
| 3 | 70% | 1.00 | 4 | 50% |
| 4 | 80% | 1.33 | 3 | 33% |
| 5 | 87% | 1.67 | 2.4 | 17% |
| 6 | 91% | 2.00 | 2 | 0% |

A cold feud barely moves and usually fades. A hot one produces a hostile act every two or three downtimes and will not cool by itself at Heat 6; someone has to end it. That asymmetry is the design.

### Adapters

- **5e / d20:** scheming and cooling stay as written (they need only d6s). Rule 3 grants advantage; Leverage imposes disadvantage. Run the rival's acts as Xanathar's-style rival actions during downtime.
- **Pathfinder 2e:** treat Heat as a Victory Point pool and Leverage as an Influence-style weakness the rival can exploit; use the duel subsystem at rung 4-5.
- **SR4:** Heat dice are a normal hits-on-5-6 test. Each act at rung 4+ gives the aggressor 1 Notoriety. Leverage can be written as a contact with negative Loyalty.
- **Anarchy:** the GM spends a Plot Point to trigger a filled Scheme clock mid-scene; a player spends one to use rule 3 a second time in a session.

---

## Next designs to try

Place sheets (a district, a bar, a haunted site), sub-plot fronts with player-visible clocks, a patron or fixer relationship sheet, a shared safehouse, and a rumour economy that carries news between all of the above.
