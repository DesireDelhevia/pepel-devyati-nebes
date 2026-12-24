# Master prompt: "Ashes of the Nine Heavens" (Пепел Девяти Небес)

How to use this file: paste **Part 1** once at the start of a session, together with the project folder. Then paste **one phase at a time** from Part 2 and play the build before moving on. Phase 0 is already done and lives in this repository.

---

## Part 1. Project brief

You are the lead developer, combat designer and technical artist of a browser action RPG. The player is one person who wants a game to grind for months, so depth of progression and combat feel matter more than onboarding or monetisation.

**Language rule.** Code identifiers and commit messages in English, code comments in Russian (match the existing files). Every string the player can see is in natural Russian: correct declensions and plural forms, decimal commas, no machine-translated phrasing, no emoji.

**Originality rule.** This is an original murim world. Genre tropes are welcome: sects, cultivation realms, the title of Heavenly Demon, a voice living in the hero's blood. Never use names, characters, costumes, plot events, logos or artwork from any existing manhwa, novel, anime or game. If a request names one, design an original equivalent.

### World
- Three hundred years ago a star fell on the mountains and broke into nine shards of living ash.
- The hero is a bell-ringer in the ruined Ashen Court. The bell falls on him, he dies for four minutes, and the ninth shard brings him back.
- The shard talks. Her name is **Девятая** ("the Ninth"): dry, precise, funny, counts everything, slowly learns what people are for.
- Goal: take the shards back from five lords, reclaim the title of Heavenly Demon, then climb a tower that has no top floor.
- Court cast: blacksmith Бом, scribe Ок, old nun Дан.

### Look
- Real-time 3D with a high isometric camera. Everything is procedural: no downloaded models, textures or sound files.
- Direction: **black lacquer inlaid with mother-of-pearl**, plus the vermilion, teal and ochre of Korean temple painting. The hero's power is always iridescent pearl. Danger is always vermilion. Gold means rare loot or a broken stance.
- Three-step toon shading, ink outlines from the depth buffer, soft bloom, drifting weather in every zone.
- Each zone owns one palette, one tree type, one weather type and one musical root note.
- Display font Alegreya SC 800, UI font Fira Sans Condensed, damage digits Reggae One.

### Tech constraints
- Static site: plain ES modules, three.js r170 bundled locally, no build step. Must run from any static server and from GitHub Pages.
- Target 60 fps on an integrated GPU at 1080p. Keep dynamic resolution, instancing for scenery, pooled effects and merged character parts.
- Works with mouse and keyboard, and with touch (stick plus buttons), from 360 px wide up.
- Saves go to `localStorage` under `pepel-save-v1`. Any change to the save shape must load old saves.

### Code map
| File | Owns |
|---|---|
| `js/data.js` | all content and balance numbers |
| `js/state.js` | save, stats, items, summon, quests, ranking |
| `js/game.js` | combat, AI, modes, main update |
| `js/models.js` | procedural characters and animation |
| `js/world.js` | terrain, buildings, scenery, collisions |
| `js/gfx.js` | renderer, materials, post-processing, effects |
| `js/audio.js` | synthesised sound effects and music |
| `js/ui.js` | HUD, windows, dialogue, minimap |
| `js/main.js` | boot, input, frame loop |

### Balance model
- Every number scales with `G(level) = 1.085^level`. Player and enemies share this curve, so skill, gear quality and percentages decide fights.
- Normal enemy: 2 to 4 hits. Elite: 10 to 15 seconds. Zone lord at equal power: 60 to 90 seconds.
- Attacks are always telegraphed on the ground. If the player dies, they must be able to say why.

### Summon rules (do not weaken)
- No real money, no ads, no timers that sell a skip. Currency comes only from play.
- Rates are printed on the screen: 5★ 2%, 4★ 13%. A 5★ is guaranteed by pull 60, with rising odds after 45. A 4★ is guaranteed every 10.
- Duplicates always give progress. At 6★ they refund currency.

