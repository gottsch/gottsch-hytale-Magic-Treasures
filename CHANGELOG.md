# Changelog for Magic Treasures for Hytale

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.0] - Unreleased

### Added

- **Evil Eye** (level 3): curses whoever hits you, in melee or with a shot, for 4 seconds: they deal 25% less damage and move 30% slower. Every 12 seconds.
- **Break Free** (level 2): when you're slowed, rooted, frozen or stunned, it frees you and gives a burst of speed and a moment's immunity to slows and freezes. Every 20 seconds. Your own ability wind-ups and potions aren't touched.
- Their spell scrolls are in chests and on monsters with the others.
- **Evil Eye Amulet:** a named Epic iron necklace, a ruby with a slit pupil in a round frame of blackened iron. Its Evil Eye lasts 6 seconds, every 8. Worn, the eye hangs on your chest. Found in deeper chests and on bosses.
- **Broken Shackle:** a named Rare copper bracer, a manacle with its snapped chain hanging from a ring-bolt. Its Break Free comes every 12 seconds and lasts 4. Worn, the chain hangs from your wrist. Found in chests from the middle depths and on bosses.
- **Caged Soul:** a named Rare silver ring, a glowing topaz soul in a silver cage, with Vampiric Kiss. It never refills with time: each hostile you kill feeds it 5 charge. Found in chests from the middle depths and on bosses.
- **Four more named rings**, found in chests and on bosses:
  - Heartwood (Rare): a green band with an emerald in a crown of leaves. Healing and Stoneskin, sharing its charge.
  - Dragon's Claw (Epic): iron claws gripping a large ruby. Greater Fire Strike and Fire Ward, sharing its charge.
  - Rimeshard (Rare): a ring grown all of rime, ice that never melts, with shards standing out of it. Its Greater Frost Strike hits for 28 instead of 16, and it always resists ice a little, but it has only 50 uses and can't be repaired.
  - Runekeeper's Signet (Rare): a flat engraved copper seal with a small diamond. It has no spell of its own but holds three runes and boosts them a quarter more than its metal and gem alone.
- **Four new spells**, with scrolls in chests and on monsters like the others:
  - Sunmend (level 3): heals 5 every 5 seconds while you're hurt and standing in bright light, in the sun or by a strong lamp. Cat Sight's daytime twin.
  - Featherfall (level 2): takes 60% off a fall's damage, every 15 seconds.
  - Haste (level 4): every 5 seconds, takes 2 seconds off your other spells' running cooldowns.
  - Dragonscale (level 5): when fire hurts you, wards you against 70% of fire for 45 seconds and puts out your burning.
- **Three more named pieces**, found in chests and on bosses:
  - Sunstone (Rare ring): a gold sunburst round a large topaz, with Sunmend.
  - Dragonscale Bracer (Epic): a gold cuff covered in red dragon scales round a ruby, with Dragonscale. Worn, it is scaled too.
  - Feather Charm (Rare necklace): a griffon's feather bound in silver wire. Its Featherfall takes 80% off a fall, every 8 seconds.
- The worn-jewelry panel can show spell cooldowns as bars instead of seconds: a thin red bar per spell under its name, full when the spell is cast and emptying as its cooldown runs down. Switch it on the Treasures Case page ("HUD cooldowns"); each player's choice is saved.
- **Spanish (es-ES) translation**, written as neutral Spanish so it reads naturally in Latin America too: everything the Brazilian Portuguese covers, using the game's own Spanish words (Lingote, Mesa de Trabajo, Zafiro, estamina). The output of the operator commands stays in English.
- `/mt case` opens your Treasures Case from anywhere in your inventory, for everyone. Right-clicking the held case doesn't open it while you have a shield in your off hand, as the shield's guard takes the right-click.
- Pause or resume a worn piece's spells and runes with the green and red boxes under its slot in the Treasures Case. A paused piece casts and boosts nothing but keeps refilling, so its charge waits until you need it. Its tooltip and HUD row say it's paused. Its elemental properties still apply.
- A Treasures Case setting for when the HUD shows: always, never, or on change, which shows only the pieces with a spell cooling down or charge refilling.
- A Treasures Case setting to hide your worn jewelry. The pieces still work, they just aren't drawn on you.
- The Treasures Case page has a new look: framed sections for what you wear, what you carry and your settings, and a column on the right showing what your worn jewelry adds up to: every spell and what it does, your runes, and your elemental properties summed across all your pieces, with a note where a total is past its cap. A worn slot shows a chip when its piece is paused or out of charge. Settings are rows of boxes, one per choice, the chosen one lit.
- `/mt hits` also shows each hit you block: the stamina it cost and the drain before and after Guard, and whether each worn Guard stunned the attacker or why not.

### Changed

