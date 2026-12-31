---
type: concept
title: AppImage in a fixed folder
status: mature
created: 2026-12-31
updated: 2026-12-31
tags:
  - linux
  - appimage
  - mcp
  - how-to
---

# AppImage in a fixed folder

How to give the files inside an AppImage a path that stays the same, so that other programs can use them. Miyo needs this: its `miyo` command, and with it the local MCP server for Claude Desktop, is a file inside the AppImage.

> [!success] Status
> In use for Miyo 0.4.5 since 2026-12-31. The `miyo` command and Claude Desktop's local server both run from the fixed folder.

## The problem

An AppImage is one file that holds a whole program. When it starts, its contents get a temporary path in `/tmp`:

| Start | Path | Afterwards |
|---|---|---|
| Normal (mounted) | `/tmp/.mount_miyo-dxqwGPD`, new each time | gone when the program closes |
| `APPIMAGE_EXTRACT_AND_RUN=1` (unpacked) | `/tmp/appimage_extracted_<MD5 of the AppImage>` | deleted when the program closes |

Miyo makes a link to its command, `~/.miyo/bin/miyo`, and Claude Desktop starts its server through that link. Once the folder in `/tmp` was gone, the link led nowhere, and Claude Desktop's log said:

```
No executable file at /home/markov/.miyo/bin/miyo
```

## The fix

Two more settings on the `Exec` line of `~/.local/share/applications/miyo-desktop.desktop`:

```
Exec=/usr/bin/env TMPDIR=/home/markov/.local/share/miyo-appimage NO_CLEANUP=1 APPIMAGE_EXTRACT_AND_RUN=1 miyo-desktop %U
```

- **`TMPDIR`** is where it unpacks. The folder is created if it doesn't exist. Write the path in full, because `~` and `$HOME` don't work in a `.desktop` file.
- **`NO_CLEANUP`** keeps the files after the program closes. The next start uses them again.
- **`APPIMAGE_EXTRACT_AND_RUN`** unpacks instead of mounting. A mounted AppImage gets a new path each time.

Then quit Miyo, start it from the menu, and restart Claude Desktop. Miyo repairs its link when it starts, if the link is broken or belongs to another version. Don't edit the link by hand.

To check:

```bash
readlink ~/.miyo/bin/miyo    # should be in ~/.local/share/miyo-appimage
miyo connections             # the apps that use Miyo, and the folders they can reach
```

The settings belong to the AppImage format, not to Miyo. To see whether another AppImage knows them:

```bash
head -c 400000 PROGRAM.AppImage | strings | grep -E 'TMPDIR|NO_CLEANUP|EXTRACT_AND_RUN'
```

## What to know

- **Old versions stay.** Each version unpacks to its own folder, about 756 MB for Miyo. After an update, delete the `appimage_extracted_*` folders that the link doesn't point to.
- **Other temporary files land there too.** Miyo and the programs it starts also use `TMPDIR`.
- **Start it from the menu.** `miyo-desktop` in a terminal doesn't get these settings.
- **Keep the AppImage in a folder you own**, here `~/.local/bin`. Miyo's updater replaces the file in place, which it can't do in `/usr/local/bin`.

## What was tested

- Unpacking to a chosen folder, keeping it, and using it again on the next start.
- The `miyo` command and Claude Desktop's server from the new folder.
- Not tried yet: an update of Miyo, and the `miyo` command while Miyo is closed.

## Where it is

| What | Where |
|---|---|
| AppImage | `~/.local/bin/miyo-desktop` |
| Launcher | `~/.local/share/applications/miyo-desktop.desktop` |
| Unpacked files | `~/.local/share/miyo-appimage/` |
| Link to the command | `~/.miyo/bin/miyo` |
| Claude Desktop's log | `~/.config/Claude/logs/mcp-server-miyo.log` |
