---
type: meta
title: Wiki Index
status: evergreen
created: 2026-12-29
updated: 2026-12-31
tags:
  - meta
  - index
---

# Wiki Index

This is markov's personal wiki of software tools, techniques and lessons. It covers reverse engineering, game modding, running Windows programs on Linux, and working with Claude Code. Its purpose is to keep what each project taught, so that it doesn't have to be worked out again.

It follows Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) idea. An AI that searches a pile of documents starts from scratch with every question. Here, Claude Code reads each source, works it into a set of linked pages, and keeps those pages up to date. The wiki grows with every source instead of being worked out again each time.

markov chooses the sources and decides what goes in. Claude does the writing, linking and bookkeeping, which is the part that makes people give up on wikis.

There are three layers:

- **Sources**: project notes, code and Claude Code sessions. They are kept as they were and aren't published. The pages under [[#Sources]] say what each one is.
- **The wiki**: pages about techniques and lessons ([[#Concepts]]) and about tools and projects ([[#Entities]]).
- **The rules**: a `CLAUDE.md` file that tells Claude how to add to the wiki.

Start with the [[overview|Vault overview]], which lists all pages by topic. [[hot|Recent context]] has the short version, and [[log|Operation history]] shows what was added and when.

## Sources

- [[wiki/sources/uassettool repo|uassettool repo]]: code and README
- [[wiki/sources/pbzsav repo|pbzsav repo]]: code, notes and the save skill
- [[wiki/sources/winrar repo|winrar repo]]: analysis, patcher and test script
- [[wiki/sources/Recompilation notes|Recompilation notes]]: our notes on the God of War port
- [[wiki/sources/claude-hud-wrap repo|claude-hud-wrap repo]]: code and notes
- [[wiki/sources/extreme-injector repo|extreme-injector repo]]: notes, scripts and tests
- [[wiki/sources/de4dotEx README|de4dotEx README]]: from its maintainers
- [[wiki/sources/UE5CEDumper notes|UE5CEDumper notes]]: how it was made to work under Proton
- [[wiki/sources/Vibecoding studies|Vibecoding studies]]: a study of one AI-generated app
- [[wiki/sources/win11 notes|win11 notes]]: the Windows VM, its tools and its fixes
- [[wiki/sources/mathjax-preview repo|mathjax-preview repo]]: README and the PDF brief
- [[wiki/sources/UVR session|UVR session]]: getting Ultimate Vocal Remover to start, with later checks
- [[wiki/sources/Project workflow files|Project workflow files]]: the rules for projects, and the notes of proj
- [[wiki/sources/Blog files|Blog files]]: the blog's notes, template, skill and posts
- [[wiki/sources/g502-hub session|g502-hub session]]: getting the buttons of a Logitech mouse to work
- [[wiki/sources/Phone sessions|Phone sessions]]: connecting an Android phone with the PC
- [[wiki/sources/kittydbg session|kittydbg session]]: showing pwndbg's output in kitty panes
- [[wiki/sources/Windows Setup chat|Windows Setup chat]]: adding software to a Windows install ISO, checked against real setup logs

## Concepts

- [[wiki/concepts/Phantom Blade Zero save format|Phantom Blade Zero save format]]: how the save is built, and how its key is found
- [[wiki/concepts/Executable self-check|Executable self-check]]: how a program notices that its own file was changed
- [[wiki/concepts/Wine sandbox|Wine sandbox]]: run a Windows program without network or access to your files
- [[wiki/concepts/Finding values in an Unreal game|Finding values in an Unreal game]]: health, money, level, and how to change them
- [[wiki/concepts/Reading Blueprint logic|Reading Blueprint logic]]: rules that no field stores
- [[wiki/concepts/usmap file|usmap file]]: the type names that Unreal 5 tools need, and how to get them
- [[wiki/concepts/Wine DLL loading|Wine DLL loading]]: which DLLs load from a game's folder, and when you need an override
- [[wiki/concepts/Building Windows C++ on Linux|Building Windows C++ on Linux]]: Microsoft's compiler under Wine
- [[wiki/concepts/Signs of AI-generated code|Signs of AI-generated code]]: what to look for, and why it happens
- [[wiki/concepts/Running Windows programs from Linux|Running Windows programs from Linux]]: which tool to use: vm, vmrun.sh, gexec or Wine
- [[wiki/concepts/Nested virtualization in WSL|Nested virtualization in WSL]]: KVM inside WSL inside the VM, on AMD
- [[wiki/concepts/virtiofsd crash|virtiofsd crash]]: why the shared folder hung, and why the package is held back
- [[wiki/concepts/Tkinter with uv's Python|Tkinter with uv's Python]]: Tk 9 errors, and a crash with drag and drop
- [[wiki/concepts/Project workflow|Project workflow]]: from brief to kickoff to wrapup
- [[wiki/concepts/Mouse buttons under X11|Mouse buttons under X11]]: make extra mouse buttons run commands in XFCE
- [[wiki/concepts/Android phone and PC|Android phone and PC]]: which tool for notifications, control and Claude, and how it is set up
- [[wiki/concepts/AppImage in a fixed folder|AppImage in a fixed folder]]: why Miyo's command kept breaking, and how to give an AppImage's files a path that lasts
- [[wiki/concepts/Installing software during Windows Setup|Installing software during Windows Setup]]: put files on the install ISO, and run commands at the right moment

## Entities

- [[wiki/entities/uassettool|uassettool]]: edit Unreal asset files from the command line
- [[wiki/entities/UE5CEDumper|UE5CEDumper]]: look inside a running Unreal game, or let Claude do it
- [[wiki/entities/Unreal helper scripts|Unreal helper scripts]]: set up, survey and check a game
- [[wiki/entities/pbzsav|pbzsav]]: edit Phantom Blade Zero saves as JSON
- [[wiki/entities/ue-encrypted-save-json|ue-encrypted-save-json]]: the same for other games, as a Claude Code skill
- [[wiki/entities/WinRAR nag patch|WinRAR nag patch]]: remove the ad and purchase popups from WinRAR 6.24
- [[wiki/entities/God of War PC port|God of War PC port]]: the PS2 game as a native PC program
- [[wiki/entities/claude-hud-wrap|claude-hud-wrap]]: the Claude Code status line
- [[wiki/entities/Windows 11 VM|Windows 11 VM]]: starting it, what's in it, and problems that were solved
- [[wiki/entities/MathJax Preview|MathJax Preview]]: an editor for Markdown with math
- [[wiki/entities/de4dotEx|de4dotEx]]: undo the obfuscation of .NET programs
- [[wiki/entities/kittydbg|kittydbg]]: gdb and lldb with registers, stack and code in separate kitty panes
- [[wiki/entities/audio-separator|audio-separator]]: split a song into vocals and instruments
- [[wiki/entities/proj|proj]]: list your projects, see their state and run their programs
- [[wiki/entities/Blog|Blog]]: recaps of finished projects, and how a post gets made
- [[wiki/entities/pmscan|pmscan]]: rebuild a program from its memory (dropped; see its post)

## Questions

- No questions indexed yet.