- Magic Treasures loot in chests is rarer (Mark, Nov 19: both cave chests he opened had a scroll, a cut gem and jewelry). The chance a chest has any, then how many pieces:
  - Tier 1: 10% (was 25%), 1 piece.
  - Tier 2: 18% (was 35%), 1 piece (was 1 or 2).
  - Tier 3: 25% (was 45%), 1 piece (was 1 or 2).
  - Tier 4: 30% (was 60%), 1 or 2 pieces (was 1 to 3).
  - Tier 5: 50% (was 75%), 1 or 2 pieces (was 2 or 3).
  - Barrels, pots and coffins: 4% (was 8%).
  - Monster and boss drops are unchanged. Server owners can still scale chests with `ChestLootChance`.
  - Zone 1 chests give at most tier 2 loot. The game marks some zone 1 chests tier 3 or 4 (`Zone1_Encounters_Tier4`), and they gave Great gold jewelry near spawn.
- The Guardian's Vambrace has a new look: overlapping silver plates flaring to the elbow, ringed with small sapphires there, and a square boss set with a perfect sapphire and a small one at each corner. Worn, it covers most of your forearm, taller than other bracers.
- A worn bracer is hidden while you wear gauntlets or other hand armor, since their cuffs cut through it. It shows again when you take them off; rings stay on your fingers either way.

## [1.2.1] - 2026-12-01

### Fixed

- The Treasures Case couldn't be crafted in adventure mode: it needed a Leather Strap, which nothing in the game makes or drops. It now takes 3 Light Leather and 1 Iron Bar.

### Added

These came with 1.2.0 but were missing from its notes.

- **Guard** (level 3), a new spell that works when you block with a shield or a weapon's guard:
  - While the piece has the charge for a cast, every block costs 30% less stamina.
  - A blocked melee hit stuns the attacker for 1 second, every 8 seconds.
  - Its scroll is in chests and on monsters with the others.
- **Guardian's Vambrace:** a named Legendary silver bracer set with a perfect sapphire.
  - Its Guard cuts a block's stamina by about half and stuns for 1.5 seconds, as often as every 4 seconds.
  - It never runs out or breaks, under a Curse of Vanishing.
  - It shows when worn.
  - Found on bosses and in the deepest chests.

## [1.2.0] - 2026-11-19

### Added

- **Defensive spells**, cast when you're hurt:
  - Stoneskin (level 2): takes 25% off physical and projectile damage for 30 seconds.
  - Thorns (level 3): hands 30% of a melee hit back to the attacker.
  - Barrier (level 5): when a hit leaves you under 35% health, heals you 10 and takes 50% off all physical, projectile and elemental damage for 8 seconds.
- Their spell scrolls are in chests and on monsters with the others.
- **Thornguard:** a named Legendary iron bracer set with a perfect ruby, ringed with thorns. Its Thorns returns 60% of melee hits, as often as once a second, never runs out and never breaks. Worn, it keeps shorter thorns on the outer side of the wrist. Found on bosses and in the deepest chests.
- **Amulet of the Last Stand:** a named Legendary gold necklace, a diamond set on a shield. Its Barrier, when a hit leaves you under 35% health, heals you 30 and takes 50% off all physical, projectile and elemental damage for 8 seconds, every 2 minutes. It never runs out or breaks, under a Curse of Vanishing. Worn, its shield hangs on your chest. Found on bosses and in the deepest chests.
- **Starfall:** a named Epic gold ring, a blue enamel band dotted with gold stars and a sapphire bearing a gold star. It holds two spells, Cat Sight and Storm Strike, sharing its charge. Found on bosses and in the deeper chests.
- **Curse of Weariness:** each cast of the cursed piece takes 2 stamina, never below empty. Thornguard carries it.
- Worn iron pieces show on your character (iron, and iron with a ruby, for now).
- **Server settings**, in `mods/gottsch_MagicTreasures/MagicTreasures.json`, written on the first start: how often chests, monsters and bosses get Magic Treasures loot, how fast worn pieces refill their charge, and spell cooldowns. Each is a multiplier, 1.0 being the mod as shipped.
- **Brazilian Portuguese (pt-BR) translation**: item names and descriptions, tooltips, the imbue, gem cutting and Treasures Case pages, the worn-jewelry panel, messages and command descriptions. The output of the operator commands (`info`, `hits`, `loot`, `give`, `setcutting`) stays in English.

### Changed

- Great rings are engraved: a bevelled band with a vine running around it, and beads along the rims and the gem's setting, at twice the detail of plain rings. Their icons show the new look.
- Tooltips and messages show in each player's own language. A piece made before this update keeps its English tooltip until its charge or state next changes.
- The worn-jewelry panel no longer shortens spell names ("Gr. Healing" is "Greater Healing").
- Charge matters: before, a piece almost never ran dry.
  - A piece refills at its metal's own rate, whatever its size: copper 2 a minute, silver 3, gold 4. A gem adds charge but no longer speeds the refill.
  - Gems add a third of the charge they did (a diamond 30, a ruby 25).
  - Spells that last a while (Speed, Strength, Wards, Weapons, Drain auras, Stoneskin, Barrier, Cat Sight) cost three times as much.
  - In a long fight, healing every cooldown empties most pieces in 1 to 6 minutes, and a piece keeping a buff up runs dry sooner or later.
  - Pieces made before this update keep any extra charge until it's next spent.
