---
type: concept
title: Wine DLL loading
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - wine
  - proton
  - modding
sources:
  - "[[UE5CEDumper notes]]"
---

# Wine DLL loading

Many game mods work by putting a DLL with a Windows name, such as `version.dll`, next to the game. Under Wine or Proton that works for some DLLs and not for others. This page explains why, and when you need `WINEDLLOVERRIDES`.

## The rule

Wine has its own version of many Windows DLLs. When the game's folder holds one with the same name, Wine looks at the **company name** inside the file:

| Company name in the DLL | What Wine loads |
|---|---|
| Anything except Microsoft | The one in the game's folder |
| Microsoft, or none at all | Its own |

`dinput8.dll` is an exception: the one in the game's folder always wins.

So [[UE5CEDumper]]'s `version.dll` needs no launch option, because its company name is "UE5CEDumper". UE4SS's `dwmapi.dll` has none, so it needs this in Steam:

```
WINEDLLOVERRIDES="dwmapi=n,b" %command%
```

For several DLLs, separate them with `;` inside the one variable: `"dwmapi=n,b;version=n,b"`.

This was tested on 2026-11-22 with a dummy DLL under five names. A Wine version without this rule would need the override for every DLL.

## Finding out what happens

- `WINEDEBUG=+module` makes Wine say why it chose a DLL.
- `watch-dll-load.sh` shows when a DLL is loaded, and by which process. See [[Unreal helper scripts]].

## Two related traps

- **Never point a Wine drive letter at a game's program folder.** Unreal looks for its data two folders up, and nothing is above a drive's root. The game stops with "Failed to open descriptor file".
- **Two programs only see each other's pipes in the same Wine.** They need the same prefix and the same Wine or Proton version.
