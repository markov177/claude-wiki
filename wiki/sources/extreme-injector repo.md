---
type: source
title: extreme-injector repo
status: active
created: 2026-12-29
updated: 2026-12-29
tags:
  - source
  - reverse-engineering
  - dotnet
source_type: code
authority: primary
---

# extreme-injector repo

The notes, scripts and tests behind [[Executable self-check]] and the [[Wine sandbox]], as of commit `f55a93f` (2026-12-23). It also holds the two fixes for [[de4dotEx]].

All the files below were read in full. The programs in `bin/` and the decompiled code were left out.

> [!note] Two files to read with care
> `mystery-exe-failfast-brief.md` was written before the tests. `docs/self-check.md` goes through its claims one by one, and corrects several. `KICKOFF.md` is from before the work started.

| Original | Copy in the vault |
|---|---|
| [docs/self-check.md](file:///home/markov/coding/claude/projects/extreme-injector/docs/self-check.md) | `.raw/captured/dd2632e5eecf17a7e32c98841c8358a5646d28915db29352c9411d2ecd19c464.md` |
| [NOTES.md](file:///home/markov/coding/claude/projects/extreme-injector/NOTES.md) | `.raw/captured/b6e600c681eac94ae2da72ae3540963f127b80fdd86c7a6ac0eef04ce2a57111.md` |
| [mystery-exe-failfast-brief.md](file:///home/markov/coding/claude/projects/extreme-injector/mystery-exe-failfast-brief.md) | `.raw/captured/7681492e2a34e9ec49f2515736f962e7aea89ff1c0b9dda0d1e4a00e82efd627.md` |
| [KICKOFF.md](file:///home/markov/coding/claude/projects/extreme-injector/KICKOFF.md) | `.raw/captured/25a45938df5f1bf74021b5f251820f1421cb4b1fa1f366caf0d87ebb635a4f80.md` |
| [build.sh](file:///home/markov/coding/claude/projects/extreme-injector/build.sh) | `.raw/captured/0634e4fcbfde186792c2553b1dcca46822b5708d807a90e58ce8009217a0bdd4.sh` |
| [run.sh](file:///home/markov/coding/claude/projects/extreme-injector/run.sh) | `.raw/captured/1acce1a1efdf8fbe6db1d48217aad4543cb1ea2add15b6eda1ac23f7b9e2c962.sh` |
| [patches/de4dotEx-newarr-unknown-size.patch](file:///home/markov/coding/claude/projects/extreme-injector/patches/de4dotEx-newarr-unknown-size.patch) | `.raw/captured/79e04d428afedcfad9d35b067fe16b7865801bc077e39adbaf58f8af8aa5ca7c.patch` |
| [patches/de4dotEx-privatescope-lookup.patch](file:///home/markov/coding/claude/projects/extreme-injector/patches/de4dotEx-privatescope-lookup.patch) | `.raw/captured/d69f75e814ae912d1e79e50a1bb1f5234113b9e9d7d57a104682dbd6fac25400.patch` |
| [tools/checkdump/checkdump.py](file:///home/markov/coding/claude/projects/extreme-injector/tools/checkdump/checkdump.py) | `.raw/captured/23c322b82d573738adef89635eb004e444bd1f0c28abfca65768a1236dd8d2e8.py` |
| [tools/iltool/Program.cs](file:///home/markov/coding/claude/projects/extreme-injector/tools/iltool/Program.cs) | `.raw/captured/3a2ca45f6d9e05780b222058ec1acd106d208080e7c2ffe68a4825f41a1376d4.cs` |
| [tests/selfcheck_variants.py](file:///home/markov/coding/claude/projects/extreme-injector/tests/selfcheck_variants.py) | `.raw/captured/e114ca22a3194c64685997b9cf0c0ed008948cd3a926aa8019fc003dfd77d7c8.py` |
| [tests/selfcheck.sh](file:///home/markov/coding/claude/projects/extreme-injector/tests/selfcheck.sh) | `.raw/captured/3ec8df376c0a01f73e226bc204f97b450b6db201a74aeaf14e63e245c797162e.sh` |
| [tests/callcheck.cs](file:///home/markov/coding/claude/projects/extreme-injector/tests/callcheck.cs) | `.raw/captured/ece56f28c280049c727b555fe00ec2f98fcb8041ee90bcee80af361df84da8b6.cs` |
| [tests/callcheck.sh](file:///home/markov/coding/claude/projects/extreme-injector/tests/callcheck.sh) | `.raw/captured/79385be8df4735216487592440b2e9edd0185c7cec10a657a36f94547e28ab2b.sh` |
| [tests/uidrive.c](file:///home/markov/coding/claude/projects/extreme-injector/tests/uidrive.c) | `.raw/captured/a7f75810f475483ce288fafa23aabbaf188c1f7e0019b87f84c8beca88951bd2.c` |
