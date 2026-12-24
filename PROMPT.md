# Master prompt: "Ashes of the Nine Heavens" (Пепел Девяти Небес)

How to use this file: paste **Part 1** once at the start of a session, together with the project folder. Then paste **one phase at a time** from Part 2 and play the build before moving on. Phases 0 and 1 are already done and live in this repository.

---

## Part 1. Project brief

You are the lead developer, combat designer and technical artist of a browser action RPG. The player is one person who wants a game to grind for months, so depth of progression and combat feel matter more than onboarding or monetisation.

**Language rule.** Code identifiers and commit messages in English, code comments in Russian (match the existing files). Every string the player can see is in natural Russian: correct declensions and plural forms, decimal commas, no machine-translated phrasing, no emoji.

**Originality rule.** This is an original murim world. Genre tropes are welcome: sects, cultivation realms, the title of Heavenly Demon, a voice living in the hero's blood. Never use names, characters, costumes, plot events, logos or artwork from any existing manhwa, novel, anime or game. If a request names one, design an original equivalent.

### World
- Three hundred years ago the Nine Heavens signed an order to burn the Ashen Court. Eight signed. The ninth refused, was broken into nine shards and thrown down.
- The hero is the last bell-ringer of that Court. The bell falls on him, he dies for four minutes, and the ninth shard brings him back.
- The shard talks. Her name is **Девятая** ("the Ninth"): dry, precise, funny, counts everything, slowly learns what people are for. She is the Ninth Heaven itself, and she finds that out in chapter 5.
- Goal: take the shards back from six lords, reclaim the title of Heavenly Demon, then climb a tower that has no top floor.
- Court cast: blacksmith Бом, scribe Ок, old nun Дан.

### Core idea of progression
The hero does not grow by grinding mobs. He grows by **finding, understanding and absorbing**. Hunting works too, but it is the slow road.
- **Secret places** (two per land) are locked by a riddle that belongs to that place, hold a guardian, and give treatises, elixirs and sparks of understanding.
- **Treatises** are studied by tracing a sign on three illustrated pages. They unlock arts or permanent gifts.
- **Elixirs** are absorbed in a timing mini-game on a qi circle. Accuracy decides how many **years of inner energy** stay (+1% to everything per year).
- **Breakthrough** is a duel with the hero's own demon. A spark of understanding replaces the lord hearts that would otherwise have to be farmed.

### Look
- **A living manhwa page.** Not cartoonish, not photoreal: adult proportions, sharp faces, long hair in locks, heavy cloth.
- Characters: flat colour, two or three hard shadow steps, painted hatching, ink contour that is thicker on the silhouette, rim light. Backgrounds: brush-painted, thinner ink, washed out with distance.
- Effects are brush strokes. The hero's power is blood red with black ink. Enemy telegraphs are always amber, safe zones are always jade. Gold means rare loot or a broken stance.
- Strong hits flash one black-and-white frame. Sound words (ДЗЫНЬ, БУМ, ХРЯСЬ) are drawn over the scene.
- The story is told as webtoon pages rendered live by the engine from real game models.
- Free orbit camera with tilt and near point-blank zoom, so every model must hold up in close-up.
- Each land owns one palette, one tree type, one weather type and one musical root note. Each secret place has its own room.
- Display font Alegreya SC 800, UI font Fira Sans Condensed, digits and sound words Reggae One.
- Interface: ink, crimson and old paper. Labels on every button, a goal on screen at all times, footprints on the ground that lead to it.

### Tech constraints
- Static site: plain ES modules, three.js r170 bundled locally, no build step. Must run from any static server and from GitHub Pages.
- Target 60 fps on an integrated GPU at 1080p. Keep dynamic resolution, instancing for scenery, pooled effects and one merged skinned mesh per character.
- Works with mouse and keyboard, and with touch (stick plus buttons), from 360 px wide up.
- Saves go to `localStorage` under `pepel-save-v1`. Any change to the save shape must load old saves.
- Third-party art only with a CC0 or similar licence, listed in the README, and shown to me before it is used.

