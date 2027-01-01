---
type: concept
title: Project workflow
status: mature
created: 2026-12-14
updated: 2026-12-27
tags:
  - claude-code
  - workflow
  - projects
sources:
  - "[[Project workflow files]]"
---

# Project workflow

How a project with Claude Code goes from an idea to a finished, documented folder. Every project follows the same steps, so any new session can see what exists, what state it is in, and what to do next.

> [!success] Status
> In use since December 2026. `proj` was the first project started this way.

## Why

Projects used to be managed ad hoc. There was no list of them, and nothing showed their state. Their folders were sorted into groups, so each regrouping broke links, configs and scripts.

Three decisions fixed that:

- **A project's folder never moves.** All projects sit side by side in `$CLAUDE_PROJECTS`. The group is a label, not a folder.
- **A registry lists them.** [[proj]] reads and changes it.
- **The registry holds only what the folders can't tell,** such as status and purpose. Git state is looked up each time, so it can't be out of date.

## The steps

| Step | What happens | Who starts it |
|---|---|---|
| 1. Brief | `KICKOFF.md` is written and the project is registered as `pending` | You or any session |
| 2. Kickoff | The tasks are settled, then work begins | You, with `/kickoff` |
| 3. Work | Later decisions go in the project's own docs, not in the brief | |
| 4. Wrapup | Clean up, document, commit, update the registry | You, with `/wrapup` |

Claude never starts a kickoff or wrapup by itself. Both run in a session started in the project's folder.

### 1. The brief

The brief lets a fresh session take over without the conversation that led to it. It says:

- what you want, and why
- what is **already decided**, so that it isn't asked again
- what is **only suggested** by Claude, and still needs your yes
- facts that were checked, with the date
- what is not part of the task
- what "done" means, as things that can be checked

Keeping decisions and suggestions apart is the most useful part. Otherwise the next session takes Claude's ideas for your orders.

```bash
proj add my-project --status pending --summary "What it is for"
```

### 2. Kickoff

Claude sums up the project, restates each task with what "done" looks like, and confirms the tasks, the limits and the open choices with you. **It changes nothing before that is settled.** Then it creates the git repo if there is none, sets the project to `active`, and begins.

### 4. Wrapup

It runs whether or not the tasks succeeded:

1. Record the outcome of each task, and facts about the session, in `NOTES.md`.
2. Remove what can be rebuilt, such as build output and caches.
3. Put useful programs on PATH, and list them in `NOTES.md` with how to rebuild them.
4. Commit everything the session changed. Changes from elsewhere are listed and left alone.
5. Run `proj check`, and ask you for the new status.
6. Offer a post for the [[Blog]], if the project is worth one.
7. End with the outcome and the next step.

Typing `/wrapup` is your yes to cleaning and committing. It is not a yes to pushing, throwing away someone's changes, or changing the status.

If work goes on later, a second wrapup covers only what is new.

## Type and status

| Field | Values |
|---|---|
| Status: how far it is | `pending`, `active`, `paused`, `done`, `archived` |
| Type: which rules apply | `current`, `legacy` (older than these rules, and left as it is), `archived` |

Older projects were not converted. Marking them `legacy` keeps them findable without the work. Archiving changes only the status and type. The folder stays.

## Where things are written down

| What | Where |
|---|---|
| The task, as first given | `KICKOFF.md` in the project |
| What was done, and useful programs | `NOTES.md` in the project |
| How to use it | `README.md` in the project |
| Notes for a whole group | `~/coding/claude/groups/<group>.md` |
| All projects and their status | The registry, through [[proj]] |

## Where it is on disk

- The full rules: [PROJECT-TEMPLATE.md](file:///home/markov/coding/claude/PROJECT-TEMPLATE.md)
- The registry: [projects.toml](file:///home/markov/coding/claude/projects.toml)
- The two commands: [kickoff](file:///home/markov/.claude/skills/kickoff) and [wrapup](file:///home/markov/.claude/skills/wrapup)
