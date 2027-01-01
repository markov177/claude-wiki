---
type: concept
title: Nested virtualization in WSL
status: mature
created: 2026-12-11
updated: 2026-12-12
tags:
  - windows
  - wsl
  - kvm
  - kernel
sources:
  - "[[win11 notes]]"
---

# Nested virtualization in WSL

How to get KVM working inside WSL, when WSL itself runs in the [[Windows 11 VM]]. That is a virtual machine in a virtual machine in a virtual machine. It applies to AMD processors.

## The problem

WSL said "Nested virtualization is not supported on this machine", although everything was switched on.

Windows only offers nested virtualization if the processor has a feature called DecodeAssists. The real processor has it, but KVM on Linux doesn't pass it on to a VM. No setting in Windows or libvirt changes that. KVM itself has to be patched.

## The fix

A series of [patches by Tina Zhang](https://www.mail-archive.com/linux-kernel@vger.kernel.org/msg2658959.html) adds it. They were not in the Linux kernel on 2026-12-12, so a DKMS package applies them. DKMS rebuilds a module for each new kernel.

You need root for this:

```
sudo cp -r ~/coding/claude/projects/win11/wsl/dkms/kvm-decodeassists /usr/src/kvm-decodeassists-v8
sudo dkms install kvm-decodeassists/v8
```

Then stop all VMs and reboot, or reload the module with `sudo modprobe -r kvm_amd kvm && sudo modprobe kvm_amd`.

With it, `/dev/kvm` worked in WSL on 2026-12-12, on kernel 7.3.8.

## Is it active?

| Check | Good answer |
|---|---|
| `dkms status` | `kvm-decodeassists/v8` is `installed` for the running kernel |
| `modinfo -n kvm_amd` | A path with `updates` in it |
| `vm wsl grep -c -w svm /proc/cpuinfo` | More than 0 |

## After a kernel update

- The build needs the internet, because it fetches the matching KVM source for each kernel.
- If the patches no longer fit, the build fails and the normal module stays in use. Only nested virtualization is lost.
- If the kernel already has the fix, the build says so. Then remove the package:

```
sudo dkms remove kvm-decodeassists/v8 --all && sudo rm -r /usr/src/kvm-decodeassists-v8
```

## How the cause was found

The virtual processor's features were read one by one from QEMU. All were there except `decodeassists`. A comment on a [QEMU issue](https://gitlab.com/qemu-project/qemu/-/work_items/3177) with the same symptom then led to the patches.

The details are in [README.md](file:///home/markov/coding/claude/projects/win11/wsl/README.md).
