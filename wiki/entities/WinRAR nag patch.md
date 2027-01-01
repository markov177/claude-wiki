---
type: entity
title: WinRAR nag patch
status: mature
created: 2026-12-13
updated: 2026-12-13
tags:
  - reverse-engineering
  - windows
  - wine
sources:
  - "[[winrar repo]]"
---

# WinRAR nag patch

A 3-byte patch for WinRAR 6.24 (64-bit) that removes the ad window at startup and the "Please purchase WinRAR license" dialog. WinRAR stays unregistered, and the title bar still says "(evaluation copy)".

> [!success] Status
> Done on 2026-12-13. The ad window is gone, tested under Wine. The dialog patch is based on the disassembly only. **Never tested on real Windows.**

## Using it

The patched program is ready at `out/WinRAR.patched.exe` in the project folder. To patch another copy:

```bash
cd ~/coding/claude/legacy/re/winrar
python3 -I tools/patch_nag.py WinRAR.exe -o out/WinRAR.patched.exe
```

The script looks for the code around each spot, not for a fixed position. A similar build may therefore work. If a pattern isn't found exactly once, it writes nothing. `--in-place` patches the file itself and keeps a `.bak`.

## How the popups work

One routine in WinRAR is behind both.

- **Trial counter:** the first start is stored in the registry and in `version.dat`. The trial counts as expired after more than 40 days.
- **Ad window:** a small browser window that loads an ad page from `notifier.win-rar.com`. It appears whenever WinRAR has a web address for it, not only after the trial.
- **Dialog:** shown when the trial has expired, or as a fallback for the ad window.

## The patch

| What | File offset | Before | After |
|---|---|---|---|
| Ad window | `0xBE497` | `0F 84` (jump if zero) | `90 E9` (always jump) |
| Dialog | `0xBE7C7` | `74` (jump if zero) | `EB` (always jump) |

Each change makes WinRAR always skip the code that opens the window.

## What was tested

| Program | Trial age | Result under Wine 10.0 |
|---|---|---|
| Original | 100 days | Main window and ad, also offline (blank ad with an error) |
| Patched | 100 days, online and offline | Main window only |
| Patched | 0 days | Main window only |

Packing and unpacking files with the patched program gave identical files.

The dialog never appeared in these tests, even with the original program. That is why its patch is unproven.

## Lessons for testing Windows programs under Wine

- Set the trial date back in the registry instead of waiting.
- This Wine build names every window `steam_proton`, so find windows by process ID.
- `unshare -rn` cuts off the network without root. Wine then starts a second `wineserver`, which has to be stopped by process ID.

The trouble with this kind of testing led to `vmrun.sh`, which tests programs in the Windows 11 VM. See [[Running Windows programs from Linux]].

## If WinRAR is updated

The patch may not fit another version. To find the routine again, look for what uses the texts `RarReminder` and `REMINDER`, stored as UTF-16. Patching also breaks the program's digital signature. The notes say Windows still runs it.

## Where it is on disk

- Project: [legacy/re/winrar](file:///home/markov/coding/claude/legacy/re/winrar)
- Full analysis with addresses: [README.md](file:///home/markov/coding/claude/legacy/re/winrar/README.md)
- Test script: [test_nag.sh](file:///home/markov/coding/claude/legacy/re/winrar/tools/test_nag.sh)
