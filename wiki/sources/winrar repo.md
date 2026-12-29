---
type: source
title: winrar repo
status: active
created: 2026-12-29
updated: 2026-12-29
tags:
  - source
  - reverse-engineering
source_type: code
authority: primary
---

# winrar repo

The analysis, patcher and test script behind the [[WinRAR nag patch]], as of commit `2a84970` (2026-12-13).

All four files were read in full. The WinRAR programs and the screenshots in `out/` were not copied.

| Original | Copy in the vault |
|---|---|
| [README.md](file:///home/markov/coding/claude/legacy/re/winrar/README.md) | `.raw/captured/968a7c05b284613338c2cec510c4674c6350c8b3c2ca1162a2890421bdbddc2e.md` |
| [NOTES.md](file:///home/markov/coding/claude/legacy/re/winrar/NOTES.md) | `.raw/captured/b81f513de31cff4828d574dc6f80ef8e6cf5166081692ba7e16d664b852cc0cb.md` |
| [tools/patch_nag.py](file:///home/markov/coding/claude/legacy/re/winrar/tools/patch_nag.py) | `.raw/captured/345df75202eb2e2dda708779e08f3576b50f0c0f96415d7ffbcac3803535d8ec.py` |
| [tools/test_nag.sh](file:///home/markov/coding/claude/legacy/re/winrar/tools/test_nag.sh) | `.raw/captured/31c1bf27bdbb254c75fe35125855ccac04dd94471bcf59a3d38bbc83b2906a1b.sh` |

Checked on this PC on 2026-12-29, outside the sources: both checksums are right, and the two programs differ in exactly the 3 bytes listed.
