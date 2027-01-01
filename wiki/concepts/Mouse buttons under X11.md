---
type: concept
title: Mouse buttons under X11
status: mature
created: 2026-12-27
updated: 2026-12-28
tags:
  - linux
  - x11
  - xfce
  - mouse
  - keyboard
sources:
  - "[[g502-hub session]]"
---

# Mouse buttons under X11

How to make extra mouse buttons run any command on an XFCE desktop, without a program that has to keep running.

> [!success] Status
> Works on this machine with a wired Logitech G502 X, also after a reboot. Use of the buttons in Wine is untested.

## The idea

Each part does one small job, and remembers it by itself:

1. **The mouse** sends a key that no keyboard has, F13 to F24. This is stored in the mouse.
2. **X11** knows that key by its proper name.
3. **XFCE** runs a command when the key is pressed.

F13 to F24 are the best choice. Nothing else sends them, and they need no Ctrl, Alt or Super, which would get in the way in games.

## Setting it up

### 1. Store the keys in the mouse

Use a program that saves to the mouse's own memory (onboard mode), such as Logitech's G HUB in the [[Windows 11 VM]], or G502 Hub on Linux. The program isn't needed afterwards.

### 2. Give the keys their names

By default, X11 calls these keys something else: F13 is `XF86Tools`, and F14 to F16 are `XF86Launch5` to `XF86Launch7`. Some of the higher ones are the microphone and touchpad keys. One keyboard option makes all of them plain F13 to F24:

```
sudo localectl --no-convert set-x11-keymap us pc105 "" compose:ralt,fkeys:basic_13-24
```

The command replaces the whole keyboard setting. That is why it also names the layout and the Compose key. It takes effect at the next login.

To try it first:

```bash
setxkbmap -option fkeys:basic_13-24
```

This is lost at logout, and also when you plug the mouse in again.

### 3. Choose the commands

In XFCE, open Settings, Keyboard, Application Shortcuts, and add the command. When it asks for the key, press the mouse button.

- **Use the full path of a script.** XFCE is started before `~/.bashrc` is read, so it doesn't know all the folders that your terminal does.
- **For pipes, `&&`, `~` or variables,** use a script or `sh -c '...'`. XFCE doesn't run commands through a shell.

## In games under Wine

If XFCE has a shortcut for a key, Wine never sees that key. So keep some for the desktop and others for AutoHotkey, for example F13 to F16 and F17 to F20.

Wine's source code turns F13 to F24 into the same keys in Windows, but not the `XF86` names. Step 2 is needed here too.

## If a button does nothing

| Check | How |
|---|---|
| Is the keyboard option on? | `setxkbmap -query` should list `fkeys:basic_13-24` |
| Does the key arrive? | Run `xev` and press the button |
| Does XFCE have a shortcut for it? | Look in Application Shortcuts |
| Does another tool hold the mouse? | See below |

**Remapping tools can stay active after they are removed.** input-remapper's service kept running after the package was uninstalled, along with a virtual copy of the mouse's keyboard. Stop it, or restart the computer:

```
sudo pkill -f '[i]nput-remapper-service'
```

While a menu or some fullscreen games are open, shortcuts may not work.

## Ways that were less reliable

- **Combinations such as Ctrl+Alt+Super+1:** fine for the desktop, but the extra keys cause trouble with AutoHotkey in games.
- **xbindkeys:** one more program that has to be started at each login.
- **Macros in the mouse's own program:** they work only while that program runs.