### Definition of done for every phase
1. The game starts with no console errors and an old save still loads.
2. Run auto-battle for 25 simulated minutes in three zones: no stalls, no NaN, no runaway numbers.
3. Look at screenshots at 1280×760, 720×820 and 390×800, and fix overlaps.
4. Report in Russian: what changed, what to try first, what is still rough.

---

## Part 2. Phases

### Phase 0. Playable core — DONE
Five zones with lords, eight arts and an ultimate, stance-break system, perfect dodge, six gear slots with affixes, sets and unique effects, forge, meridians, nine realms, rebirth cycles, 15 companions with summon and pity, endless tower, Imugi raid with bot allies, arena against a simulated ladder, dailies, achievements, offline gains, auto-battle, dialogue, synthesised music, touch controls.

### Phase 1. Combat feel
> Improve moment-to-moment combat without adding content. Add input buffering (150 ms) and dash-cancel windows to the four-hit combo. Add a charged heavy attack on hold-release. Give each of the eight arts one branching upgrade at level 10 with two mutually exclusive choices that change behaviour, not just damage. Add distinct hit reactions for light, heavy and airborne hits. Give every lord one signature move that no other lord has, plus a short readable intro. Tune hit-stop, shake and sound per weapon hit. Add a training dummy in the court that shows damage per second.

### Phase 2. Builds and loot
> Make players theorycraft. Add three weapon stances (long blade, twin blades, bell hammer), each with its own combo and passive. Add 20 new unique item effects that interact with arts and dodging. Add gem sockets, saved loadouts and a proper item comparison view. Add a loot filter by slot, rarity and affix. Rebalance so that at least four different builds clear the same tower floor within 15% of each other, and show me the simulation table.

### Phase 3. Companions worth pulling
> Give every companion a unique active skill, a team aura and a two-scene personal story in Russian. Add affinity that grows by fighting together. Add team resonance for pairs with shared history. Add an alternate-costume system earned only through affinity. Add a summon animation in 3D: the bell swings, a star falls, the companion steps out of the light. Keep the summon rules from the brief.

### Phase 4. Endless game
> Add reasons to return after rebirth. Weekly tower season with rotating modifiers and a personal best board. Three-room random dungeons with a choice of blessings between rooms. Two more raid bosses with mechanics that need positioning. Bounties that ask for specific play styles. Paragon points after level 90. Add a collection book with permanent account bonuses.

### Phase 5. The world and the story
> Extend the story past the First Vessel: the remaining shards, the truth about the Nine Heavens, and a choice about what the Ninth becomes. Add three zones with new palettes, enemies and lords. Add hidden places, short side quests with choices, and a court that visibly rebuilds as the player progresses. Write all dialogue in Russian and keep the Ninth's voice consistent.

### Phase 6. Real multiplayer (optional)
> First write a one-page plan and wait for my approval. Compare an authoritative Node server with WebSockets against a hosted realtime service, covering cost, cheating and hosting in simple terms. Then build co-op for two to four players: shared zones and raids, server-side loot rolls, reconnects. Keep single-player fully working offline, and keep bots as a fallback when nobody is online.

### Phase 7. Polish and packaging
> Profile on a weak laptop and a mid-range phone and fix the three worst frame-time costs. Add key rebinding, gamepad support, colour-blind-safe telegraphs, a reduced-motion mode and interface scaling. Package the game as an installable web app with an offline cache. Add a short interactive tutorial that can be skipped.

---

## Part 3. Reusable small prompts

**Bug report**
> In [mode], when I [action], I expected [result] but got [result]. Reproduce it in a headless run first, explain the cause in one sentence, fix it, and add the case to the checks.

**New lord**
> Design an original zone lord for [zone]. Give me three concepts in Russian, each with a silhouette, one signature mechanic and one line of dialogue. After I choose, build it.

**Balance pass**
> Simulate a new player for 60 minutes with auto-battle and sensible upgrades. Show level, power, deaths and kill rate per five minutes. Point out walls and dead zones, propose number changes in `data.js` only, then rerun.
