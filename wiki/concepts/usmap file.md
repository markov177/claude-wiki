---
type: concept
title: usmap file
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - modding
  - file-format
sources:
  - "[[UE5CEDumper notes]]"
---

# usmap file

A `.usmap` file lists the names and types of a game's classes, structs and enums. Many Unreal 5 games leave these names out of their asset files, so tools such as [[uassettool]] and FModel need a `.usmap` to read them. Each game needs its own, and a new one after an update.

## Making one

Start the game, then run:

```bash
~/coding/claude/legacy/unreal/bin/make-usmap.py "/path/to/game"
```

It loads Dumper-7 into the running game, waits for the file, checks it, and prints its path last. In the test it took 18 seconds. The file ends up in the game's Wine prefix, under `drive_c/Dumper-7/`.

| Exit code | Meaning |
|---|---|
| 4 | Dumper-7 was already loaded, and it only works once per start. Use the file it names, or restart the game. |
| 5 | It took too long. Raise `--timeout`. |

**Without Dumper-7:** if UE4SS is installed, press Ctrl+Numpad6 in the game.

## Dumper-7 or UE4SS?

Either will do. Compared on one game, they agreed on all of the game's C++ types. The differences were in Blueprint types, which depend on what was loaded at that moment.

- UE4SS's file also records which package a type is in. That helps when two types share a name.
- Dumper-7 shortens names that contain `/`.

To compare two files: `usmap-info.py A.usmap B.usmap`. The layout of the format is in [NOTES.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/NOTES.md), under "Making the `.usmap`".
