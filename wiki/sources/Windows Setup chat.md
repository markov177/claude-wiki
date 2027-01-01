---
type: source
title: Windows Setup chat
status: active
created: 2026-04-29
updated: 2026-10-30
tags:
  - source
  - windows
source_type: conversation
authority: primary
---

# Windows Setup chat

A chat with Claude of 2026-04-29, about installing software during Windows Setup. It is the source for [[Installing software during Windows Setup]], together with a check of your own ISO, answer files and setup logs from October 2026.

The chat was read in full. It gives advice, and nothing in it was tested there.

| What | Copy in the vault |
|---|---|
| The chat, 18 messages | `.raw/captured/5328cf977eff7c5b6a9dc2cd7c779bc94368e00ef33778a850a130125ba1ddf2.md` |
| What your ISO and the logs show | `.raw/captured/e9e2bed8fca8a8b3d931db64fc3347e2f705998189fe120b37be321a4987293c.md` |

## Where the checks disagree with the chat

- The chat puts a folder `$$OEM$$` in the root of the ISO, with `$$1` in it. Your ISO has `sources\$OEM$\$1`, and the log shows that Windows copied files from there.
- The chat says that no network is needed if the script for winget is on the ISO. Earlier it says that the script downloads files when it runs.
- The chat lists `HKCU` policies for `SetupComplete.cmd`, and also says that the script runs as SYSTEM. Your answer files change the template for new users instead.

The options for silent installers and the registry keys of the firewall come from the chat and weren't checked.
