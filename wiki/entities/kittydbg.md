---
type: entity
title: kittydbg
status: developing
created: 2026-12-31
updated: 2026-12-31
tags:
  - reverse-engineering
  - gdb
  - lldb
  - pwndbg
  - kitty
  - tool
sources:
  - "[[kittydbg session]]"
---

# kittydbg

Shows the output of [pwndbg](https://github.com/pwndbg/pwndbg), an add-on for the debuggers gdb and lldb, in separate panes of the terminal kitty. Registers, stack, code and disassembly each get a fixed place, instead of scrolling by in one long list.

[kittydbg](https://github.com/k4lizen/kittydbg) is made by k4lizen. This page is about the copy on this machine, which has another layout, neater line breaks and support for lldb.

> [!success] Status
> The layout and the line breaks were used in gdb. Filling the stack pane, and the panes under lldb, were only tested without kitty.

## The layout

```
disassembly | source code
------------+------------
stack       | registers
------------|
gdb prompt  |
```

There is no pane for the backtrace. Type `bt` when you need it.

## Setting it up

1. In `~/.config/kitty/kitty.conf`:

```
allow_remote_control yes
enabled_layouts splits
```

Other layouts may be in the list too, but `splits` must be the active one when the debugger starts.

2. Close every kitty window and start kitty again.
3. For gdb, load kittydbg after pwndbg in `~/.gdbinit`:

```
source /usr/share/pwndbg/gdbinit.py
source /home/markov/coding/repos/kittydbg/gdbinit.py
```

## Using it

Start the debugger in a kitty window. The tab may have one other window at most, such as the output of a pwntools script.

```
gdb ./binary
pwndbg-lldb-kitty ./binary
```

The second command is for lldb, and takes the same arguments as `pwndbg-lldb`.

## What the copy adds

- **Headers stay in view:** each pane is filled up with blank lines, so its title is always on the top row. Older output is still there when you scroll up.
- **Line breaks at spaces only:** an arrow or an address is never cut in two. The next row starts below the column it belongs to:

```
RBP  0x7fffffffd620 —▸ 0x7fffffffd640 —▸ 0x7fffffffd768 —▸ 0x7fffffffdc0a ◂—
     '/home/markov/coding/re/exploit-education/phoenix/Phoenix/stack-four'
```

- **A full stack pane:** pwndbg folds repeated values into one row, which left the pane half empty. kittydbg now asks for twice as many entries as fit, and drops the rest.
- **Other defaults:** the CPU flags are shown, and the tip of the day is off.

The sizes are made for a full screen of 1920x1080. If you resize the window, the titles keep their old width.

## If it goes wrong

| What you see | Why, and what to do |
|---|---|
| `Remote control is disabled`, then a `JSONDecodeError` | kitty was started before the setting was added. It reads that setting only when it starts, so close all its windows. `kitten @ ls` prints JSON when it works |
| The same error in tmux or over ssh | `kitten @` can't reach kitty from there without `listen_on` in `kitty.conf` |
| `Too many windows open!` | The tab has more than two windows. Use a new tab |
| A title scrolls out of view | The output is taller than the pane. Lower the number in `cleanup_config()`, such as `context_disasm_lines` |
| The stack pane has room left | Many values were folded. Try `set telescope-skip-repeating-val off` |

## What was learned

**How the panes work.** Each pane runs only `cat`, to stay open. kittydbg looks up the pane's terminal in `/proc/PID/fd` and writes to it. pwndbg's `contextoutput` sends a section to a file, or to a function of your own. With a function you can change the text before it is shown, and all of the additions above work that way.

**pwndbg-lldb reads no startup file,** not even `~/.lldbinit`. To add something of your own, you need a launcher that starts pwndbg-lldb and runs your script right after pwndbg has loaded. Two things to know:

- pwndbg-lldb crashes if the program has any other name ([issue 3523](https://github.com/pwndbg/pwndbg/issues/3523)). The launcher sets `sys.argv[0]` to `pwndbg-lldb`.
- The setting `show-tips` is made later than in gdb. The launcher loads `pwndbg.dbg_mod.lldb.repl` first, so that the setting exists.

**One script serves both debuggers,** because it uses only pwndbg's own functions and none of gdb's.

## Where it is on disk

- The copy: [repos/kittydbg](file:///home/markov/coding/repos/kittydbg), on the branch `layout/source-pane`
- Layout and settings: [gdbinit.py](file:///home/markov/coding/repos/kittydbg/gdbinit.py)
- Launcher for lldb: [pwndbg-lldb-kitty](file:///home/markov/coding/repos/kittydbg/pwndbg-lldb-kitty), linked in `~/.local/bin`
