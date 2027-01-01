# claude-wiki

An Obsidian wiki of markov's tools and what was learned, made with the claude-obsidian
plugin. These rules add to its skills, above all `wiki-ingest`, and go before them.

`wiki/index.md` lists the pages, `wiki/log.md` the batches, and `wiki/hot.md` has the short
version. What waits in `inbox/` is whatever `.raw/.manifest.json` doesn't have yet.

The repo is public (`markov177/claude-wiki` on GitHub). `.raw/` and `inbox/` are not in it.
`site/build.sh` builds the website from `wiki/`.

A new rule for the wiki goes in this file, not in a file outside the repo.

## What goes on the pages

- The wiki is for markov's own documentation and understanding. Pages are for tools,
  techniques and lessons, not for the games or programs they were tried on.
- This is older work, and the environment has changed since. Describe things as they are
  meant to work. Put anything out of step in `~/coding/claude/handoffs/claude-wiki-fixes.md` and
  not on the pages.
- Keep keys in. No redacting, no warnings.
- In cloned repos, only markov's own notes count, not upstream's docs.
- Date a page by its content, not by the day it was added. `created` is the day the work
  started, and `updated` the day the work or its facts last changed, including later checks
  that are on the page. Commits that only move or rename things don't count. Take the
  dates from the session or the project's git log. A source page has the dates of its
  material. Only `index`, `log`, `hot` and `overview`, and the ledgers, keep the day of
  the change.
- The earlier brief and plan for this wiki were bad. Don't use them.
- Page style: what it is, a status box, how to use it, what was tested, where it is on
  disk. Plain, short sentences.

## How a batch goes

1. `/claude-obsidian:wiki-ingest`. Look in `inbox/` for what isn't in `.raw/.manifest.json`.
2. Look for Wine folders (`dosdevices`) and links to `/`. They stop Obsidian from
   loading the vault. Build output may be removed from the inbox copies, after checking
   that the original still exists.
3. Read the notes in full. Read code only where a page needs it, and don't print whole
   scripts: that is what fills the context. Compare with the originals and check facts that matter.
4. Draft outside the vault, build one bundle, rehearse, and show a short summary.
   `~/coding/claude/work/wiki/` has a `batch-*` folder for each batch, with a `build.py`
   (makes the bundle) and a `check.sh` (rehearses it on a temporary copy). Copy and adapt
   those of the newest one that had sources.
5. Write only after a yes. Then run lint.
6. Clear the ingested files from `inbox/`, markov's own as well as your copies, after
   checking that each has an identical copy in `.raw/captured/`. Keep `.gitkeep`.

## When markov only names a project

Gather the sources yourself and put them in `inbox/`:

1. **Find the project** with `proj path NAME`, or look in `~/coding/claude/projects`,
   `~/coding/claude/legacy` and `~/coding/repos`. It may be unregistered or deleted.
2. **See whose it is** with `git remote -v` and `git log`.
   - markov's own: copy the notes (`README.md`, `NOTES.md`, `KICKOFF.md`, `docs/`), not
     the whole repo.
   - Someone else's: copy nothing from it. If markov wrote notes in it, take only those.
     The main source is markov's session about it. If a copy of the repo is in `inbox/`,
     remove it, after checking that the original exists and the copy holds nothing extra.
3. **Find the sessions** in `~/.claude/projects/`. The folder name is the project's path
   with `/` and `.` turned into `-`. If the project has moved, look under its old path, or
   search the `.jsonl` files for its name. Those names start with `-`, so write `./` before
   them in commands. Several files can be the same session: a side chat starts as a copy of
   the main one. Compare them and use the fullest.
4. **Clean each session** into `inbox/NAME transcript.md`, as described under
   "Transcripts". Don't call it "NAME session": that is the name of the source page, and two files
   with one name make links ambiguous.
5. **Choose the topic:** the technique or lesson that is useful again, not the program it
   was tried on. Say which topic you chose in the summary. Ask only if it is really unclear.

Then carry on as under "How a batch goes".

## Transcripts: clean them before reading

When a source is a raw Claude Code session (`.jsonl`) or an Orca export of one, don't read
the raw file. Clean it first, and use the result as the source:

    python3 ~/coding/claude/work/wiki/clean_transcript.py SESSION "inbox/NAME transcript.md"

It keeps what markov wrote, Claude's answers, and questions with their answers. It leaves
out commands and their output. Go back for those only if a page needs something the
conversation doesn't have, such as the text of a file that no longer exists. Write that to
a file outside the vault with `--with command,output`, and search it instead of reading it all.
