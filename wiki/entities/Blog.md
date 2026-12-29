---
type: entity
title: Blog
status: mature
created: 2026-12-29
updated: 2026-12-29
tags:
  - blog
  - jekyll
  - claude-code
  - workflow
sources:
  - "[[Blog files]]"
---

# Blog

[markov.is-a.dev](https://markov.is-a.dev) holds one post for each finished project. It is a timeline and technical record for yourself, not written to interest others. It is public all the same.

> [!success] Status
> In use since 2026-12-17.

## What a post says

Every recap follows the same template:

1. What the project is
2. Why it was made, taken from its first prompt or brief
3. How it works, with the role of each technology and how it came to be used
4. What you learned or would change, starting with your own rules and templates that caused trouble
5. How it ended

## How a post gets made

Near the end of `/wrapup`, Claude offers it (see [[Project workflow]]). Or you start it yourself:

```
/blog-wrapup ~/path/to/project
```

1. The skill collects facts from the project: its notes, git history and earlier sessions.
2. It creates the post from the template and writes a draft. What it can't find out is marked `TODO` instead of guessed.
3. It checks the draft for private things, such as your email address, full paths and private repos.
4. It checks that the draft shows up in the local preview, gives you the address, and stops.
5. You read it and ask for changes.
6. You have it committed and pushed. It is online a minute or two later.

The skill never commits or pushes. Until you have the draft committed, git doesn't keep its earlier versions.

The length follows the work: a few paragraphs for a small tool, a full write-up for a long project.

To write a post by hand, copy `_templates/project-recap.md` to `_posts/YYYY-MM-DD-name.md` and fill it in.

## Local preview

```bash
systemctl --user start markov-blog-preview      # also: stop, status, restart
```

It runs at <http://127.0.0.1:4000> and rebuilds when you save.

## The blog and this wiki

Both are for you. They answer different questions:

| | Blog | Wiki |
|---|---|---|
| Question | What did I do, when and why? | How does it work, and how do I use it? |
| One page is about | A project | A tool, a technique or a lesson |
| Over time | A post belongs to its date | Pages are kept up to date |
| Who can see it | Everyone | Everyone, since 2026-12-29 |

So a wiki page doesn't retell a project. It links to the post.

## Posts

| Date | Post | In this wiki |
|---|---|---|
| 2026-12-27 | [pmscan: rebuilding a program from its memory](https://markov.is-a.dev/2026/12/27/pmscan.html) | [[pmscan]] |
| 2026-12-23 | [How a .NET program detects changes to its own file](https://markov.is-a.dev/2026/12/23/self-check.html) | [[Executable self-check]] |
| 2026-12-23 | [Building this blog](https://markov.is-a.dev/2026/12/23/building-this-blog.html) | This page |
| 2026-12-17 | [Hello](https://markov.is-a.dev/2026/12/17/hello.html) | |

## How it is built

It is a [Jekyll](https://jekyllrb.com/docs/) site with the [hacker theme](https://github.com/pages-themes/hacker). GitHub Pages builds it on every push to `main`, so there is nothing to run. Don't touch the file `CNAME`: it connects the site to its address.

## Where it is on disk

- The blog: [markov177.github.io](file:///home/markov/coding/claude/legacy/markov177.github.io), with the posts in `_posts`
- The skill: [blog-wrapup](file:///home/markov/coding/claude/legacy/skills/blog-wrapup)
