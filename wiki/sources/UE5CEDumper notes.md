---
type: source
title: UE5CEDumper notes
status: active
created: 2026-11-17
updated: 2026-12-28
tags:
  - source
  - unreal
  - wine
source_type: document
authority: primary
---

# UE5CEDumper notes

Our notes on getting [[UE5CEDumper]] to work under Proton, as of commit `f2380a7` (2026-12-28). Most of the work was done from 2026-11-17 to 2026-11-29.

All six files were read in full. The scripts were only looked at for context, and the builds were left out.

- **PROVENANCE.md** is the one to read for why something is done a certain way. It says what was tested, and how.
- **game-workflow.md** is what every game project tells Claude to do.
- **archive/pbz/README.md** covers the one game it didn't work with.
- **NOTES.md** ends with a section on `kismet_dump.py` that belongs to a game project.

| Original                                                                                                             | Copy in the vault                                                                   |
| -------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| [NOTES.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/NOTES.md)                                     | `.raw/captured/f7c405d46f7733ba754dde1afa1d04ffce8c132f5f6d63b56ff7c88c2cf97c2d.md` |
| [PROVENANCE.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/PROVENANCE.md)                           | `.raw/captured/ece4769ade2e75f96702053cb02a77dada7a3d20620fcc1a1b76410d489213d1.md` |
| [templates/game-workflow.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/templates/game-workflow.md) | `.raw/captured/b92ae8d6a1bd147986dd25cd0c1b8b3ae722935b34116d8a2ab015b67f6f1990.md` |
| [templates/game-CLAUDE.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/templates/game-CLAUDE.md)     | `.raw/captured/90666c849c19ccbe5c2e5dcfba6a27e46edcb565459efc9ba6ba68a6851a0ebf.md` |
| [archive/pbz/README.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/archive/pbz/README.md)           | `.raw/captured/28e6472959c131ca4da93ed7465f8900ea9acb454b88be2dc9a7518fd3caafb3.md` |
| [CLAUDE.md](file:///home/markov/coding/claude/legacy/unreal/ue5cedumper/CLAUDE.md)                                   | `.raw/captured/0513880166a6101390a370cbf002f7a2064b38faca820bafb65c319ad837823f.md` |

Used in: [[UE5CEDumper]], [[Unreal helper scripts]], [[Finding values in an Unreal game]], [[Reading Blueprint logic]], [[usmap file]], [[Wine DLL loading]], [[Building Windows C++ on Linux]]
