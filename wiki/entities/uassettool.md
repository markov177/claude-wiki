---
type: entity
title: uassettool
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - modding
  - tool
sources:
  - "[[uassettool repo]]"
---

# uassettool

A command-line tool that turns Unreal `.uasset`/`.uexp` files into JSON and back, and edits single values in them. It replaces MyAssetTool. [UAssetAPI](https://github.com/atenfyr/UAssetAPI) does the binary work; the rest is one Python file.

> [!success] Status
> Working. The installed UAssetAPI build is commit `05910ba`, from 2026-11-27.

## Using it

```bash
uassettool verify   Character_P/ -e 5.7 -m game.usmap     # will these assets survive a rewrite?
uassettool show     DT_X.uasset -e 5.7 -m game.usmap --filter Walking
uassettool set      DT_X.uasset 'Export/Row/Field=650' -e 5.7 -m game.usmap -o out/DT_X.uasset
uassettool tojson   Character_P/ -e 5.7 -m game.usmap     # a .json next to each .uasset
uassettool fromjson Character_P/ -m game.usmap            # rebuild from the .json files
```

- `-e` is the engine version the game was built with.
- `-m` is a mappings file; see [[usmap file]]. Unversioned UE5 assets need one, because they don't store their own property names.
- It needs the Python package `pythonnet` and a .NET runtime.
- `get` prints one value. The old `tojson-tree <dir> 5_7 [mappings.usmap]` form still works.

## Files get overwritten

There is no backup, so work on a copy or use `-o`.

- `set` writes over the file you give it.
- `fromjson` writes the `.uasset` next to the `.json`. After a plain `tojson`, that is the original.

## Reading `verify`

| Result | Meaning |
|---|---|
| identical | Safe to edit |
| content-identical | Same content, but the header is laid out differently |
| CHANGED | Rewriting alters data, often Niagara components in Blueprints. Check in the game. |
| FAILED | UAssetAPI could not read or rewrite it |

## Property paths

A path is a list of names separated by `/`. `Export/Row/Field` is usually enough, because the tool looks inside values, export data and table rows by itself.

- Use a number for an entry in an array or set.
- Put a name that contains `/` in brackets: `[/Game/A.A]`.
- If a path is wrong, the error lists the names available at that point.
- The full syntax, and how to use the tool from Python, are at the top of `uassettool.py`.

`set` rejects a value of the wrong type for numbers, booleans and strings. It passes structs and other types through unchecked.

## Known problem: non-ASCII names

Property names from a `.usmap` that aren't ASCII, such as Samsara's Chinese ones, come out as `?`. `fromjson` then fails on unversioned assets that use them. There is a [workaround](file:///home/markov/coding/claude/legacy/unreal/toolreg/workarounds/UAssetAPI-usmap-non-ascii-names.md).

## Rebuilding UAssetAPI

`uassettool setup` builds UAssetAPI from `~/modding/unreal/UAssetAPI` into `share/UAssetAPI`. `--pull` updates that source folder first, and `--src` uses another one.

## Where it is on disk

- Project: [legacy/unreal/uassettool](file:///home/markov/coding/claude/legacy/unreal/uassettool)
- UAssetAPI build: [legacy/unreal/share/UAssetAPI](file:///home/markov/coding/claude/legacy/unreal/share/UAssetAPI)
- Command: `~/coding/claude/bin/uassettool`
