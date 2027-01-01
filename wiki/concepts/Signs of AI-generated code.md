---
type: concept
title: Signs of AI-generated code
status: mature
created: 2026-12-12
updated: 2026-12-13
tags:
  - vibecoding
  - code-review
sources:
  - "[[Vibecoding studies]]"
---

# Signs of AI-generated code

What a codebase looks like when someone describes what they want and accepts whatever the AI writes. This comes from a study of one open-source app, a control panel for Logitech devices, on 2026-12-13. It covers the design and the history, not whether the app works.

> [!note] Limits
> One app, by reading only. Nothing was built or run.

## What to look for

- **The history is a plan being carried out.** The roadmap appears minutes after the first commit, and names branches that don't exist yet. Nobody updates it once the plan is finished.
- **Parts that aren't connected.** The app promised support for every device, and had the interfaces and a device list for it. Nothing used them. Underneath, it was built around the author's own headset and mouse.
- **The same thing twice.** There were two separate versions of one protocol, written six days apart.
- **Nothing is removed.** Replaced code stays, with the compiler's warnings switched off.
- **Fallbacks that can't help.** If a notification failed, it tried a second way that depended on the same service.
- **Fixes for the symptom.** "Only two steps are shown" became a check for "two or fewer", not a fix for reading the wrong setting.
- **Whole layers replaced.** The interface was thrown out and rewritten in another framework on the second day.
- **Documentation that describes the code,** not what you can do with it.

## Why it happens

1. **Requests are answered one at a time.** Each answer works, but nothing makes them fit together. A person would notice the conflict when designing the data.
2. **The AI knows the words, not always the facts.** Here it knew where one table was in the mouse's memory, but not that the settings it needed were a few bytes earlier.
3. **A gap becomes another fallback,** instead of "I don't know how".
4. **Nobody asks for a deletion,** so nothing gets deleted.

## Using this on your own projects

This list is Claude's reading of the study, not part of it.

- Ask what a change makes unnecessary, and have it removed.
- Ask whether the project already has something that does this.
- When a fix adds a special case, ask for the cause first.
- Decide the data model yourself, before the first feature.

## For the next study

Stay with the big picture and short examples. Choose a program whose claims can be checked without special hardware.

The full study, with examples and the commands to repeat it, is in [ANALYSIS.md](file:///home/markov/coding/claude/legacy/vibecoding/logitech-hub-linux/ANALYSIS.md).
