---
type: concept
title: Installing software during Windows Setup
status: developing
created: 2026-04-29
updated: 2026-10-30
tags:
  - windows
  - how-to
sources:
  - "[[Windows Setup chat]]"
---

# Installing software during Windows Setup

How to put your own files on a Windows install ISO, and run commands during the installation or at the first logon.

> [!success] Status
> Copying the files, `SetupComplete.cmd` and the first-logon commands worked with Windows 11 IoT Enterprise LTSC on 2026-10-15. Installing winget this way is a plan that hasn't been tried.

## Where the files go

Everything goes into a folder named `$OEM$`, inside `sources` on the ISO:

```
ISO
├── autounattend.xml
└── sources
    └── $OEM$
        ├── $1
        │   └── setupStuff
        │       ├── winget-install.ps1
        │       └── Winhance.Installer.exe
        └── $$
            └── Setup
                └── Scripts
                    └── SetupComplete.cmd
```

| On the ISO | In Windows |
|---|---|
| `sources\$OEM$\$1\` | `C:\` |
| `sources\$OEM$\$$\` | `C:\Windows\` |

So the installers above end up in `C:\setupStuff`, ready for the first logon. That is enough for programs that you want to install by hand.

**The answer file** `autounattend.xml` tells Setup what to do without asking. It can also be on a second, small ISO. Then you can change it without building the large one again. Your answer files have `UseConfigurationSet` set to `true`. Whether `$OEM$` also works without that wasn't tested.

## When to run what

| | `SetupComplete.cmd` | `FirstLogonCommands` |
|---|---|---|
| When | After Setup, before the first logon | At the first logon |
| Runs as | SYSTEM | The user who logs on |
| Good for | Policies, services, settings for the whole PC | winget, and programs for the user |
| Where | `C:\Windows\Setup\Scripts\` | In `autounattend.xml`, pass `oobeSystem` |

- **There is only one `SetupComplete.cmd`.** Add your lines to the one you have.
- **Use `start /wait`** for an installer, so that the next line waits for it.
- **First-logon commands need admin rights** for most installers. In the install that worked, the account was an administrator and UAC was off.

## winget

Windows LTSC comes without winget. The script [winget-install](https://github.com/asheroto/winget-install) adds it. Run it at the first logon, because winget belongs to a user:

```xml
<FirstLogonCommands>
  <SynchronousCommand wcm:action="add">
    <Order>1</Order>
    <CommandLine>powershell.exe -ExecutionPolicy Bypass -File "C:\setupStuff\winget-install.ps1"</CommandLine>
  </SynchronousCommand>
  <SynchronousCommand wcm:action="add">
    <Order>2</Order>
    <CommandLine>powershell.exe -Command "winget install --id Mozilla.Firefox -e --silent --accept-source-agreements --accept-package-agreements"</CommandLine>
  </SynchronousCommand>
</FirstLogonCommands>
```

**It needs the internet even if the script is on the ISO.** The script downloads winget itself from GitHub.

## Installing without questions

| Kind of installer | Option |
|---|---|
| NSIS (Firefox, VLC) | `/S` |
| Inno Setup | `/VERYSILENT /NORESTART` |
| MSI | `msiexec /i app.msi /quiet /norestart` |
| InstallShield | `/s /v"/qn"` |

## Group policies

Most policies are registry values under `HKLM\SOFTWARE\Policies`. `SetupComplete.cmd` can write them:

```bat
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\DataCollection" /v AllowTelemetry /t REG_DWORD /d 0 /f
```

- **For many at once:** put them in a `.reg` file and use `reg import`. Microsoft's `LGPO.exe` can import a backup of policies: `LGPO.exe /g FOLDER`.
- **To find the value of a policy:** set it in `gpedit.msc`, then look under `HKLM\SOFTWARE\Policies`.
- **The firewall** under Administrative Templates, Network, Network Connections is in `HKLM\SOFTWARE\Policies\Microsoft\WindowsFirewall`, with the subkeys `DomainProfile` and `StandardProfile`.
- **Settings of a user (`HKCU`) don't belong in `SetupComplete.cmd`.** It runs as SYSTEM, so they would go to the wrong user. Change the template for new users instead, before the first account is made. Your answer files do that in the pass `specialize`:

```
reg.exe load "HKU\DefaultUser" "C:\Users\Default\NTUSER.DAT"
reg.exe add "HKU\DefaultUser\Software\..." ...
reg.exe unload "HKU\DefaultUser"
```

## If it didn't work

Windows keeps the logs in `C:\Windows\Panther`:

| Question | Where to look |
|---|---|
| Were the files copied? | `setupact.log`, search for `$OEM$` |
| Did `SetupComplete.cmd` run? | `UnattendGC\setupact.log`, search for `RunUserProvidedScript` |
| Which answer file was used? | `setupact.log`, search for `Found unattend file` |

A `SetupComplete.cmd` in the wrong folder is copied, but never run. It has to be in `Setup\Scripts`.

To try an ISO without a real PC, use a virtual machine, such as the one in [[Windows 11 VM]] but with a disk of its own.

## Where it is on disk

- ISO, answer files and `$OEM$`: [windoze/win11-new](file:///home/markov/windoze/win11-new)
- Logs of the install that worked: [windoze/Panther](file:///home/markov/windoze/Panther)
- Generator for answer files: [schneegans.de](https://schneegans.de/windows/unattend-generator/), with a copy in [unattend-generator](file:///home/markov/windoze/unattend-generator)
