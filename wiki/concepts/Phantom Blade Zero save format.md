---
type: concept
title: Phantom Blade Zero save format
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - unreal
  - reverse-engineering
  - save-files
sources:
  - "[[pbzsav repo]]"
---

# Phantom Blade Zero save format

How `PBZSaveGame.sav` is built, and how its key is found. [[pbzsav]] and [[ue-encrypted-save-json]] both rely on this.

The file is a set of named slots, such as `AutoSaveN` and `ManualSaveN`. Each slot is JSON, compressed with Oodle and then encrypted with AES-256-GCM.

## Layout

The format calls itself `PBZS`, version 3. Numbers are little-endian.

| Part | Contents |
|---|---|
| Header, 12 bytes | `PBZS`, version, flags, number of slots, size of the directory block |
| Directory block | A copy of the header, then a record for each slot: name, compression, flag, unpacked size, offset, block size |
| Slot blocks | One for each slot. Offsets count from the end of the directory block. |

Every block is `50 42 5A 53 01 01 00 00`, a 12-byte nonce, a 16-byte tag, then the encrypted data.

> [!warning] The tag comes before the data
> Most AES-GCM libraries expect it at the end. Without moving it, even the right key is rejected.

The compression value is 0 for none, 1 for zlib and 2 for Oodle. The game uses Oodle for every slot. The sources don't explain what the flag byte means; the tools just preserve it.

## The key

```
15a1fe0f55e0eb298e7c9461548351696a2a0700ed2d17ba1f871457e8f93e2d
```

This isn't the key that opens the game's `.pak` files. The save key is built into `PBZ.exe`, and it is the same for everyone on that build:

1. Find the text `sealed but block is PLAINTEXT` in the exe, stored as UTF-16LE.
2. Skip 0 to 15 bytes of padding, then read 64 bytes.
3. XOR the first 32 bytes with the last 32. The result is the key.
4. Try it on the directory block. A wrong key always fails, so there is no doubt about the answer.

The finished key never appears in the exe, so searching for it directly finds nothing.

| Build | Where the 64 bytes start | Checked by |
|---|---|---|
| 26266538 | `0xC1C7B28` | The Chinese guide |
| Update 302256 | `0xC2392A8` | `find_key.py` on this PC, 2026-11-15 |

Both gave the same key. That is only two builds, so a later update could still change it. If it does, `find_key.py` finds the new one.

## How it was worked out

- **A dead end:** saveeditonline.com can convert these saves, but does it on its own server. There was no code to learn from.
- **The breakthrough:** a web search for `PBZS` found two community projects: the [container layout](https://github.com/fancydirty/phantom-blade-zero-save-format) in English, and a [full guide with the key method](https://github.com/Duucking/pbz-save-editing-guide) in Chinese.

The layout and the key method came from those projects. They were then checked against a real save and the local `PBZ.exe`.
