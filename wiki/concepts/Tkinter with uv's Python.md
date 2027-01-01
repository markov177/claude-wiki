---
type: concept
title: Tkinter with uv's Python
status: mature
created: 2026-12-09
updated: 2026-12-29
tags:
  - linux
  - python
  - uv
  - tk
  - bug
sources:
  - "[[UVR session]]"
---

# Tkinter with uv's Python

Why a Python program with a Tk window can fail under a Python installed by uv, although it works with the system's Python.

Tk is the window toolkit behind `tkinter`. uv's Python builds bring their own copy of it. That copy differs from the system's in two ways: it may be a newer version, and it has Xlib, the library that talks to the display, built in.

> [!success] Status
> Both problems are understood and solved. The fixes were tested again on 2026-12-29.

## Which Tk do I have?

```bash
python -c "import tkinter; print(tkinter.Tcl().eval('info patchlevel'))"
```

Run it with the Python of the venv in question. Updating Python can move you from Tk 8.6 to Tk 9 without a word:

| uv's Python | Tk |
|---|---|
| 3.11.13 | 8.6 |
| 3.11.14, 3.11.15, 3.11.18 | 9.0 |
| 3.12.14, 3.13.18, 3.14.7 | 9.0 |
| 3.9.25, 3.14.0 | 8.6 |

The system's Python on this machine uses the system's Tk, 8.6.16.

## A new program

Use current packages and stay on Tk 9. Pillow 13.0 shows images there, and `tkinterdnd2` 0.7.0 loads for drag and drop, without any workaround.

## An old program: "have 9.0.4, need 8.6"

```
_tkinter.TclError: version conflict for package "Tk": have 9.0.4, need 8.6
```

The program asks for Tk 8.6 and gets Tk 9. Changing that one line only leads to the next problem: Pillow 9.3, from 2022, crashes on Tk 9, and an old drag and drop library that comes with the program may not load.

Give the program a Python that has Tk 8.6:

```bash
uv venv -p 3.11.13
```

If the venv is large, you can keep it and swap only its Python. Packages work across all 3.11 versions:

```bash
uv python install 3.11.13
P=~/.local/share/uv/python/cpython-3.11.13-linux-x86_64-gnu
ln -sfn $P/bin/python3.11 .venv/bin/python
sed -i "s|^home = .*|home = $P/bin|; s|^version_info = .*|version_info = 3.11.13|" .venv/pyvenv.cfg
```

## Drag and drop crashes: "Unknown sequence number"

```
[xcb] Unknown sequence number while appending request
python: xcb_io.c:166: append_pending_request: Assertion ... failed.
```

This happens with uv's Tk 8.6 when `tkinterdnd2` loads. Tk uses the Xlib that is built into it, and the drag and drop library loads the system's. Now two copies share one connection to the display. Each counts the requests by itself, the counts don't match, and the program is stopped.

The fix is to load the system's Tk first, so that there is only one Xlib. Save this as a launcher next to the program:

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export LD_PRELOAD="/usr/lib/libtcl8.6.so:/usr/lib/libtk8.6.so"
export TCL_LIBRARY=/usr/lib/tcl8.6
export TK_LIBRARY=/usr/lib/tk8.6
exec .venv/bin/python program.py "$@"
```

- **All three settings are needed.** Without the last two, Tk stops because it can't find its own scripts (`init.tcl`).
- **`LD_LIBRARY_PATH` doesn't help.** uv's Python has a fixed search path that comes first.
- It needs the system package `tk` at version 8.6. If Arch moves it to 9, the launcher stops working.

To see which copies of Xlib are loaded, look in `/proc/<pid>/maps` for `libX11`. With uv's own Tk there is none, which is how the cause was found.

## Where this came from

Ultimate Vocal Remover, an old program with both problems. [[audio-separator]] does the same job without a window.

The first version of this fix, with more detail, is in the notes kept in [[UVR session]].