- Pieces refill when they aren't worn too, anywhere: take one off to let it fill up. A piece in a chest catches up when it's next picked up.
- `/mt info` starts with the light where you stand, as Cat Sight reads it.

### Fixed

- Emerald descriptions read "A emerald".
- Cat Sight cast itself in broad daylight. It now casts only in the dark, at night or underground (light 7 of 15 or less where your head is); its tooltip says so.
- Gem settings, necklace pendants and the rims of Great rings and bracers flickered where two parts' faces met, most visibly on a held piece in first person.

## [1.1.0] - 2026-11-16

### Changed

- Necklaces hang on a leather cord instead of a metal chain, so the metal pendant stands out. This covers the held necklace, its icon and the worn necklace.
- A piece's element powers show where they come from, and powers of the same kind add into one line, as they do in play: "Poison resistance +21% (silver 14%, emerald 7%)", "Burn on hit 10% (ruby)". Pieces made before this update show their totals without the source.

### Fixed

- Tooltips showed a socketed rune's item id ("Rune_Enrage") instead of its name ("Enrage").
- Rune names with two words ran together ("GroundSlam") in `/mt worn`, the worn-jewelry panel, the imbue page and the rune boost message.
- A resistance from both the metal and the gem showed as two separate lines.

## [1.0.0] - 2026-11-15

First version: magic jewelry, gems and spells. Targets Hytale server 0.7.7.

### Added

- **Jewelry:** rings, necklaces and bracers in copper, silver and gold, plain or Great, with or without a gem (144 pieces). Each piece has its own charge, uses, recharges, repairs, spell level and rune sockets, set by its metal, style and gem.
- **Treasures Case:** holds the jewelry you wear, 2 rings, a necklace and a bracer, from anywhere in your inventory. Hold it and right-click to put pieces on and take them off. Crafted at the Workbench (Tinkering) from 2 Light Leather, 1 Leather Strap and 1 Iron Bar.
- Worn jewelry shows on your character: rings on your fingers, the necklace over your shoulders, the bracer on your wrist.
- A worn-jewelry panel lists each worn piece with its charge and the seconds until each spell is ready.
- **33 spells** in 9 families, imbued from spell scrolls, one per piece:
  - Healing: Lesser Healing, Healing, Greater Healing;
  - Speed, Greater Speed; Quick Strength, Strength, Greater Strength; Cat Sight;
  - Wards: Fire Ward, Venom Ward, Greater Ward;
  - Weapons: Flame, Frost, Storm, Stone and Venom Weapon (25% of each hit added as an element, with a status);
  - Strikes: Fire, Frost, Storm, Stone and Venom Strike, and their Greater versions (a flat elemental hit);
  - Vampiric Kiss, Bite and Embrace (drain what you hit and heal);
  - Lesser Drain, Drain and Greater Drain (an aura draining nearby hostile mobs).
- Spells cast themselves when they are useful: when you're hurt, when you hit, when you take elemental damage, or whenever ready. The metal and gem scale each spell's cost, cooldown, strength, duration and range.
- Tooltips show each spell's real numbers on that piece: the total, its base and what the metal and gem add, then cost, cooldown and duration.
- Worn pieces refill their charge over 8 to 10 minutes, depending on the metal.
- **Gem cutting:** a Gem Cutter's Kit (Workbench, Tools: 2 Iron Bar, 1 Light Leather, 1 Topaz) cuts raw gems into Flawed, Fine, Flawless or Perfect. A gem cutting skill (levels 1 to 10) grows with each cut; harder gems need a higher level, and a cut at the edge of your skill can shatter the gem.
- **Seven gems** (Topaz, Emerald, Ruby, Zephyr, Sapphire, Diamond, Voidstone), each with its own element powers: resistances, statuses on hit, elemental damage added to hits, critical hit chance. A better cut adds more charge and recharges and unlocks more of its powers; a Flawed one may carry a weakness.
- **Working on jewelry:** right-click a spell scroll, cut gem, core rune, crystal or another piece of jewelry and choose a piece to imbue, set, socket, recharge or repair.
- **Runes:** a core rune socketed in a worn piece boosts that rune when you cast it (cost, cooldown, damage).
- **The Vampire Lich's Ring:** a named Legendary ring with Vampiric Embrace that never runs out or breaks, under a Curse of Vanishing. Found on bosses and in the deepest chests.
- **Loot:** jewelry, spell scrolls, cut gems and recipe pages in chests (better the deeper you go), on monsters and on bosses. Jewelry is crafted at the Workbench (Tinkering) from a recipe page and 4 copper, silver or gold bars.
- Commands under `/magictreasures` (alias `/mt`): `worn` and `cutting` for everyone; `give`, `info`, `hits`, `setcutting` and `loot` for operators.

### Notes

- Loot is added next to the game's own, without replacing its loot tables, so it works alongside mods that change them.
- Frost, Storm and Stone Ward are in the mod but kept out of loot: almost nothing in Hytale deals Ice, Lightning or Earth damage yet.
