# 0016: One map, shaped like Britain

## Decision
Every seed now plays on the same land: the outline of Britain and Ireland, 100 × 100 tiles at about 10 km each, set inside the 6-tile sea border. The outline is a table of characters in `fogline/britain.py`, drawn from coordinates I wrote by hand, so there is no outside data to license.

Each people has a fixed home. Frostmark is in the Highlands, Saltreach on the north-east coast, Ironhold in the Welsh hills, Dunerunners in the flat east and Verdance in the south-west. The seed still decides where in its home each capital stands, the open country, the nodes, the outposts and the towns. There are no ships, so Ireland and the islands are scenery: capitals, outposts and nodes are only placed on the mainland.

Civs that aren't rich in timber also get a small spare forest (150 timber, regrowing 1 a tick).

## Why
The generated map was a square with rounded corners. Nobody could tell one seed's picture from another's. A shape people know makes a run easier to follow.

The spare forest fixes a fault I found while explaining Saltreach's refusals (ADR 0015). Ironhold, Saltreach and Dunerunners had one forest each, with their starting lumber camp already on it. Every further lumber camp they ordered was refused. No tile hint could have helped. A test now asks the engine, on 20 seeds, whether each civ has room for a farm, housing, a lumber camp, a mine and a workshop on the first tick.

That is room to build, not a promise. The Phase 4 check still needs each ruler to order three kinds of building. The bar hasn't moved.

## Not chosen
- **Split the one forest into two halves.** The total would stay the same, but a ruler who never built the second camp would run short sooner than before.
- **Tell rulers which buildings would count.** It would pass the check and spoil the finding.
- **Real place names for the viewer.** Rulers are never told where they are, so I kept the invented names everywhere. "Thornwick" turned out to be a real bay in Yorkshire, so that town is now Thornhollow.
- **Other homes and sizes.** I measured four layouts at two sizes and two scout speeds. With the peoples closer together in the south, first contact came at a median of tick 21 to 23. At 120 tiles tall it mostly came after tick 70.

## What it cost
- Runs from before this can only be replayed or resumed at the commit in their manifest. Their results aren't directly comparable with runs on this map.
- Dunerunners start with 300 timber instead of 650, because the spare forest made their timber last too long. No tuned window was widened.
- Seeds differ less than they did. The coastline, the homes and who neighbours whom are now the same every time.

## What I would not trust
- **Frostmark is cut off.** With one scripted scout each, it had met nobody by tick 150 on 10 of 20 seeds. It is short of stone, so on those seeds trade can't help it for a long time. The median contact time hides this, so contact is reported per civ.
- **A ruler could work out where it is.** No prompt names a real place and a test checks for that, but a model that explores enough coast might recognise it. I can't rule that out.
- The run-out windows are tested on seed 1 only. Over seeds 1 to 5 Ironhold's food ran out as early as tick 46, against a target of 60 to 80.
