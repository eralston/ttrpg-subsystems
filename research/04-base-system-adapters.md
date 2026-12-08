<!-- nav:start -->
**Guide:** [Home](../README.md) · [1 Why](../chapters/01-what-sub-systems-are-for.md) · [2 Kinds](../chapters/02-kinds-of-sub-systems.md) · [3 First](../chapters/03-your-first-sub-system.md) · [4 Ten Common](../chapters/04-ten-common-sub-systems.md) · [5 Toolbox](../chapters/05-the-designers-toolbox.md) · [6 Examples](../chapters/06-worked-examples.md) · [7 Prep & Play](../chapters/07-prep-play-and-wrap-up.md) · [8 Sheet](../chapters/08-designing-the-sheet.md) · [9 Adapting](../chapters/09-adapting-to-your-game.md) · [10 Ideas](../chapters/10-a-menu-of-ideas.md) · [11 Reading](../chapters/11-further-reading.md)  
**Skeleton:** [1](../skeleton/01-what-sub-systems-are-for.md) · [2](../skeleton/02-the-core-tools.md) · [3](../skeleton/03-your-first-sub-system.md) · [4](../skeleton/04-ten-common-sub-systems.md) · [5](../skeleton/05-the-designers-toolbox.md) · [6](../skeleton/06-worked-examples.md) · [7](../skeleton/07-prep-play-and-wrap-up.md) · [8](../skeleton/08-designing-the-sheet.md) · [9](../skeleton/09-adapting-to-your-game.md) · [10](../skeleton/10-a-menu-of-ideas.md) · [11](../skeleton/11-further-reading.md)  
**Research:** [00 Start](00-start-here.md) · [01 Principles](01-design-principles-and-process.md) · [02 Patterns](02-pattern-library.md) · [03 Survey](03-survey-of-existing-systems.md) · **04 Adapters** · [05 Examples](05-worked-examples.md) · [06 Compendium](06-compendium-of-subsystem-opportunities.md) · [07 Top Ten](07-top-ten-systems-compared.md) · [08 Reading & Video](08-further-reading-and-videos.md) · [09 Media Index](09-media-index.md)

---
<!-- nav:end -->

# 04 · Base-system adapters

Design on the neutral scale first, then convert. Probabilities below were computed in code on 16 Nov 2026.

## The neutral scale

Every entity stat is a **Rating (R) from 1 to 6**. 1 is marginal, 3 is competent and local, 6 is the best in the city. 0 means the entity lacks the capability. This matches Shadowrun's 1-6 ratings and Reign's 1-6 company qualities, and converts cleanly to d20 modifiers.

Difficulty comes in four steps: **Easy, Standard, Hard, Extreme**.

Outcomes come in three steps by default: **fail, succeed, succeed well** (margin of 2+ hits, or 5+ on a d20). Add a critical failure step only where the base game already has one.

## Engine 1: d6 pool (native to Shadowrun 4e and Anarchy)

Roll **2 x R** six-sided dice. Each 5 or 6 is a hit. Thresholds: Easy 1, Standard 2, Hard 3, Extreme 4.

| Rating | Dice | Easy (1) | Standard (2) | Hard (3) | Extreme (4) | Avg hits |
|---|---|---|---|---|---|---|
| 1 | 2 | 56% | 11% | 0% | 0% | 0.67 |
| 2 | 4 | 80% | 41% | 11% | 1% | 1.33 |
| 3 | 6 | 91% | 65% | 32% | 10% | 2.00 |
| 4 | 8 | 96% | 80% | 53% | 26% | 2.67 |
| 5 | 10 | 98% | 90% | 70% | 44% | 3.33 |
| 6 | 12 | 99% | 95% | 82% | 61% | 4.00 |

Opposed rolls (attacker dice vs defender dice): win / tie / lose.

| Pools | Win | Tie | Lose |
|---|---|---|---|
| 6 vs 6 | 38% | 24% | 38% |
| 8 vs 6 | 54% | 21% | 25% |
| 10 vs 6 | 67% | 17% | 16% |
| 12 vs 6 | 77% | 12% | 10% |
| 4 vs 8 | 13% | 18% | 69% |

Ties are common, so decide in advance who wins them. Default: the defender, or "both pay a cost".

## Engine 2: d20 (D&D 5e and d20 family)

Roll **d20 + 2 x R** against DC 10 (Easy), 14 (Standard), 18 (Hard), 22 (Extreme).

| Rating | Mod | DC 10 | DC 14 | DC 18 | DC 22 |
|---|---|---|---|---|---|
| 1 | +2 | 65% | 45% | 25% | 5% |
| 2 | +4 | 75% | 55% | 35% | 15% |
| 3 | +6 | 85% | 65% | 45% | 25% |
| 4 | +8 | 95% | 75% | 55% | 35% |
| 5 | +10 | 100% | 85% | 65% | 45% |
| 6 | +12 | 100% | 95% | 75% | 55% |

The two engines agree at Rating 3 against Standard (65%). The pool is much harsher on low ratings and kinder to high ones; the d20 is flatter. If a low-rated underdog should have a real chance, use the d20; if size should dominate, use the pool.

## D&D 5e hooks

