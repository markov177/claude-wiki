#!/usr/bin/env python3
"""Turn a Claude Code session into a short, readable conversation.

usage: clean_transcript.py SESSION.jsonl OUTPUT.md

Keeps what the user wrote, Claude's answers and plans, and Claude's questions with
their answers. Leaves out commands, their output, and text added by the app.
"""
import json, re, sys
from datetime import datetime
from pathlib import Path

APP_TAGS = re.compile(r"<(system-reminder|task-notification|local-command-\w+|bash-std\w+|ide_\w+|orca_context|side-sessions-event|agent-message|command-message)\b.*?</\1>", re.S)
COMMAND = re.compile(r"<command-name>/?(.*?)</command-name>\s*(?:<command-args>(.*?)</command-args>)?", re.S)
APP_TEXT = ("Base directory for this skill:", "Caveat: The messages below", "[Request interrupted", "[Image: ", "This session is being continued from")

def text_of(content):
    if isinstance(content, str): return content
    return "\n".join("[image]" if p.get("type") == "image" else p.get("text", "") for p in content or [])

def from_user(text):
    text = COMMAND.sub(lambda m: f"/{m[1]} {m[2]}" if (m[2] or "").strip() else "", APP_TAGS.sub("", text))
    text = re.sub(r"<bash-input>(.*?)</bash-input>", r"! \1", text, flags=re.S).strip()
    return "" if text.startswith(APP_TEXT) else text

def messages(rows):
    """Yield (speaker, time, text) for everything worth keeping."""
    tools, seen = {}, set()
    for row in rows:
        kind, when, extra = row.get("type"), row.get("timestamp", ""), row.get("attachment") or {}
        by_app = row.get("isMeta") or row.get("isSidechain") or row.get("isCompactSummary") or (row.get("origin") or extra.get("origin") or {}).get("kind", "human") != "human"
        if row.get("uuid") in seen: continue
        if row.get("uuid"): seen.add(row["uuid"])
        # A message sent while Claude was working is stored as an attachment.
        if extra.get("type") == "queued_command" and not by_app and not extra.get("isMeta"):
            yield "You", when, from_user(text_of(extra.get("prompt")))
        if kind not in ("user", "assistant") or row.get("isSidechain") or row.get("isApiErrorMessage"): continue
        content = row["message"]["content"]
        for part in [{"type": "text", "text": content}] if isinstance(content, str) else content:
            what = part["type"]
            if what == "text" and kind == "assistant": yield "Claude", when, part["text"].strip()
            elif what in ("text", "image") and kind == "user" and not by_app: yield "You", when, from_user(text_of([part]))
            elif what == "tool_use":
                tools[part["id"]] = part["name"]
                if part["name"] == "ExitPlanMode": yield "Claude", when, "**Plan:**\n\n" + part["input"].get("plan", "")
            elif what == "tool_result":
                text = text_of(part.get("content"))
                said = re.search(r"the user said:\s*\n(.*)", text, re.S)
                if tools.get(part["tool_use_id"]) == "AskUserQuestion": yield "Claude", when, "**Question, with the answer:**\n\n" + text
                elif said and re.search(r"doesn't want|rejected", text[:200]): yield "You", when, "(Stopped Claude) " + said[1].strip()

def main():
    if len(sys.argv) != 3 or not sys.argv[1].endswith(".jsonl"): sys.exit(__doc__)
    source, output = Path(sys.argv[1]), Path(sys.argv[2])
    rows = [json.loads(line) for line in source.read_text(errors="replace").splitlines() if line.startswith("{") and line.endswith("}")]
    kept = [(who, datetime.fromisoformat(when).astimezone(), text) for who, when, text in messages(rows) if text]
    if not kept: sys.exit(f"{source}: no messages found")
    moved = [r["relocatedCwd"] for r in rows if r.get("relocatedCwd")]
    folder = (moved[-1:] or [r["cwd"] for r in rows if r.get("cwd")] or ["unknown"])[0]
    lines = [f"# {output.stem}", "", f"- Session: {source.stem}", f"- Folder: {folder}", f"- Dates: {kept[0][1]:%Y-%m-%d} to {kept[-1][1]:%Y-%m-%d}", ""]
    number, last = 0, None
    for who, when, text in kept:
        if who == "You" or who != last:
            number += 1
            lines += [f"## #{number} {who} · {when:%Y-%m-%d %H:%M}", ""]
        lines += [text, ""]
        last = who
    output.write_text(re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", "\n".join(lines)))
    print(f"{output}: {source.stat().st_size:,} -> {output.stat().st_size:,} bytes")

if __name__ == "__main__": main()
