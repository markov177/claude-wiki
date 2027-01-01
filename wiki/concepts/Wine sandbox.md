---
type: concept
title: Wine sandbox
status: mature
created: 2026-12-23
updated: 2026-12-23
tags:
  - wine
  - sandbox
  - testing
sources:
  - "[[extreme-injector repo]]"
---

# Wine sandbox

A way to run a Windows program you don't fully trust under Wine, cut off from the network and your files. The script `run.sh` does it with bubblewrap. It was made on 2026-12-23, to run the program studied in [[Executable self-check]].

## Using it

```bash
cd ~/coding/claude/projects/extreme-injector
./run.sh                    # start the project's own program
./run.sh wine COMMAND       # run something else in the same sandbox
EXE=other.exe ./run.sh      # another program from bin/
```

The first run creates a Wine prefix in `prefix/`. To start over, delete that folder.

## What it blocks

- **Network:** none.
- **Files:** your home folder is hidden. Only the Wine prefix can be written to.
- **Not blocked:** your screen and the host's shared memory. The isolation isn't complete.

## What wasn't obvious

- X11 fails unless the shared memory of the host is available.
- Wine crashes if its output goes to a file it can't see in the sandbox. The script passes the output through `cat`.
- Two sandboxes must not use the same prefix at once, because each has its own `wineserver`. The script refuses to start a second one.

## Wine Mono or .NET 4.8

Wine Mono, Wine's own replacement for .NET, is often enough. A heavily obfuscated program may need the real .NET Framework:

```bash
PREFIX=prefix-net48 ./run.sh winetricks -q dotnet48     # about 5 minutes
```

This works offline if winetricks has already downloaded the files.

## Clicking without the mouse

`tests/uidrive.c` lists and clicks the buttons of a Wine program from the inside, so your own mouse stays free. `uidrive list` shows the windows, and `uidrive click TITLE TEXT` clicks a button.

More tips on testing under Wine are in [[WinRAR nag patch#Lessons for testing Windows programs under Wine]].

## Where it is on disk

- [run.sh](file:///home/markov/coding/claude/projects/extreme-injector/run.sh); `./run.sh --help` lists the options
- [uidrive.c](file:///home/markov/coding/claude/projects/extreme-injector/tests/uidrive.c)
