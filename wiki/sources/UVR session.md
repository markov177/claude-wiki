---
type: source
title: UVR session
status: active
created: 2026-12-09
updated: 2026-12-29
tags:
  - source
  - python
source_type: conversation
authority: primary
---

# UVR session

A Claude Code session from 2026-12-09, about getting Ultimate Vocal Remover (UVR) to start on Linux. It is the source for [[Tkinter with uv's Python]] and [[audio-separator]].

The program's folder no longer exists. The launcher and the notes were written during the session and are kept here in full, taken from its record.

| What | Copy in the vault |
|---|---|
| The conversation, without commands and their output. Session `eeeb86b8` | `.raw/captured/f3934c497caf5494510eb81f16b1f5d9d01c9aba01862e71db3e3914d0953323.md` |
| `NOTES-linux-tk.md`, the notes on both Tk problems | `.raw/captured/bbce8bd0a626e8a9a759c956452f2c6d484e1dbed8baf54f28005d8fc12709f4.md` |
| `uvr.sh`, the launcher | `.raw/captured/01cac1a15184f246213a152a512f572a4e03bb939f7a06bea44a452ace4ce32a.sh` |
| Checks made on 2026-12-29, with their results | `.raw/captured/458e92c68ccd2c40effa1af47aad67516d031db0830f71b64a7d74345d8fcb1e.md` |

The conversation, the notes and the launcher were read in full.

## Where the checks disagree with the session

- The session expected that drag and drop on Tk 9 would have to be built from source. The current `tkinterdnd2` package works there.
- It said that any program that shows images with Pillow would break under uv's Python. Pillow 9.3 crashes there, but 10.4, 11.0 and 13.0 work.
