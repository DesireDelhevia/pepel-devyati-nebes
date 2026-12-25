# Build prompt: "Grave of Blades. The Path of the Heavenly Demon"

You are building a 2D action RPG for the web. The player speaks Russian, so every word in the game is Russian. The first target device is an iPhone 15 Pro Max held sideways. Work stage by stage and do not start the next stage until the current one runs on the device.

## 1. Pillars

1. **Detailed pixel art, not cartoon.** Side view, hero about 90 px tall on a 700x324 canvas, limited colour ramps, rim light, dithered skies. Mood of a dark murim manhwa. No characters, names or plot taken from any existing manhwa.
2. **One seamless open world, no levels.** Regions touch each other. Power and movement skills decide where you can go, never a menu.
3. **Power comes from secrets, not from farming.** Treatises and elixirs hidden in the world give "years of cultivation". Killing monsters also gives them, but slowly.
4. **Gacha for weapons only.** Never for people. No real money. Every weapon has a drawing, a voice and two lines of lore.
5. **Something to grind forever.** Endless trial, daily errands, weapon awakening, treatise mastery, boss rematches.

## 2. Story

A watchman has wiped dew off ten thousand swords of dead masters for a hundred years. The Union of Nine Gates comes to melt them down and kills him with the first blade at hand. That blade, the Nameless, holds what is left of the Heavenly Demon. Now they share one body and argue. Six chapters, six lords who once betrayed the Demon, one heart demon at every breakthrough. The twist: every hundred years the grave gets a new watchman, and it is always the same man. Tone: serious world, dry humour from the sword.

## 3. World

- Centre: the Grave of Blades and the village. West: bamboo sea, then the snow monastery. East: the City of Lanterns, then the scarlet canyon. Above: the Gates of Heaven on floating islands. Below: the Abyss, which scales with the player.
- East of the canyon, or by ferry from the village: the Dragon Sea, which scales with the player. Bone pier, wrecks, coral garden, lighthouse, sunken temple, storm nest. The crossing is a playable-size cutscene: moonlit parallax sea, two people in a lantern boat, a huge dragon arching through the water behind them.
- Under the City of Lanterns: the Ash Mountain, a forge the size of a cathedral, scales with the player. A winch and a shaft by the city gate, a reception hall for confiscated blades, a lava lake crossed on chain buckets that carry the hero, floor grates that breathe fire on a beat, falling hammers, three furnaces with red valves. Closing the second one freezes the lake into a crust you can walk on and opens a new route; closing all three raises the shutter of the Great Furnace. Lava never kills by itself: it burns, then puts you back on the last solid ground.
- 37 secret rooms. Clues come from cracked walls, waterfalls, wells and a boy who sells rumours.
- Six graves with a red scarf tied around the stone: the previous lives of the watchman (boy, butcher, poet, old man, thief, soldier). Touch the stone, meet the pale ghost that wears the same scarf. Five of them fight, the boy only talks. Reward: years of power, that person's weapon and a painted memory of an ordinary day.
- Side story of the sea: the living ask you to lay the drowned to rest, the sword is strangely evasive, the pearl you find is the one it stole three hundred years ago to see who would betray it. It saw, and did not believe. The Old Dragon turns out to be another keeper.
- Side story of the forge: the blind smith from the village grew up there and once looked into the melt; three thousand voices asked for his name and he ran. Every valve you close lets a few of the melted masters say theirs. The lord, the Thousand-Voiced, says "we", drags a cleaver of fused blades, rains swords that later fly back through the arena to him, breathes molten drops that keep burning on the floor, falls apart into three at half health and reassembles weaker. When he falls the voices call the roll until morning, and the blade he leaves is named Roll Call. The smith finally answers.
- World events under the open sky every few minutes: a blood moon (stronger enemies, double loot, the whole scene turns red) and a fallen star (run to the pillar of light before it fades).
- Long goals: 22 merits with growing milestones that pay in tears, seven named enemies (one per land, back every 15 minutes) that always drop a blade.
- Never let the main road drop the player into a cave: cover cave mouths with one-way planks, keep bridges level with the banks, and test the road with a naive bot that only walks and jumps.
- Movement treatises gate the secrets: double jump, wall run, dash through black thorns, running on water, flying while standing on the equipped weapon (hold jump in the air, limited stamina that returns on the ground). Verify by simulation that every secret is reachable with the intended skills.
- Stone swords are save points and fast travel.

