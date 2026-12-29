---
type: entity
title: de4dotEx
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - reverse-engineering
  - dotnet
  - tool
  - mcp
sources:
  - "[[extreme-injector repo]]"
  - "[[de4dotEx README]]"
---

# de4dotEx

A tool that undoes the obfuscation of .NET programs, so that a decompiler can show readable code. It is a [fork by GDATA](https://github.com/GDATAAdvancedAnalytics/de4dotEx) of the older de4dot, and includes an MCP server that lets Claude use it.

> [!success] Status
> Working, with two bugs fixed in the local copy on 2026-12-23. The fixes are based on version 3.12.0.

## What it can do

It decrypts strings and resources, untangles the flow of the code, and removes junk. It recognises about two dozen obfuscators, including ConfuserEx, SmartAssembly and Babel.

It can't bring back the original names. Those are gone, so you get `Class171` and `smethod_388`.

## Using it

A program can have more than one layer of protection. This one had two, and took two passes:

```bash
de4dot.mcp --run-cli -f program.exe -p crx -o pass1.exe     # ConfuserEx
de4dot.mcp --run-cli -f pass1.exe   -p sa  -o pass2.exe     # SmartAssembly
```

Without `-p` it guesses the obfuscator. It may report more than there are: for that program it also named four others, probably because of decoy marks in the file.

- The MCP server only opens files in the folder where the session was started.
- For some obfuscators it can run parts of the program it is cleaning. That is off unless you pass `--unsafe-code-execution`.

## Two bugs found and fixed

Both made it write programs that looked fine but were damaged.

| Bug | Effect | Fix |
|---|---|---|
| An array size it didn't know was treated as 0 | Code that used the array's length broke. In the test program, all text came out empty and a window froze. | `1fe769f2` |
| Some methods in generic classes were missed when looking up what is still used | It deleted methods that 31 calls still needed. The hint was the message "Could not resolve MethodRef". | `38072cb4` |

Each fix is two lines. They are in the local copy, and as patches in the extreme-injector project.

**The lesson:** after deobfuscating, check that nothing is missing before trusting the result. `iltool FILE broken`, in the extreme-injector project, lists calls to methods that no longer exist.

## Where it is on disk

- Local copy: [projects/re/de4dotEx](file:///home/markov/coding/claude/projects/re/de4dotEx)
- Patches: [extreme-injector/patches](file:///home/markov/coding/claude/projects/extreme-injector/patches)
