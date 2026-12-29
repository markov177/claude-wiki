---
type: entity
title: God of War PC port
status: developing
created: 2026-12-29
updated: 2026-12-29
tags:
  - reverse-engineering
  - recompilation
  - ps2
  - rust
sources:
  - "[[Recompilation notes]]"
---

# God of War PC port

The PS2 game *God of War*, running as a native PC program. It is made by static recompilation: the game's machine code is translated to C++, which is then compiled for the PC.

The port is someone else's project, [danielalves96/gow-pc-port](https://github.com/danielalves96/gow-pc-port). This page covers what was done with it here.

> [!success] Status
> Built and installed on 2026-12-12, then paused.

## Starting it

The game is on the external drive `Euler`. Start it from its own folder:

```bash
cd /run/media/markov/Euler/game_installs/gow-recomp
./run_gow.sh
```

`gow-launcher` in the same folder is the graphical launcher.

## What was done

- **Fixed the Linux build.** `gs_stage.cpp` didn't compile. Upstream had the same fix waiting in pull request 47, still open on 2026-12-12.
- **Built and installed** the game and the launcher.
- **Kept four tools** from the build, and removed the rest of the build output.

The local copy has 7 commits that aren't upstream. Most of them only concern our own notes.

## The tools

Run them as `proj run gow-pc-port TOOL`.

| Tool | What it does |
|---|---|
| `ps2_recomp` | Translates a PS2 program to C++. Takes one `config.toml`; it has no help text. |
| `ps2-tools` | Unpacks disc images, applies patches, checks memory cards |
| `ps2-parity` | Compares two sets of generated code byte for byte |
| `ps2-dev` | Checks settings and tests, and looks into graphics captures |

They live in the build folder, so `cargo clean` deletes them until the next build.

## Rebuilding

- **Game:** `./install.sh --destination DIR`. If `DIR/game/` already holds the unpacked disc, the ISO isn't needed.
- **Launcher:** in `gow-launcher/`, run `npm ci`, then `npx tauri build --no-bundle`. Plain `cargo build` fails on a clean checkout, because only the `tauri` command creates a folder it needs.

## Planned: checking the recompiler

`ps2_recomp` is a Rust rewrite of [PS2Recomp](https://github.com/ran-j/PS2Recomp), which is written in C++. Its authors say that the two produce identical code. A separate project, `ps2recomp-parity`, will check that. It was planned on 2026-12-12 and hasn't been started. The reference results in the repo were recorded on Windows only.

The first steps in the plan:

1. Run the Rust tool on Linux and compare with the Windows reference. This needs no C++ build.
2. Find out which PS2Recomp version the reference came from. Nothing in the repo says.
3. Build that version and compare the two directly.

The game file and the code generated from it stay out of git and are never uploaded.

## Where it is on disk

- Our notes: [gow-pc-port/NOTES.md](file:///home/markov/coding/claude/legacy/re/recomp/ps2/gow-pc-port/NOTES.md). The other documents there were written by the port's authors.
- The plan: [ps2recomp-parity/NOTES.md](file:///home/markov/coding/claude/legacy/re/recomp/ps2/ps2recomp-parity/NOTES.md)
- The game: `/run/media/markov/Euler/game_installs/gow-recomp`
