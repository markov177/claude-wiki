---
type: entity
title: MathJax Preview
status: developing
created: 2026-12-29
updated: 2026-12-29
tags:
  - linux
  - rust
  - math
  - vibecoding
  - tool
sources:
  - "[[mathjax-preview repo]]"
---

# MathJax Preview

A Linux editor for Markdown with TeX math. You type on the left, and the right side shows the result as you type, the way Math.StackExchange does. It is one program that works offline.

> [!success] Status
> The editor works. PDF export is planned.

## Using it

```bash
cd ~/coding/claude/projects/mathjax-preview
./target/release/mathjax-preview notes.md     # without a file, it opens a sample
cargo build --release                         # rebuild
```

The first build takes a few minutes, because it downloads and compiles wxWidgets. The README lists the Arch packages it needs, and how to install the program for your user.

| You type | You get |
|---|---|
| `$...$` or `\(...\)` | Math in the line |
| `$$...$$` or `\[...\]` | Math on its own line |
| `\begin{align} ... \end{align}` | The same, for any environment |
| `\$` | A dollar sign |

A formula can't continue past a blank line. Math inside code is left alone.

## If something goes wrong

- **The preview stays blank,** often with an NVIDIA card: start it with `WEBKIT_DISABLE_DMABUF_RENDERER=1`.
- **The build fails on `SDL_LockAudioStream`:** wxWidgets uses SDL3, but its Rust binding only links SDL2. `build.rs` works around that, if `pkg-config --modversion sdl3` prints a version.

## How it works

It is written in Rust with wxWidgets. The preview is a small web page, and MathJax is built into the program.

Two ideas in it are worth reusing:

- **Take the math out before Markdown runs.** Otherwise Markdown changes the `_`, `*` and `\\` in formulas. Each formula is swapped for a placeholder and put back at the end. This also gets it safely past the step that removes dangerous HTML.
- **Draw out of sight, then swap.** New content is typeset in a hidden copy of the page, so you never see raw TeX flicker.

## Planned: pages and PDF

`KICKOFF.md` is a complete brief for this. It compares four ways and recommends the first:

| Way | For | Against |
|---|---|---|
| Print from the built-in browser engine | The PDF matches the preview, and nothing new is needed | No page numbers or headers |
| The same, with Paged.js | Page numbers, and a page view in the editor | Slower, and less tested in this engine |
| WeasyPrint | The best page layout of the web-based ways | Needs Python, and may look different from the preview |
| Typst | Closest to LaTeX | By far the most work |

It starts with a test of what the browser engine can really do, before any code for the app.

## Where it is on disk

- Project: [projects/mathjax-preview](file:///home/markov/coding/claude/projects/mathjax-preview)
- The PDF brief: [KICKOFF.md](file:///home/markov/coding/claude/projects/mathjax-preview/KICKOFF.md)
