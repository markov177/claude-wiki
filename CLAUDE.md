# claude-wiki

## Transcripts: clean them before reading

This adds to the claude-obsidian skills, above all `wiki-ingest`. When a source is a raw
Claude Code session (`.jsonl`) or an Orca export of one, don't read the raw file. Clean it
first, and use the result as the source:

    python3 ~/coding/claude/work/wiki/clean_transcript.py SESSION "inbox/NAME transcript.md"

It keeps what markov wrote, Claude's answers, and questions with their answers. It leaves
out commands and their output. Go back for those only if a page needs something the
conversation doesn't have, such as the text of a file that no longer exists. Write that to
a file outside the vault with `--with command,output`, and search it instead of reading it all.

Once the source is captured in `.raw/`, delete the copy you made in `inbox/`.

## Everything else

How a batch goes, what markov wants on the pages, and how to gather sources when only a
project is named: `~/coding/claude/handoffs/claude-wiki.md`. Read it before adding anything.