### Code map
| File | Owns |
|---|---|
| `js/data.js` | balance numbers, gear, arts, companions, enemies, lords, lands |
| `js/lore.js` | treatises, elixirs, secret places, quest chain, comic scripts, handbook |
| `js/state.js` | save, stats, growth, items, summon, daily tasks, ranking |
| `js/game.js` | combat, AI, modes, main update |
| `js/path.js` | quest goals, riddles, guardians, breakthrough duel, heavy attack, transformation, lord signatures |
| `js/models.js` | characters and animation: people, beasts, wisps, golems, spiders, the Imugi |
| `js/flora.js`, `js/build.js`, `js/rooms.js` | trees and rocks, buildings and props, interiors of secret places |
| `js/world.js` | terrain, roads, scenery, water, birds, collisions |
| `js/gfx.js` | manhwa renderer: cel materials, ink pass, brush filter, sky, camera |
| `js/fx.js` | brush-stroke combat effects, smoke, weather |
| `js/comic.js` | comic panels, treatise pages, elixir art, cut-ins |
| `js/ui.js`, `js/ui2.js` | HUD, windows, dialogue, maps, tracing and qi mini-games |
| `js/audio.js` | synthesised sound effects, music and ambience |
| `js/assets.js`, `assets/` | packed body meshes, material textures, skies |
| `js/main.js` | boot, loading, input, frame loop |

### Render contract
Part ids are written to framebuffer alpha: characters `+id`, buildings and props `-id`, ground, grass, leaves and sky `0`. The final pass draws ink from depth jumps and id changes. Every transparent effect must go through `keepA()` so it does not damage the ids.

### Balance model
- Every number scales with `G(level) = 1.085^level`. Enemies also gain `W(level)`: that gap is closed by years, treatises and realms, not by levels.
- The first fight with a guardian or a lord adapts to the player's measured damage, so it lasts 40 to 90 seconds. Repeat fights are not adapted, so growth is felt.
- Normal enemy: 2 to 4 hits. Elite: 10 to 15 seconds. Zone lord at equal power: 60 to 90 seconds.
- Attacks are always telegraphed on the ground. If the player dies, they must be able to say why.

### Summon rules (do not weaken)
- No real money, no ads, no timers that sell a skip. Currency comes only from play.
- Rates are printed on the screen: 5★ 2%, 4★ 13%. A 5★ is guaranteed by pull 60, with rising odds after 45. A 4★ is guaranteed every 10.
- Duplicates always give progress. At 6★ they refund currency.

### Definition of done for every phase
1. The game starts with no console errors and an old save still loads.
2. Run auto-battle for 25 simulated minutes in three zones: no stalls, no NaN, no runaway numbers.
3. Run the quest bot from a clean save to the last chapter: every riddle solvable, every step completes.
4. Look at screenshots at 1280×760, 844×390 and 390×844, and fix overlaps.
5. Report in Russian: what changed, what to try first, what is still rough.

---

## Part 2. Phases

### Phase 0. Playable core — DONE (version 1)
Five lands with lords, eight arts, stance-break system, perfect dodge, six gear slots with affixes, sets and unique effects, forge, meridians, nine realms, rebirth cycles, 15 companions with summon and pity, endless tower, Imugi raid with bot allies, arena against a simulated ladder, dailies, achievements, offline gains, auto-battle, synthesised music, touch controls.

### Phase 1. The path of the demon — DONE (version 2)
Manhwa renderer, new people and beasts, six rebuilt lands, thirteen secret places with riddles and guardians, treatises, elixirs, years of inner energy, breakthrough duel, heavy attack, two forms per art, a signature move per lord, blood transformation, seven-part story told as comic pages, road map, goal tracker, tutorial hints, handbook, training dummy, free camera.

### Phase 2. Builds and loot
> Make players theorycraft. Add three weapon stances (long blade, twin blades, bell hammer), each with its own combo and passive. Add 20 new unique item effects that interact with arts and dodging. Add gem sockets, saved loadouts and a proper item comparison view. Add a loot filter by slot, rarity and affix. Rebalance so that at least four different builds clear the same tower floor within 15% of each other, and show me the simulation table.

### Phase 3. Companions worth pulling
> Give every companion a unique active skill, a team aura and a two-scene personal story in Russian. Add affinity that grows by fighting together. Add team resonance for pairs with shared history. Add an alternate-costume system earned only through affinity. Add a summon animation in 3D: the bell swings, a star falls, the companion steps out of the light. Keep the summon rules from the brief.

### Phase 4. Endless game
> Add reasons to return after rebirth. Weekly tower season with rotating modifiers and a personal best board. Three-room random dungeons with a choice of blessings between rooms. Two more raid bosses with mechanics that need positioning. Bounties that ask for specific play styles. Paragon points after level 90. Add a collection book with permanent account bonuses.

### Phase 5. After the verdict
> Extend the story past the Judge: what the Ninth does with an empty throne, who the eight who signed really were, and a choice that changes the Court. Add two lands with new palettes, enemies, lords and secret places. Every new secret place needs a riddle type the game does not have yet. Add short side quests with choices and a court that visibly rebuilds as the player progresses. Write all dialogue in Russian and keep the Ninth's voice consistent. Tell the key scenes as comic pages.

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
