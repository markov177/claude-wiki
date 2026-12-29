---
type: entity
title: proj
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - claude-code
  - python
  - projects
  - tool
sources:
  - "[[Project workflow files]]"
---

# proj

A command that lists your projects, shows their state and runs their programs. It is the tool behind the [[Project workflow]].

> [!success] Status
> Works. A version with a full-screen interface is planned.

## Using it

```bash
proj list                        # current projects, with their git state
proj list --all                  # older and archived ones too
proj show NAME                   # one project
proj show NAME --brief           # its brief
cd "$(proj path NAME)"           # go to its folder
proj run NAME [ARGUMENTS]        # start its program
proj check                       # find problems

proj add NAME --status pending --summary "..."
proj set NAME status=done        # an empty value removes the field
```

`proj help COMMAND` explains one command. Tab completes commands, project names and values. `list`, `show`, `path` and `check` also take `--json`.

**It is safe to use.** `proj` never commits, pushes, moves or deletes anything. `add` and `set` change only the registry, one entry at a time, and keep your comments. A program started with `run` can do anything, of course.

## The registry

`projects.toml` has one short entry per project, and you can edit it by hand:

```toml
[my-project]
type    = "current"
group   = "win11"
status  = "active"
summary = "What it is for"
```

`path` is needed only for a project outside `$CLAUDE_PROJECTS`. Everything else is read from the folders each time:

- **repo**: `local` (no remote), `mine`, `fork` or `clone` (someone else's)
- **unpushed**: commits that no remote has
- **brief**: the first of `KICKOFF.md`, `NOTES.md` and `README.md`

## Running a project's program

`proj run NAME` starts the entry with that name in `~/coding/claude/bin`. The entry is one of these:

- **A copy of the program,** if the project is one file that works alone. Copy it again after a change.
- **A launcher,** a short script that starts the program in the project's folder. Use it for several programs, or for one that needs files beside it. The originals are in the `launchers` folder of `proj`.

A link also works, but it breaks when the program moves.

## What check finds

- **Problems:** folders that aren't registered, registered folders that are missing, broken links, and outdated copies in `bin/`.
- **Warnings:** current projects without a git repo, and code that contains a fixed path to the workspace. Use `$CLAUDE_PROJECTS/<name>` or `proj path <name>` there instead.

## Planned

`KICKOFF-TUI.md` is a brief for `proj tui`, a full-screen view of the project list. What it should show and do is still open.

## Where it is on disk

- Project: [projects/proj](file:///home/markov/coding/claude/projects/proj). One Python file, without other packages.
- Details: [README.md](file:///home/markov/coding/claude/projects/proj/README.md)
- The registry: [projects.toml](file:///home/markov/coding/claude/projects.toml)