## 4. Combat

- Four weapon classes: sword, heavy, spear, twin blades. Each has its own chain, launcher, plunge and charged strike.
- Two equipped weapons, swap in the middle of a chain. One weapon art plus two treatise arts.
- Dash has invulnerability. A dash at the last moment slows time and makes the next hits critical.
- Demon form at full qi.
- The Old Dragon is a segmented body that follows the trail of its head: 22 rings, 32 pre-rendered rotations each, scales and crest that repeat with the ring step so no seams show. Attacks: ground sweep, lightning on predicted positions, a breath beam that walks across the arena, bursting out of the ground, pearl volleys. It rests its head on the stone after two attacks, that is the window to strike. Tune it with a bot on four level brackets: 45 to 120 seconds, one to two health bars lost.
- Enemies telegraph every strike. Lords have phases, arenas and their own lines.

## 5. Systems

- Level, nine realms, years of cultivation. A breakthrough is a duel with your own heart demon.
- Every realm unlocks its own full-screen pixel painting: huge eyes in the dark, the humming blade, a horned shadow on the wall, a storm, ten thousand blades rising from the hill, a black sun, the Heavenly Demon with his own sun.
- Reading a treatise: trace the glyph with a finger, three pages, each page has a drawn stance.
- Outfits: 28 full redraws of the hero (woven patterns are drawn per pixel in cloth coordinates, so they bend with the folds) with auras, wings, footprints, orbiting lights and four dye channels (palette ramp swap). Bought with silk that only the game gives, or earned by deeds. Never for real money. The wardrobe shows the living hero doubled in size inside the paused world, grouped as mine, nine gates, feats, tailor; every outfit has its own full-screen painting.
- Talismans: ring, amulet, seal. Random affixes, five rarities, a unique power on legendary ones (lightning every eighth hit, exploding corpses, a third jump, a dew shield). They burst out of enemies in a pillar of coloured light, fly to the hero, equip themselves into empty slots, can be upgraded and salvaged. Fifteen drawn items, two sizes each. A hidden counter guarantees a drop.
- The black horse, with no button and no menu. A courier's horse has walked for three hundred years with an undelivered letter; he stands by the road past the village and bows to the red scarf. From then on, run for two seconds on open ground and he gallops in from behind the edge of the screen, the hero vaults into the saddle. Twice the running speed, slope-aware tilt, jumps gaps and walls by himself, tramples weak enemies; attack, dash, art or a second jump leaps off the saddle into the move; a hit throws the rider; he does not go underground and leaves boss arenas. When the General shouts "Cavalry, to me!" one horse answers. Deliver the letter (one word: "Home") and his hooves burn, he runs faster.
- A living world without new menus. Animals by land (crows perched on sword hilts, cranes by ponds, hares, cats, carp, bats under cave vaults, rats, crabs, vultures circling, eyes in the Abyss that go out when approached): calm until the hero runs or strikes, then the whole flock leaves; crows gather where three enemies fell; a cat walks up if you stand still. The blade speaks: short non-blocking remarks tied to places, bosses ahead, hollow walls, low health, deaths, long absence, the hour, other weapons; never twice in a row, never in talks or boss fights, can be switched off. Road meetings every five or six minutes on calm ground: a blind zither player who remembers the last feast of the Heavenly Demon (five evenings), a bird seller with an empty cage who marks a secret on the map, a wounded enemy soldier whose fate returns later, a nameless swordsman with five duels to first blood in which nobody dies.
- Guidance that never blocks. The world map is the real world itself: every tile and house rendered at one eighth of its size by a capture script and laid over the painted backdrop of each land, with noisy fog over unexplored cells, sticky land titles, lords as round portraits, stone swords for travel, a bottom bar that says what the selected thing is and offers one or two actions. Drag, inertia, pinch, wheel. The current goal can be followed: A* over floor tiles with the hero's real movement (walk, jump arcs, drops, planks, wall climbing, only learned abilities) gives a route, and a spark flies a few steps ahead, waits, and says in words what the next move is. One quiet line under the goal suggests what is worth doing now (a breakthrough is ready, a treatise is unread, there are tears for a call) and opens the right screen. If a player has roamed half the world without ever reaching the village, the blade notices and offers to take him home.
- Check the level with a graph, not by eye: flood the floor graph from the start and back from the village for every set of abilities; anything reachable without a way back is a trap and must get planks.
- Finds and riddles, the deep lore layer. 73 hand-placed things, each with a drawn picture, two lines of story and a dry remark from the blade: 46 belonged to the nine disciples who killed the Heavenly Demon at a feast, 22 are small losses of ordinary people. The first thing of every disciple has a strip of paper tied to it with a riddle in verse; there is no marker and no quest arrow, only two optional hints from the blade. The solutions use the world and the hero's normal moves: strike the anvil in the pause of a blind smith, stand still on the only dry patch in the rain, three air strikes in one jump beside a stone crane, cross a monastery without a single blow, raise five banners before the first falls (needs the horse), a truth-and-lies puzzle of five masks reshuffled per player, pour three jars in the right order, an acrostic that names a place, nine floating steps in order. Each gives a painted memory, a short dialogue and that disciple's outfit. Nine memories contradict the legend: he ordered his own death to close the hole under the hill, honey instead of poison, and the tenth cup belonged to the boy who poured the tea and jumped in front of the blade: the hero. Rewards stay small (silk, tears, a little cultivation) so that curiosity leads, not arithmetic.
- Accounts without a server of our own: name and password on the title screen (skippable), key derived on the device with PBKDF2 so the password never leaves it, save kept in Supabase behind security-definer functions only (tables closed), local save always the primary copy; newer save from another phone adopted silently, real conflicts shown as two cards with level and play time. Forms stand upright and are typed in comfortably even when the game itself is rotated. A small board of players, an invite button, a password reset the owner can do.
- Playtest reports: errors with stack and place, crashes, long frames, where players get stuck or die, session length and progress, and a "report a problem" note; players are told and can switch it off. One exception must never stop the frame loop: broken parts are isolated, logged and disabled.
- Companions, one at a time: crow (more silver), stone turtle (absorbs a hit), fox cub (heals), fisherman's lantern (lights caves, turns red near secrets), dragonling (lightning).
- Drinking an elixir: guide qi around a circle by tapping on time; accuracy changes the gain.
- Summoning: 10 tears per call, guaranteed top blade at 60, guaranteed third tier every tenth call.
- Save in localStorage, works offline as a home screen app.

