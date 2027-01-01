---
type: concept
title: Android phone and PC
status: mature
created: 2026-12-27
updated: 2026-12-28
tags:
  - android
  - linux
  - mcp
  - tailscale
  - claude-code
sources:
  - "[[Phone sessions]]"
---

# Android phone and PC

How to use an Android phone from a Linux PC: see its notifications, control its screen, and let Claude do things on it. No single tool does all of this well, so each has its own job.

> [!success] Status
> Set up on 2026-12-27 and 28 with a Moto G 5G (Android 13). KDE Connect, Pinky and `android-phone` were tested at home. Not tried yet: reaching the phone from outside over mobile data, and using scrcpy together with Claude.

## Which tool for what

| You want to | Use | Connection |
|---|---|---|
| See notifications and text message codes on the PC | KDE Connect | Same network |
| Let Claude do something while you watch and approve | Pinky | USB cable |
| Let Claude reach the phone without a cable | `android-phone` | Tailscale |
| See and control the phone yourself | Pinky, or scrcpy | USB cable |

**Claude uses Pinky first,** and `android-phone` only for what Pinky can't do. Pinky asks before risky steps, and you can take over. `android-phone` doesn't ask by itself. The two shouldn't control the phone at the same time.

## Everyday use

```bash
pinkyctl                                  # open Pinky: phones, approvals, settings
cd ~/claude-workspaces/phone && claude    # then say what you want done
scrcpy --stay-awake                       # only the screen, without Claude
```

Unlock the phone first. Claude can't get past the lock screen.

## KDE Connect: notifications

Install it on both devices and pair them. Both must show the same key. On the phone, give it access to notifications. The other permissions can stay off.

- A test notification arrived on the PC. A real login code wasn't tried.
- **Codes from authenticator apps don't arrive,** because those apps don't send them as notifications.
- If notifications stop while the phone is idle, set KDE Connect's battery use to Unrestricted.

## android-phone: Claude without a cable

This is an app on the phone, [Android Remote Control](https://github.com/danielealbano/android-remote-control-mcp), that works as an MCP server. MCP is how Claude uses outside tools. The app needs Android 13 or newer, and access to the screen (Android's accessibility service) and to notifications.

At first it was reached through the USB cable, with `adb forward`. That was lost each time the phone was unplugged. This setup lasts:

1. **Tailscale on both devices,** signed in to the same account. It is a private network between your own devices and gives each a fixed address.
2. **The app listens only on the phone's Tailscale address.** Other devices on the Wi-Fi can't reach it, and a token is needed as well.
3. **Always-on VPN** is on for Tailscale, in Android's settings. Leave "Block connections without VPN" off, or the phone loses internet whenever Tailscale stops.
4. **Start on boot** is on in the app. This was tested with a restart.
5. **`moto-link`,** a small service on the PC, starts the app's server whenever the phone is plugged in.

If Tailscale is off on either device, `android-phone` doesn't work, even with the cable.

**If it doesn't connect:** check `tailscale status` on the PC, then that the server is started in the app, then reconnect with `/mcp` in Claude Code.

## Choices, and why

- **Tailscale instead of the app's own tunnel:** that tunnel refuses phones with an unlocked bootloader.
- **Tailscale instead of Headscale:** Headscale is the same thing with your own server, which has to be public and maintained.
- **No ADB over the network:** it gives far deeper control than the app, and is open on every Wi-Fi the phone joins. So Pinky stays on the cable.
- **No Tailscale Funnel:** it opens a service to the whole internet, which isn't needed between your own devices.
- **No codes through Claude:** Pinky hides one-time codes from it on purpose.

## If a phone keeps disconnecting

"Check your charger connection" on the phone, together with `error -71` in the kernel log, means a bad cable or port. It isn't a missing udev rule. A port directly on the back of the PC solved it. The front ports of this case are unreliable.

## Limits

- **Banking apps** may refuse to run while an accessibility service is on. Turn it off while you use them.
- **Old phones:** the Samsung A50 has Android 11, so `android-phone` can't be installed. Pinky works on it.
- **Unlocking a bootloader:** the US version of the A50 doesn't offer it. There is a [brief](file:///home/markov/claude-workspaces/phone/briefs/a50-bootloader.md) for one more try from 2027-01-04.

## Where it is on disk

- Folder for phone sessions: [phone](file:///home/markov/claude-workspaces/phone). Its `CLAUDE.md` says what Claude must ask about first.
- The service: [link/moto-link.sh](file:///home/markov/claude-workspaces/phone/link/moto-link.sh)
- Tailscale can also help with a relative's Windows PC. Those steps are in [notes-phone.MD](file:///home/markov/claude-workspaces/phone/notes-phone.MD), and haven't been tried from start to end.
