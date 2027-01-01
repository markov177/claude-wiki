---
type: entity
title: Windows 11 VM
status: mature
created: 2026-12-09
updated: 2026-12-29
tags:
  - windows
  - vm
  - libvirt
sources:
  - "[[win11 notes]]"
---

# Windows 11 VM

The Windows 11 virtual machine on this PC. It is there for the things that need real Windows, and is run from Linux. Its libvirt name is `win11`.

> [!success] Status, 2026-12-29
> Working, and normally shut down when not in use.

## Starting and stopping

```bash
virsh -c qemu:///system net-start network-NAT     # its network doesn't start by itself
virsh -c qemu:///system start win11
vm status                                         # can it be used yet?
```

- **Before shutting Windows down, run `wsl --shutdown` in it** if WSL was used. One shutdown hung without that. If it does hang: `virsh -c qemu:///system destroy win11`.
- **Restarting Windows doesn't apply changes to the VM's definition.** Shut it down fully, then start it.

To run something in it, see [[Running Windows programs from Linux]].

## What it is

| | |
|---|---|
| Windows | 11 IoT Enterprise LTSC, user `markov` |
| Size | 16 virtual CPUs, 16 GB of memory |
| Disk | A whole physical SSD, not an image file |
| Shared folder | `~/windoze` on Linux is `Z:` in Windows |
| Also installed | Hyper-V and WSL, with Arch Linux |

- **The shared folder is writable from Windows.** Programs in the VM can change or delete anything in `~/windoze`, but can't reach the rest of the home folder.
- **Memory gets tight** while the VM runs, because it takes 16 GB of the PC's memory.

## Changing the definition

Always start from the current one:

```bash
virsh -c qemu:///system dumpxml --inactive win11 > win11.xml
```

Don't use the two `.xml` files in the `wsl` project. They are from before the shared folder was narrowed, and would share the whole home folder again.

## Problems that were solved

- **`Z:` made Explorer hang.** See [[virtiofsd crash]].
- **WSL said that nested virtualization isn't supported.** See [[Nested virtualization in WSL]].
- **The internet came and went for minutes at a time.** Windows was fine. The PC is connected to the router by both Ethernet and Wi-Fi, and its Wi-Fi also answered for the Ethernet address. Replies that arrived over Wi-Fi never reached the VM. Two settings in `/etc/sysctl.d/90-arp-two-nics.conf` are meant to stop that:

  ```
  net.ipv4.conf.all.arp_ignore = 1
  net.ipv4.conf.all.arp_announce = 2
  ```

  In 48 checks before the fix, every reply over Ethernet arrived and every one over Wi-Fi was lost. Afterwards, a four-minute test had no losses. If the problem returns, first check that both settings are still active.

## Where it is on disk

- Projects: [projects/win11](file:///home/markov/coding/claude/projects/win11), with `wsl`, `qemu` and `vmtest`
- What every Claude session reads first: [ENVIRONMENT.md](file:///home/markov/coding/claude/projects/win11/wsl/ENVIRONMENT.md)
- Handover of 2026-12-25: [HANDOFF.md](file:///home/markov/coding/claude/projects/win11/HANDOFF.md)
