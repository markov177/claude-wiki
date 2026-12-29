---
type: concept
title: Executable self-check
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - reverse-engineering
  - dotnet
  - integrity-check
sources:
  - "[[extreme-injector repo]]"
---

# Executable self-check

How a program can notice that its own file was changed, even by one byte, and stop. This was worked out on 2026-12-23 from a .NET program that has such a check, Extreme Injector 3.7.3.

## How it works

The program carries a checksum of its own file inside that file.

1. The check runs before any other code in the program.
2. It opens its own file and finds a 4-byte slot. Here that is `LoaderFlags`, a header field that Windows ignores.
3. It hashes everything **except** the slot with SHA-512, and adds up the result as 32-bit numbers.
4. If the sum differs from the slot, or the slot is 0, it throws an error. It does the same if a debugger or profiler is present.
5. Any error at all ends the program at once with `Environment.FailFast`. To the user, that looks like a crash.

Leaving out the slot is what makes it possible, because a file can't contain a checksum of itself. The slot is filled in after the build.

This detects changes, but it isn't security. Anyone who knows the formula can store a new checksum.

## How it was hidden

A decompiler shows that something opens the file and calls `FailFast`, but not the check in between. That part is stored encrypted, and is only turned into code while the program runs. `checkdump.py` decodes it without running anything.

## Three ways to disable it

| | Remove the kill | Remove the check | Store a new checksum |
|---|---|---|---|
| Change | The `FailFast` call | The call to the check | The slot |
| The check | Runs and fails, with no effect | Never runs | Runs and passes |
| Changing the file afterwards | Fine | Fine | Needs another checksum |
| On a deobfuscated copy | Works | Works | Can't work |
| Made with | dnSpy, by hand | `iltool patch` | `selfcheck_variants.py` |

A deobfuscated copy can never pass the check. The hidden code finds its helpers by fixed numbers, which deobfuscating changes, and the slot is reset to 0.

## What was tested

One bit was flipped in each of four places in the file. Every flip stopped the original, and none stopped a copy with the kill removed. This was done in a [[Wine sandbox]] with .NET Framework 4.8. The same crash had been seen on real Windows.

The debugger and profiler checks were read from the code, not tried.

## What the wrong turns taught

- **A good explanation isn't a tested one.** A second crash was first blamed on running the deobfuscator after patching instead of before. Building each variant and running it showed that the order made no difference. The cause was [[de4dotEx#Two bugs found and fixed|a bug in de4dotEx]].
- **An error that looks like a decoy may be real.** "Could not resolve MethodRef" was dismissed as a trick by the obfuscator. It was a second bug, and it had broken 31 calls.

## What comes next

`self-check-mwe` is a planned project to reproduce this check as a small example in several languages.

The [blog post](file:///home/markov/coding/claude/legacy/markov177.github.io/_posts/2026-12-23-self-check.md) tells the whole story. The details, including the decoded check as C#, are in [self-check.md](file:///home/markov/coding/claude/projects/extreme-injector/docs/self-check.md).
