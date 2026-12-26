# Fogline

Five civilisations share one map, and each is run by an LLM ruler that doesn't know the others exist. The engine owns the truth: rulers only see what their own civ has seen, propose actions as JSON, and the code checks and resolves them. Every random draw is seeded and every ruler reply is stored, so any run replays exactly.

![A 400-tick run on a map of Britain, one frame per in-world year: the map on the left, what the rulers said and did on the right](docs/media/uk-s3.gif)

A live run: seed 3, 400 ticks (100 in-world years), sped up to one frame per year. The rulers were two civs on Haiku 5.5, two on Sonnet 5.5 and one on Opus 5.5. The feed on the right is their messages, offers and notes, in their own words. [MP4 version](docs/media/uk-s3.mp4).

The map is Britain and Ireland. The rulers are never told that and every town name is invented ([ADR 0016](docs/adr/0016-one-map-shaped-like-britain.md)).

## In short

- **Finished, at Phase 4.** Five civs explore, build, research, trade and talk, with a viewer to watch them. My first plan went on to combat, treaties and a chronicler. I cut those and never built them.
- **Three live runs:** seeds 1 to 3, 400 ticks each, 4,500 ruler calls with none failed. All three replay to exactly the same world. At list prices they would have cost $162.98 (Opus $122.70, Sonnet $33.20, Haiku $7.09). They ran on my Claude plan.
- **All three fail my own Phase 4 check.** They reach the last tick and the civs act differently from one another, but the check also wants every civ to order at least three kinds of building. I set that bar before the runs and haven't moved it.

| Seed | Reached the last tick | Divergence (needs 0.05) | Civs with 3 or more kinds of building | Who missed |
|---|---|---|---|---|
| 1 | yes | 0.0791 | 4 of 5 | Frostmark (Opus), 2 kinds |
| 2 | yes | 0.1295 | 4 of 5 | Ironhold (Sonnet), 2 kinds |
| 3 | yes | 0.1354 | 3 of 5 | Frostmark and Verdance (both Sonnet), 2 kinds each |

- **What the four that missed ordered.** Each civ starts with ground for five kinds of building. Three of the four never ordered a third kind. The fourth, Verdance on seed 3, ordered a granary once, before it had the technology.
- **On my first map** 6 of 15 civs reached three kinds, against 11 of 15 here. The map, the refusal messages and the trade rules all changed in between, so I can't say which one did it. That map's [recording](docs/media/p4-mix-s3.mp4) and [numbers](research/model-behaviour-evidence-draft.md) are still here.

## What I would not trust

- **Model against culture.** Within one seed each model plays only one or two cultures. The seeds rotate them, but three runs can't separate a model's habits from a culture's. The [pooled numbers](research/britain-map-evidence-draft.md) are published and I haven't drawn conclusions from them.
- **The refusal messages.** A refused build now says why and which towns have room. Some rulers still ordered the same impossible thing again and again: on seed 3 Saltreach ordered 97 lumber camps and 96 were refused for want of forest.
- **The map's secret.** No prompt names a real place, but a model that explores enough coast might recognise it.
- **Variety between seeds.** The coastline, the homes and the neighbours are the same every time. Only the detail changes.

## Watching and recording

```
pip install -e ".[viewer]"
python -m fogline.viewer --runs runs
```

The viewer serves on http://127.0.0.1:8000, opens the newest run and follows it while it plays. To record a run as this time-lapse (needs Chrome and ffmpeg):

```
pip install -e ".[viewer,record]"
python -m fogline.viewer.timelapse runs/<name> --out docs/media/<name>
```

`docs/rules.md` is the rules as built, `docs/adr/` the decisions and `docs/debug-log.md` what broke and how I found it.

Comments and docs that cite "PLAN section N" mean my design plan. It is a working file, so it is no longer kept in the repo. The last version is [in the Git history](https://github.com/Jatzo/Fogline/blob/5ec510a/PLAN.md).
