---
type: entity
title: pbzsav
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - modding
  - save-files
  - tool
sources:
  - "[[pbzsav repo]]"
---

# pbzsav

A command-line tool that turns a Phantom Blade Zero save (`PBZSaveGame.sav`) into JSON you can edit, and back into a save. The repo also holds a key finder and a general version of the tool, [[ue-encrypted-save-json]].

> [!success] Status
> Working. Tested on a real save in November 2026.

## Using it

The key is required each time. The key finder reads it from your own copy of the game:

```bash
cd ~/coding/claude/legacy/unreal/pbzsav
KEY=$(python3 -I tools/find_key.py --key-only path/to/PBZ.exe path/to/PBZSaveGame.sav)

pbzsav to-json   PBZSaveGame.sav save.json --key "$KEY"
pbzsav from-json save.json new.sav --key "$KEY"
```

Back up the save first, and write to a new file. `from-json` overwrites whatever output file you name.

`pbzsav info PBZSaveGame.sav --key "$KEY"` lists the slots, and is a quick way to check a key.

The key itself is on [[Phantom Blade Zero save format#The key]].

## pbzsav or the general tool?

| | pbzsav | [[ue-encrypted-save-json]] |
|---|---|---|
| Games | Phantom Blade Zero only | Any that fit a profile |
| Key | `--key` only | `--key`, `--key-file` or `SAVEJSON_KEY` |
| Adding a slot | Allowed; stored with Oodle compression | Refused |
| Checks its own output | No | Yes, and writes nothing if a slot differs |

For editing existing slots, the general tool is the safer choice. That is Claude's reading of the two programs; the notes don't say it.

## What it needs

- The Python package `cryptography`.
- An Oodle library, version 2.9 or newer. Two are installed on this PC. On another one, get it from [OodleUE](https://github.com/WorkingRobot/OodleUE/releases) and set `OODLE_LIB`.

## After a game update

Run `find_key.py` again. If it fails, its message says which part of the method stopped working. [[Phantom Blade Zero save format#The key]] explains the method.

## Where it is on disk

- Project: [legacy/unreal/pbzsav](file:///home/markov/coding/claude/legacy/unreal/pbzsav)
- How the format was worked out: [PROVENANCE.md](file:///home/markov/coding/claude/legacy/unreal/pbzsav/PROVENANCE.md).
- Command: `~/coding/claude/bin/pbzsav`, a copy of `pbzsav.py`
