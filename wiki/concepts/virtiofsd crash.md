---
type: concept
title: virtiofsd crash
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - windows
  - vm
  - virtiofs
  - bug
sources:
  - "[[win11 notes]]"
---

# virtiofsd crash

Why the shared folder `Z:` in the [[Windows 11 VM]] used to hang, and why the package `virtiofsd` is held at version 1.14.0.

## What happened

After an update to virtiofsd 1.15.0, Explorer and PowerShell froze as soon as they used `Z:`. On Linux, the `virtiofsd` process was gone.

virtiofsd is the program on the Linux side that serves the shared folder. Version 1.15.0 stops completely when Windows asks for a file with an empty name. Windows does that for a path with a doubled or trailing backslash, such as `dir Z:\\`. Windows then waits forever for an answer.

## The fix in use

`downgrade-virtiofsd.sh` installs 1.14.0 and tells pacman not to update it. There, the same path only gives an error. The script uses `sudo`.

```
~/coding/claude/projects/win11/qemu/tools/downgrade-virtiofsd.sh           # install and hold 1.14.0
~/coding/claude/projects/win11/qemu/tools/downgrade-virtiofsd.sh --undo    # once a fixed version is out
```

Shut the VM down fully afterwards. virtiofsd starts together with the VM.

## Is there a proper fix?

Not from the authors, as of 2026-12-04. There is a small patch in the project that answers the bad request with an error instead of stopping. It builds and passes virtiofsd's own tests, but has never been tried with Windows, and wasn't sent to the authors.

**When pacman says it is ignoring `virtiofsd`, this is why.** Before removing the hold, check that the newer version fixes this.

The analysis of the source code, on both sides, is in [README.md](file:///home/markov/coding/claude/projects/win11/qemu/README.md).