- **Entity modifier:** +2 x R, as above, sits inside 5e's bounded range (a level 20 expert has roughly +11 to +17).
- **PC input (pattern D1):** a successful adventure or downtime activity gives the entity advantage on its next roll, or +1 R for one turn. A botched one imposes disadvantage.
- **Turn clock:** use the 2024 Bastion turn of 7 days (V) or Xanathar's workweek so the sub-system shares a calendar with official downtime.
- **Existing rules to connect to:** Bastions and their orders (V); Xanathar's rivals and complications (V); renown (M). If the group already has Bastions, a gang or business can simply be a special facility with its own sheet.
- **Rewards out:** gold is weak currency in 5e. Prefer hirelings, information, safe houses, advantage on specific checks, and renown.

## Pathfinder hooks

**Second Edition.** Do not use the +2 x R shortcut; PF2 math is level-based.

- Give the entity a **Level** and treat each stat as a skill with a proficiency rank. Modifier = level + 2 (trained), 4 (expert), 6 (master) or 8 (legendary), plus an optional ability-like bonus (M). Map Rating 1-2 to trained, 3-4 expert, 5 master, 6 legendary.
- Use the GM Core level-based DC table and the four degrees of success (M).
- Build tracks with **Victory Points**, which the book presents as the foundation for making your own subsystems (V). Reuse Influence, Infiltration, Research, Reputation, Chases, Duels, Leadership and Hexploration before inventing anything (V).
- Kingmaker's kingdom is the worked model of an entity-as-character: four abilities, Ruin, Unrest, monthly turns, leadership roles (V). Borrow the shape and keep a quarter of the weight.

**First Edition.** Ultimate Campaign already supplies downtime capital (Goods, Influence, Labor, Magic at 20, 30, 20 and 100 gp per point), rooms and teams, a four-phase downtime day, and kingdom building (V). A PF1 gang is an organisation made of teams; a business is a building made of rooms. Add only what is missing: a goal clock, a heat track and relationships.

## Shadowrun 4th Edition hooks

- **Dice:** Engine 1 is SR4's own test (attribute + skill in d6, hits on 5-6, thresholds 1-4) (M). An entity's pool is 2 x R; let the PC running the action substitute their own skill pool when they personally lead.
- **Glitches:** if half or more of the dice show 1, something goes wrong even on a success (M). Entities with small pools glitch often, which suits small gangs.
- **Extended tests** fit long projects: accumulate hits toward a threshold over weekly or monthly intervals (M). This is a native progress clock.
- **Contacts:** Connection and Loyalty, 1-6 each (V). A faction or business the PCs deal with can be written as a group contact with those two numbers plus a goal clock. A contact agrees to favours rated at or below its Loyalty (V).
- **Reputation:** Street Cred, Notoriety and Public Awareness are tracked separately, and 2 Street Cred can be burned to shed 1 Notoriety (V). Give gangs and businesses the same three numbers so runner and organisation reputations interact.
- **Lifestyle:** monthly lifestyle cost is the standard money sink (M). Let a business or gang pay a PC's lifestyle at a tier tied to its Cash rating.
- **Edge:** give a player-run entity 1 Edge per session to reroll failures, spent by whoever speaks for it.

## Shadowrun Anarchy hooks

- First-edition Anarchy uses the Cue System: players take Narrations in turn, characters have Cues and Tags, and Plot Points let players alter the scene or turn order (V). It still rolls pools of d6 (V), so Engine 1 applies unchanged.
- **Sheet style:** write entities the way Anarchy writes characters: a few ratings, 2-3 Tags, 3 Cues (things members say or do), and one or two special abilities in the role of Shadow Amps.
- **Plot Point interface:** spending a Plot Point is the natural way to invoke an entity ("my gang shows up", "the rival makes a move now"). The GM can spend Plot Points to advance a rival's clock.
- **Keep it lighter:** in Anarchy, cap entity sheets at three ratings and one track.
- **Anarchy 2.0:** developed with Black Book Editions and in retail from 11 Nov 2026 (V). Community reports say Plot Points and Edge were merged into a single resource (V, forum report, not checked against the book). Re-check this section against the 2.0 core book before relying on it.

## Sources

- SR4 core rulebook, Contacts pp. 278-280 and Reputation pp. 257-258.
- Anarchy overview. https://www.enworld.org/threads/shadowrun-lightens-up-with-shadowrun-anarchy.663917 ; https://pedebrand.pages.dev/shadowrun-anarchy-explained
- Anarchy 2.0. https://icv2.com/articles/news/view/63579/shadowrun-rpg-unleashes-anarchy-2-0 ; https://www.catalystgamelabs.com/news/shadowrun-anarchy-2-0-is-coming-to-kickstarter
- PF2 subsystems. https://2e.aonprd.com/Rules.aspx?ID=1187 ; Kingmaker https://2e.aonprd.com/Rules.aspx?ID=1741
- PF1 capital values. https://aonprd.com/Rules.aspx?ID=1261 ; phases https://aonprd.com/Rules.aspx?ID=1256
- D&D 2024 Bastion turns. https://www.worldanvil.com/w/tales-of-greyhawk-autumnfyr/a/bastion-rules-overview-article
- Xanathar's rivals. https://cyborgsandmages.gitbook.io/streets-of-waterdeep/modifikacii-pravil/optional-rules/downtime-revisited