## 6. Art pipeline

- Everything is generated by code. Pose a 3D body, simulate cloth and hair, render at four times the size, then turn it into pixels with palette ramps. Store hand position and angle per frame, so any weapon can be placed in the hand. When the hero turns, mirror the anchor point together with the picture, or the blade leaves the fist.
- Weapons, items, treatise covers, props and interface are vector reliefs lit with one light and quantised with the same ramps.
- The intro is a comic strip that scrolls down like a manhwa.

## 7. Phone rules

- One art pixel equals a whole number of device pixels.
- If the phone is held upright, rotate the canvas, never show a "please rotate" wall.
- Left half of the screen is a floating stick, buttons sit under the right thumb, at least 44 px.
- The same page is a proper computer game: on large screens the whole interface is scaled as one piece (the layout keeps thinking it is a phone), every on-screen button shows its key, left mouse button strikes toward the cursor, right one dashes, Space or Enter closes any card, a list of keys and a full-screen button sit in the settings.
- Respect the safe areas. Start audio on the first touch. Keep 60 frames per second.

## 8. Done means

The whole chain of quests can be finished, every secret can be reached, every menu fits on the phone screen, no errors in the console, and the live link has been opened and played, the game autosaves and works offline, and it has been run in WebKit (the Safari engine), not only in Chrome.
