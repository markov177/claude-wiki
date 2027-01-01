---
type: concept
title: Reading Blueprint logic
status: mature
created: 2026-11-27
updated: 2026-11-29
tags:
  - unreal
  - modding
  - reverse-engineering
  - how-to
sources:
  - "[[UE5CEDumper notes]]"
---

# Reading Blueprint logic

Some rules of a game aren't stored in any field: how long a timer runs, or which state allows an action. They are in Blueprint code, which [[UE5CEDumper]] can't show. You can read them from the game's files instead.

## Steps

1. **Find the function.** The dumper's `read_property_xrefs` and `read_functions` tell you which Blueprint to look at.
2. **Take the asset out of the game's pak file,** into a scratch folder: `repak get <pak> <path>`. You need both the `.uasset` and the `.uexp`.
3. **Print the code:**

   ```bash
   ~/coding/claude/legacy/unreal/bin/kismet_dump.py X.uasset -m game.usmap --func NAME
   ```

4. **Draw it, if it branches a lot.** `kismet-analyzer gen-cfg` makes a graph, and `dot -Tsvg` turns that into a picture.
5. **Check it in the game.** Watch the field that the code sets.

Step 3 needs the game's [[usmap file]], and uses [[uassettool]] to read the asset.

| Option | What it's for |
|---|---|
| `--func NAME` | One function |
| `--grep TEXT` | Lines with a name or number |
| `--from-offset N` | What one event runs |

## The trap: switches read backwards

A choice between cases is compiled to `if not (x != v) goto L`. That is a double negative. It means "**case v goes to L**".

In the first session this was read the wrong way round, and led to a wrong conclusion about what a function tests. If a finding depends on a switch, draw the graph, and check it in the game.

## How far to trust the output

`kismet_dump.py` works out the position of each statement itself, and checks the total against the size stored in the asset. `offsets=ok` in a function's header means the two match. In the two Blueprints it was tested on, all 372 functions matched.
