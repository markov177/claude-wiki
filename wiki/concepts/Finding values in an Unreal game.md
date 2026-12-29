---
type: concept
title: Finding values in an Unreal game
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - modding
  - how-to
sources:
  - "[[UE5CEDumper notes]]"
---

# Finding values in an Unreal game

How to find where a game keeps health, money, level and the like, using [[UE5CEDumper]], and how to change them. It is written for a game on Unreal 4 or 5, loaded into a save.

## Addresses change, names don't

An address such as `0x13317510` is useless after a restart, and often after loading a level. Write down the class and field name, and how you got there. Offsets can change when the game is updated.

## Finding a value

1. **Start at the player.** Find the live `PlayerController`, then the character, its components and the player state. Level and money are often in the player state or a save object, not on the character.
2. **Read what you found** before searching for more. That often covers most of it.
3. **Search with narrow words.** `StackCount` or `PlayerLevel` work. `Level` or `Item` match hundreds of engine fields.
4. **Compare with the screen.** A matching name isn't proof until the number matches too.
5. **If names don't help, scan for the number,** change it in the game, and scan again.

## Common patterns

- **Gameplay Ability System:** each stat has a `BaseValue` and a `CurrentValue`, in an "attribute set".
- **Inventory:** a list of items with a count, or a map from item to count.
- **Shown but not stored:** a level may be worked out from experience. Scan for the number next to it, such as the 2000 in "XP 1234/2000". The object holding that leads to the rest.
- **Several hits:** usually the live value, a copy for the save and a copy for the screen. Only the live one changes the game.
- **Rounding:** 465.0001 may be shown as 466.

## Changing a value

- Prefer one of the game's own functions, such as `AddExperience`. The level-up, screen and save then follow. Read the value again afterwards, because a function that reports success may have done nothing.
- For a stat that drains, such as health or mana, write both `BaseValue` and `CurrentValue`.
- Find the object again before every change.

For changes while you play, a separate Claude session works best. It uses the notes as its map, and keeps the long tool replies out of the main session.

## Making it permanent

- **Cheat Engine table:** build it from `read_path_from_root`, which follows named fields and survives a restart. Don't use `read_ce_pointer`; its chain lasts for one session only.
- **UE4SS mod:** use class and field names, and check `obj:IsValid()` first. Under Proton, UE4SS needs the launch option `WINEDLLOVERRIDES="dwmapi=n,b" %command%`; [[Wine DLL loading]] explains why.

If no field holds the answer, such as a time limit or a condition, look in the Blueprint: [[Reading Blueprint logic]].

The full instructions, as Claude gets them, are in [game-workflow.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/templates/game-workflow.md). Changing that file changes them for every game project.
