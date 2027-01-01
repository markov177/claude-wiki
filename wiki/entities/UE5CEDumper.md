---
type: entity
title: UE5CEDumper
status: mature
created: 2026-11-17
updated: 2026-11-29
tags:
  - unreal
  - modding
  - wine
  - mcp
  - tool
sources:
  - "[[UE5CEDumper notes]]"
---

# UE5CEDumper

A tool that reads a running Unreal Engine 4 or 5 game: every object, class, field and function, with live values. Its MCP server gives Claude the same access, so "find where my stamina is stored" becomes something you can ask.

It is a [Windows program by bbfox0703](https://github.com/bbfox0703/UE5CEDumper). The work here was getting it to run on Linux, with games that run under Proton.

> [!success] Status
> Working since 2026-11-17, with games on Unreal 4.27 and 5.6. It doesn't work with games that need the `cpuid_fault_emulation` kernel module.

## Setting up a game

```bash
cd ~/coding/claude/legacy/unreal
bin/new-game-project.sh NAME "/path/to/game" --title "Game Title"     # a Claude Code project for the game
cp share/ue5cedumper/latest/proxy/version.dll "/path/to/game/<Project>/Binaries/Win64/"
bin/check-game.sh "/path/to/game"                                     # is everything in place?
```

1. Start the game through Steam. No launch option is needed.
2. **Then** open Claude Code in the new project. If the game started later, reconnect the server with `/mcp`.
3. Ask for the status. If nothing has been scanned yet, start a scan. That takes seconds.

The project comes with instructions for Claude, including a full setup for a fresh install. What to do next is in [[Finding values in an Unreal game]].

## What Claude can do with it

- **Read:** 40 tools that search classes and fields, inspect objects and scan for values. The game projects allow these without asking.
- **Write:** change memory and call game functions. Claude asks before each one.

## How it was made to work

It has two parts: a DLL inside the game, and a separate program that is either a window or the MCP server. They talk over a Windows named pipe.

| Problem | Solution |
|---|---|
| Every tool answered "Could not list the named pipes". Wine can't list pipes. | A small patch. It asks about one pipe name for each running process instead. |
| The server has to share the game's Wine, or it sees no pipes. | `mcp-in-prefix.sh` runs it with the game's own Proton version and prefix. |
| Injected into the game, the DLL scans first. If the scan gets stuck, there is never a pipe. | Let the game load it, as a stand-in for `version.dll`. The pipe then opens at once. See [[Wine DLL loading]]. |

Only the server is patched. The DLL's code is unchanged.

## Installing a new release

```bash
~/coding/claude/legacy/unreal/bin/ue5cedumper-release.sh          # the newest
~/coding/claude/legacy/unreal/bin/ue5cedumper-release.sh v3743    # a specific one
```

It builds the release from source, applies the patch and runs the self-tests. It installs only if they all pass. This takes about 1.5 minutes. How that works on Linux is in [[Building Windows C++ on Linux]]. Afterwards, copy the new `version.dll` to each game.

## Where it is on disk

- Project: [legacy/unreal/ue5cedumper](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper)
- How it works now: [NOTES.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/NOTES.md)
- How each fix was found: [PROVENANCE.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/PROVENANCE.md)
- Installed builds: [share/ue5cedumper](file:///home/markov/coding/claude/legacy/unreal/share/ue5cedumper)
- Helper scripts: [[Unreal helper scripts]]
