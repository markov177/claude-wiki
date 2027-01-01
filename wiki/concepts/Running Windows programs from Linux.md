---
type: concept
title: Running Windows programs from Linux
status: mature
created: 2026-12-11
updated: 2026-12-27
tags:
  - windows
  - vm
  - wine
  - tool
  - how-to
sources:
  - "[[win11 notes]]"
---

# Running Windows programs from Linux

Which tool to use to run something in the [[Windows 11 VM]], and when Wine is the better choice. The VM has to be running.

| You want to | Use | Time to start |
|---|---|---|
| Run a command-line program | `vm run` | 0.3 s |
| Run PowerShell | `vm ps` | 0.5 s |
| Run something in WSL | `vm wsl` | 0.4 s, or 3 s if WSL is off |
| Test a program that opens windows | `vmrun.sh` | 6 to 7 s in all |
| Run as SYSTEM, or without a network | `gexec` | 1.1 s |

## vm: the everyday tool

```bash
vm run ipconfig /all
vm run -C 'C:\src' build.cmd                       # start in a folder
vm ps 'Get-Process | Sort-Object CPU | Select-Object -Last 5'
vm wsl sh -c 'ls | wc -l'
vm ps                                              # a PowerShell prompt; vm wsl for a Linux one
```

It works over SSH, shows output as it appears, and passes on the program's exit code. `vm help` explains everything, and Tab completes the commands.

- Put anything with `$`, `|` or `;` in one quoted argument.
- .NET programs can hang on more than about 30 kB of input. Use a file in the shared folder.
- With a terminal (`-i`, or a prompt), the exit code is always 0.

If it can't log in, run `vm-setup.sh` in the `wsl` project. It can be run again safely.

## vmrun.sh: programs with windows

```bash
~/coding/claude/projects/win11/vmtest/tools/vmrun.sh charmap.exe
~/coding/claude/projects/win11/vmtest/tools/vmrun.sh -t 10 notepad.exe 'C:\some folder\file.txt'
```

It starts the program, waits for its windows, takes a picture of each one, and closes everything it started. The pictures go to `vmtest/out/`. Someone must be logged on in Windows.

It finds windows by process, not by title, so it also catches a late popup or a second program. A short script written by hand missed both.

**Doesn't work with:** Store apps, and programs that ask for administrator rights. **Not tested:** windows drawn by the GPU, and a locked session.

## gexec: when the others can't

```bash
proj run wsl gexec 'Get-Date'          # as SYSTEM
proj run wsl gexec -u 'whoami'         # as the logged-on user, about 3 s
```

It goes through the VM's guest agent, so it needs no network and no SSH. Read its `exitcode=` line, because `gexec` itself always returns 0.

## When Wine is better

- The VM is off, or its 16 GB is needed for something else.
- Many short runs in a loop.
- The program works on Linux files.

For a program you don't trust, use the [[Wine sandbox]]. A Wine prefix by itself protects nothing, because programs in it can reach your files. Tips for testing windows under Wine are in [[WinRAR nag patch]].

## Claude inside Windows

Claude Code is also installed in the VM. For building and debugging Windows programs the notes recommend it over working from Linux. That comparison was made before `vm` existed. In Windows Terminal:

```powershell
cd C:\Users\markov\claude
claude remote-control --name "win11"
```

Then open it from claude.ai/code. Claude has full administrator rights there.

## Where it is on disk

- `vm`, `gexec`: [win11/wsl](file:///home/markov/coding/claude/projects/win11/wsl)
- `vmrun.sh`: [win11/vmtest](file:///home/markov/coding/claude/projects/win11/vmtest), with all test results in its README
