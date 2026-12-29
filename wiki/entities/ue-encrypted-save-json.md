---
type: entity
title: ue-encrypted-save-json
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - modding
  - save-files
  - claude-skill
sources:
  - "[[pbzsav repo]]"
---

# ue-encrypted-save-json

A Claude Code skill that converts encrypted game saves to JSON and back. It is the general version of [[pbzsav]]: a small JSON file, called a profile, describes how one game lays out its saves, and the script `savejson.py` does the rest.

> [!success] Status, 2026-12-29
> Installed as a skill. Its self-test passed all 5 cases that day. The test uses made-up saves; the Phantom Blade Zero profile isn't one of them.

## When it fits

- The save is made of blocks sealed with AES-GCM, an encryption that also detects a wrong key.
- The contents are JSON, either plain or compressed with zlib or Oodle.
- You have the key. The skill tells Claude not to go looking for it.

It isn't for ordinary Unreal saves, which begin with `GVAS`. Use a tool such as uesave for those.

## Using it

```bash
SJ=~/.claude/skills/ue-encrypted-save-json/scripts/savejson.py
python3 -I $SJ probe     SAVE                                  # what is this file? No key needed
python3 -I $SJ info      SAVE -p pbzs_v3 --key-file KEYFILE    # list the slots
python3 -I $SJ to-json   SAVE OUT.json -p pbzs_v3 --key-file KEYFILE
python3 -I $SJ from-json IN.json NEW.sav --key-file KEYFILE
```

You can also pass the key with `--key HEX`. Before writing a save, `from-json` reads its own result back and stops if any slot differs. Whether the game accepts the save can only be tested in the game.

## An unknown save

1. Run `probe`. It reports the first bytes, how random the data looks, and any repeating block start.
2. Search the web for the game's name with those first bytes. That is how the [[Phantom Blade Zero save format]] was identified.
3. Copy the closest profile, adjust it, and try `info`.
4. If a key you trust is rejected, the layout is wrong. Try the order of tag and data first, then the length of the block start.

The full profile reference is in [SKILL.md](file:///home/markov/coding/claude/legacy/unreal/pbzsav/ue-encrypted-save-json/SKILL.md).

## Limits

- Slots can't be added or renamed.
- Other encryption, such as AES-CBC or ChaCha, needs changes to the code.

## Where it is on disk

- Skill: [legacy/unreal/pbzsav/ue-encrypted-save-json](file:///home/markov/coding/claude/legacy/unreal/pbzsav/ue-encrypted-save-json), linked from `~/.claude/skills/`
- Self-test: `scripts/selftest.py`
