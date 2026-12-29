---
type: concept
title: Building Windows C++ on Linux
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - wine
  - build
  - msvc
  - how-to
sources:
  - "[[UE5CEDumper notes]]"
---

# Building Windows C++ on Linux

Microsoft's own C++ compiler runs under Wine, so a Windows program that insists on it can be built without Windows. [msvc-wine](https://github.com/mstorsjo/msvc-wine) downloads and sets it up. This is how [[UE5CEDumper]] releases are built.

## Setting it up

```bash
export WINEPREFIX=~/msvc/pfx
python3 ~/msvc-wine/vsdownload.py --accept-license --dest ~/msvc     # 2.9 GB
~/msvc-wine/install.sh ~/msvc
```

It takes 5.6 GB once installed. The same two commands update it.

## Three settings that aren't obvious

| Setting | Without it |
|---|---|
| `CC=cl CXX=cl RC=rc`, with `~/msvc/bin/x64` first in PATH | CMake quietly uses gcc, and fails on `--major-image-version` |
| `-DCMAKE_MSVC_DEBUG_INFORMATION_FORMAT=Embedded` | Error `C1902: Program database manager mismatch` |
| `WINEPREFIX=~/msvc/pfx` | Wine uses `~/.wine`, and changes its registry |

## Why not clang-cl?

`clang-cl` is easier to install, and compiled everything. But one self-test crashed. The code reads memory that may not exist, and relies on the compiler to catch the failure. Microsoft's compiler catches it, and `clang-cl` didn't.

Inside a game, that would be a crash. **Run a project's own tests before trusting a build from another compiler.** Here they caught what a clean compile had hidden.

## .NET programs

The .NET part of the project builds directly on Linux:

```bash
dotnet publish -r win-x64 -p:EnableWindowsTargeting=true -p:PublishSingleFile=true
```

Native AOT, which makes smaller programs, can't be built for Windows this way.

## Checking the result

The build was compared with the author's own release. All five DLLs export the same functions. The files are never identical byte for byte, because the compiler adds dates and paths.

The working script is [release.sh](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/tools/release.sh), and the reasons are in [PROVENANCE.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/PROVENANCE.md), section 7.
