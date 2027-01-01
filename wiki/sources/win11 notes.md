---
type: source
title: win11 notes
status: active
created: 2026-12-09
updated: 2026-12-27
tags:
  - source
  - windows
  - vm
source_type: document
authority: primary
---

# win11 notes

Our notes and tools for the [[Windows 11 VM]], from three repos: `wsl` (`9803667`), `qemu` (`7113be5`) and `vmtest` (`e72eb55`). They cover 2026-12-09 to 2026-12-27.

All the files below were read in full. Left out: the program that `vmrun.sh` runs inside Windows, the kernel patches, the tests and the old VM definitions.

> [!note] The shared folder
> Several of these files say that the whole home folder is shared with Windows. That was narrowed to `~/windoze`, as confirmed on 2026-12-29.

| Original | Copy in the vault |
|---|---|
| [HANDOFF.md](file:///home/markov/coding/claude/projects/win11/HANDOFF.md) | `.raw/captured/c8a0ada86b2dd57d8628a090a0b57c3a700294b77bbf8c59d194920c413178f0.md` |
| [README.md](file:///home/markov/coding/claude/projects/win11/README.md) | `.raw/captured/8a48cdbf3605baf30809ae01e2d7bd7cee1658a3fc8d72445cc1122100f4fa98.md` |
| [wsl/ENVIRONMENT.md](file:///home/markov/coding/claude/projects/win11/wsl/ENVIRONMENT.md) | `.raw/captured/7c8a3e3afe285ab1bd44509fd38caf3b7cadf172b1ffc4dfb17b6e10b3141821.md` |
| [wsl/README.md](file:///home/markov/coding/claude/projects/win11/wsl/README.md) | `.raw/captured/1c8e7926fdd9c8c8cc6d49181675bd0f5eacef81ff26be838e69a81d0739d7fa.md` |
| [wsl/tools/vm](file:///home/markov/coding/claude/projects/win11/wsl/tools/vm) | `.raw/captured/3c67a1dfdb1f9f3dc21d73e4160cbfda84c11eb59f702144fc959a630532f6cb.txt` |
| [wsl/tools/vm-setup.sh](file:///home/markov/coding/claude/projects/win11/wsl/tools/vm-setup.sh) | `.raw/captured/0ed5cd5f9f19c3820e99fa0d5fc92c1a72529fb6d9462d06d2a32be8451baf7e.sh` |
| [wsl/tools/gexec.sh](file:///home/markov/coding/claude/projects/win11/wsl/tools/gexec.sh) | `.raw/captured/1d3211e5e3068675b99200cf0fee6d59d0f2745cf945a884337fd97201cf560c.sh` |
| [wsl/dkms/kvm-decodeassists/dkms.conf](file:///home/markov/coding/claude/projects/win11/wsl/dkms/kvm-decodeassists/dkms.conf) | `.raw/captured/20b155973dc2c2f8e68da4c4085fc329361f18e64db2219c298ab38e7e862d5a.conf` |
| [wsl/dkms/kvm-decodeassists/dkms-build.sh](file:///home/markov/coding/claude/projects/win11/wsl/dkms/kvm-decodeassists/dkms-build.sh) | `.raw/captured/963cff68f4397435a1daa014c2db9d7544c7a3287572b59825dfb0de161a9573.sh` |
| [qemu/README.md](file:///home/markov/coding/claude/projects/win11/qemu/README.md) | `.raw/captured/efdb5d54f7cc867213634ac9855b7ace06a33fe52fe8c45d76143df5a2971a8c.md` |
| [qemu/patches/virtiofsd-1.15.0-lookup-einval.patch](file:///home/markov/coding/claude/projects/win11/qemu/patches/virtiofsd-1.15.0-lookup-einval.patch) | `.raw/captured/1f04b36be0882066892131a9ff3fe72a2908b1ef7cf746e183ed8ffb4c9ba416.patch` |
| [qemu/tools/downgrade-virtiofsd.sh](file:///home/markov/coding/claude/projects/win11/qemu/tools/downgrade-virtiofsd.sh) | `.raw/captured/40943e66fa1c91cff358b6aac335221ffed8134f1c4c58efdc55623c9ea33a63.sh` |
| [qemu/tools/build-patched-virtiofsd.sh](file:///home/markov/coding/claude/projects/win11/qemu/tools/build-patched-virtiofsd.sh) | `.raw/captured/af663ee3ac51038af14374eb974d739af6f3e5f07ac800ef35f99fc3663092ef.sh` |
| [vmtest/README.md](file:///home/markov/coding/claude/projects/win11/vmtest/README.md) | `.raw/captured/e31ea7f16e437e81b07c5da7c8de0227122f4417973ecd7c1fb3cb143f861ee1.md` |
| [vmtest/ISSUES.md](file:///home/markov/coding/claude/projects/win11/vmtest/ISSUES.md) | `.raw/captured/5a6a5c1d5a9b6f15ea12113cf259baf7381cd933377d5c5585ffa0d5c3940827.md` |
| [vmtest/tools/vmrun.sh](file:///home/markov/coding/claude/projects/win11/vmtest/tools/vmrun.sh) | `.raw/captured/c985f9599b8ffd2f024ba271af037568883c74c17e59fd72c8d9ff76bff29b55.sh` |

Used in: [[Windows 11 VM]], [[Running Windows programs from Linux]], [[Nested virtualization in WSL]], [[virtiofsd crash]]
