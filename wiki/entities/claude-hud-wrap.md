---
type: entity
title: claude-hud-wrap
status: mature
created: 2026-12-14
updated: 2026-12-29
tags:
  - claude-code
  - status-line
  - tool
sources:
  - "[[claude-hud-wrap repo]]"
---

# claude-hud-wrap

The status line below the Claude Code prompt. It runs the plugin [claude-hud](https://github.com/jarrodwatts/claude-hud) and then changes the parts that claude-hud has no setting for.

> [!success] Status, 2026-12-29
> In daily use, and working with claude-hud 0.23.0.

## What it changes

- **Project group:** line 1 shows the group after the project's name, such as `recomp (re)`.
- **Context:** `71k/500k 14%` instead of `14% (71k/500k)`, measured against your auto-compact window for the model in use.
- **Cache timer:** `Cache ● 42m`. Green from 10 minutes, yellow from 3, red below that, then `○ expired`.
- **Usage:** the reset times are removed.
- **Colours:** grey text gets one colour per line.
- **Duration:** shown with `⏳`.

## Changing a setting

Edit `config.jsonc` in the project folder and save. The status line picks it up on its next refresh, at most 60 seconds later. The file lists every setting with an explanation, and starts with a guide to which setting controls what on screen.

`/hud` with no words opens a pane with every setting. It saves at once and keeps the comments in the file. The pane is a small Claude Code mod in `mod/hud-tui/`.

`/hud <request>` asks Claude to make the change. That goes to claude-hud's own file, so open the pane afterwards to bring it into `config.jsonc`. Otherwise the next save there undoes it.

## If it looks wrong

- **A change disappeared after a claude-hud update:** each one is a text replacement on claude-hud's output. If that output changes, the replacement stops working without an error, and you see plain claude-hud. Check the patterns in `hud-wrap.mjs`.
- **"config.jsonc not applied":** the file has a mistake in it. The previous claude-hud settings stay in use.
- **Going back to plain claude-hud:** in `~/.claude/settings.json`, set the status line command to `'/usr/bin/node' '/home/markov/.claude/plugins/claude-hud/statusline.mjs'`.

To test it by hand:

```bash
cd ~/coding/claude/legacy/claude-hud-wrap
jq -r .stdin ~/.claude/plugins/claude-hud/heartbeat.json > test-input.json
node hud-wrap.mjs < test-input.json
```

## A lesson from it

Claude Code doesn't tell the status line how large your auto-compact window is. The first version used a fixed 500k, which was wrong for models with another limit. The wrapper now reads the limit from the settings files and checks it against the percentage Claude Code reports.

## Where it is on disk

- Project: [legacy/claude-hud-wrap](file:///home/markov/coding/claude/legacy/claude-hud-wrap)
- Settings: [config.jsonc](file:///home/markov/coding/claude/legacy/claude-hud-wrap/config.jsonc)
- What it does in full: [README.md](file:///home/markov/coding/claude/legacy/claude-hud-wrap/README.md)
