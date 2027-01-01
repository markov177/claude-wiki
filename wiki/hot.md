---
type: meta
title: Hot Cache
status: developing
created: 2026-12-29
updated: 2026-12-31
tags:
  - meta
  - hot-cache
---

# Recent Context

Navigation: [[index|Wiki index]] · [[overview|Vault overview]] · [[log|Operation history]]

## Last Updated

2026-12-31: installing software during Windows Setup.

## Key Recent Facts

- [[Installing software during Windows Setup]]: files go in `sources/$OEM$/$1` on the ISO. `SetupComplete.cmd` runs as SYSTEM, first-logon commands as the user.
- [[kittydbg]]: registers, stack and code of gdb or lldb in fixed kitty panes. Restart kitty after turning on remote control.
- [[AppImage in a fixed folder]]: `TMPDIR` and `NO_CLEANUP` in the launcher keep Miyo's command and MCP server working.
- [[Android phone and PC]]: KDE Connect for notifications, Pinky over USB, `android-phone` over Tailscale.
- [[Mouse buttons under X11]]: the mouse sends F13 to F16, one X11 option names them, and XFCE runs the command.
- [[Blog]]: one post for each finished project, drafted with `/blog-wrapup`. The wiki links to posts and doesn't retell them.
- [[Project workflow]]: brief, `/kickoff`, work, `/wrapup`. A project's folder never moves.
- [[proj]] lists the projects and shows their state.
- [[Tkinter with uv's Python]]: uv's Python brings its own Tk. New programs can use Tk 9, old ones need Python 3.11.13.
- [[audio-separator]] splits songs. torch and ONNX Runtime must be built for the same CUDA version.
- [[Windows 11 VM]]: `vm run`, `vm ps` and `vm wsl` run things in it. It shares only `~/windoze`.
- [[virtiofsd crash]]: the package is held at 1.14.0 on purpose.
- [[Nested virtualization in WSL]] needs a DKMS package on AMD.
- [[MathJax Preview]] works. PDF export is planned.
- [[UE5CEDumper]] works under Proton on Unreal 4.27 and 5.6. [[Finding values in an Unreal game]] is the way to use it.
- [[Wine DLL loading]]: the company name inside a DLL decides whether it needs an override.
- [[Signs of AI-generated code]] is based on one app, by reading only.
- [[Executable self-check]]: decoded, documented and tested.
- [[Wine sandbox]]: `run.sh` runs a Windows program without network or access to the home folder.
- [[de4dotEx]] has two bug fixes in the local copy.
- [[WinRAR nag patch]] is done, tested under Wine.
- [[God of War PC port]] is built, and lives on the external drive `Euler`. Paused.
- [[claude-hud-wrap]] is the status line in daily use.
- [[uassettool]], [[pbzsav]] and [[ue-encrypted-save-json]] work.

## Recent Changes

- Added a page on Windows Setup, and a source page.

## Active Threads

- Pages are for tools and what was learned, not for the games and programs they were tried on.
- Older projects are being added first. Things out of step with the present are listed in `~/coding/claude/handoffs/claude-wiki-fixes.md`, not on the pages.
- Planned: `self-check-mwe`, `ps2recomp-parity`, PDF export in [[MathJax Preview]], and a full-screen [[proj]].
