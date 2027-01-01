---
type: entity
title: Unreal helper scripts
status: mature
created: 2026-11-17
updated: 2026-11-29
tags:
  - unreal
  - modding
  - tool
sources:
  - "[[UE5CEDumper notes]]"
---

# Unreal helper scripts

The scripts made around [[UE5CEDumper]], for any Unreal game. They are in `~/coding/claude/legacy/unreal/bin`, which isn't on PATH.

| Script | What it does | Changes the game? |
|---|---|---|
| `new-game-project.sh` | Makes a Claude Code project for a game | No |
| `check-game.sh` | Checks that a game is set up right, and says what to do about each problem | No |
| `survey-game.py` | Describes an install: engine version, encryption, installed mods, whether it is up to date | No |
| `make-usmap.py` | Makes the game's [[usmap file]] | Loads a DLL into the running game |
| `usmap-info.py` | Checks a `.usmap`, or compares two | No |
| `inject-dll.sh` | Loads any DLL into a running game | Yes |
| `kismet_dump.py` | Prints Blueprint code as readable text. See [[Reading Blueprint logic]]. | No |
| `watch-dll-load.sh` | Shows when a DLL is loaded, and by which process | No |
| `mcp-in-prefix.sh` | Runs the MCP server in the game's Wine | No |
| `mcp_call.py` | Calls the MCP server's tools without Claude | Only if you call a write tool |
| `ue5cedumper-release.sh` | Builds and installs a UE5CEDumper release | No |

## Surveying an install

```bash
~/coding/claude/legacy/unreal/bin/survey-game.py "/path/to/game" --md notes/game-environment.md
```

The game doesn't have to run. It writes a summary, and prints an `ask=` line for each thing you have to decide. If the game's files are encrypted, it tries the keys in `~/modding/unreal/AES/`.

Whether a game is up to date is only a guess when Steam didn't install it. The script then compares file dates with Steam's last update.

## When you write a new one

A script that could help with any game goes in `ue5cedumper/tools/`, with a link in `bin/`. Pass anything specific to one game as an argument.

## Where it is on disk

- Scripts: [ue5cedumper/tools](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/tools)
- Links: [legacy/unreal/bin](file:///home/markov/coding/claude/legacy/unreal/bin)
