# OffStage — Window Privacy Control

English | [简体中文](README.md)

**Current release: v0.7.4 (public demo build)**

OffStage is a completely free Windows privacy tool. Pick a visible window on your computer and make it **disappear from screen sharing, livestreams, recordings, and screenshots**, or show up as a **black rectangle** in captures. The window remains visible and usable on your own display: OffStage never minimizes it or hides it from you.

**Download:** [GitHub Releases](https://github.com/yayan-web/OffStage-Releases/releases/latest) · [Official website: offstage.xin](https://offstage.xin/) · [Microsoft Store](https://apps.microsoft.com/detail/9NPHG4SCR9MD) · [Legacy site (kept online)](https://gengleida.cn/Offstage/)

> This repository distributes compiled public demo builds, usage notes, and privacy notices only. No source code is published here. Get official builds from this repository's Releases, the official website, or the Microsoft Store.

## Download v0.7.4

- [OffStage-v0.7.4.exe](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.7.4/OffStage-v0.7.4.exe)
- [OffStage-v0.7.4.exe.sha256](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.7.4/OffStage-v0.7.4.exe.sha256)
- The official website always offers the latest build; GitHub and Microsoft Store updates may lag behind.

**SHA-256:**

```text
157CA2FB6CEE6D72B59C7B14993D8283E6376027168AB121FAE8E31B291800E6  OffStage-v0.7.4.exe
```

Verify the file in PowerShell after downloading:

```powershell
Get-FileHash .\OffStage-v0.7.4.exe -Algorithm SHA256
```

The hexadecimal value should match the hash above (case-insensitive).

## At a glance

| | |
|---|---|
| **Platform** | Windows 10 2004 or later, Windows 11, x64 |
| **Price** | Completely free; all features included; no paid tier |
| **Installation** | One standalone EXE; no installer |
| **Protection modes** | Exclude from capture (disappears from shares) or blackout |
| **Coverage** | 64-bit windows, plus 32-bit (WOW64) windows through an embedded helper |
| **Interface languages** | Simplified Chinese and English; follows the Windows display language automatically |

## Features

- **Exclude from capture or black out.** In exclude mode, viewers cannot see the window in shares or recordings while it stays visible locally. In blackout mode, the window appears black in captures and remains usable on your display.
- **This window only or an entire app.** Protect one window, or create an app-wide rule so the program's new windows (for example, a new QQ chat window) are protected automatically. You can end an app rule after confirming; restoring a single window does not end the rule, and the rule does not immediately re-protect a window you restored.
- **Find running apps.** The window list updates automatically and filters by process name, window title, or app name. Apps running only in the tray or in the background, with no visible window right now, are also discoverable. You can arm an app rule before its first window opens.
- **64-bit and 32-bit programs.** An embedded x86 helper handles 32-bit (WOW64) targets, so no extra file has to be shipped. It requires Microsoft .NET Framework 4.x. If the runtime is missing, the UI explains this and links to Microsoft's official download page; OffStage never downloads or installs it automatically. 64-bit protection is unaffected.
- **Protection stays enforced.** Showing, hiding, revealing from the tray, and title changes trigger rechecks. If Windows or an app clears a protection attribute, OffStage tries to reapply it. App-wide rules use a fast preflight for newly opened windows, backed by a low-frequency audit.
- **Careful restoration.** Restoring a window, restoring everything, or quitting removes protection and refreshes the cached image while the window is still obscured, reducing stale frames. OffStage only clears hide-cache state it has confirmed it owns and never takes over an app's own setting.
- **Tray support and a safe exit.** Closing while windows are protected asks for confirmation first, then restores all windows asynchronously and verifies the recovery record before exiting. The main window can be minimized to the system tray, whose menu can open the UI, restore everything, or quit OffStage.
- **Recovery after an interrupted session.** Protection records and the ownership needed for recovery stay on your computer. If protection was still active after an abnormal exit, the next launch only tries to restore the original state, never to protect the window again. Unreadable or unwritable records are preserved and reported.
- **Local privacy.** No account, telemetry, advertising SDK, analytics service, or automatic update check. Window enumeration and processing run locally. Network requests come only from pages you open yourself (website, Store, support page) or from your browser/GitHub when downloading an update.

## v0.7.4 highlights

- New or improved: event-driven fast preflight for new windows, pre-protection of hidden windows on their first reveal from the tray, and tray hide-cache protection for 32-bit windows.
- Fixes: unresponsive or hanging tray exits, restore races, stale DWM records, and QQ's hidden input-method helper window that caused repeated DWM `0x80070057` errors during restore.
- v0.7.4 is the stable, free Windows x64 release with both 64-bit and 32-bit target support. Release binaries are not commercially code-signed.

## Requirements and safety notes

- Windows 10 2004 (build 19041) or later, or Windows 11; x64 system. Windows on ARM64 under x64/x86 emulation has not been verified.
- 32-bit targets require the system's Microsoft .NET Framework 4.x; 64-bit protection is unaffected.
- Release binaries are not code-signed, so SmartScreen may warn on first launch. Download only from this repository's Releases, the official website, or the Microsoft Store, and verify the SHA-256 above.
- OffStage is privacy for screen sharing and screenshots, **not a security boundary**. It cannot defeat kernel-level recording, a camera pointed at the screen, administrator-level malware, or someone looking directly at your display.
- Automatic protection of new windows and first-reveal pre-protection are not zero-frame guarantees. For sensitive content, open the target window and confirm protection before sharing; for livestreaming, prefer per-window capture or a privacy scene.
- Windows 11 may place the tray icon in the hidden-icons overflow; that is a system setting and does not affect protection.
- App rules live only for the current run and end when OffStage exits. Capture software, GPU drivers, and Windows versions may behave differently; test in your own share preview first.

## Privacy, help, and copyright

- [Privacy Notice (English)](PRIVACY.md) · [隐私声明（简体中文）](PRIVACY.zh-CN.md)
- [Issues and feedback](https://github.com/yayan-web/OffStage-Releases/issues) · [Support page](https://gengleida.cn/support/)
- [Copyright notice](COPYRIGHT.md)

OffStage's compiled builds and documentation are provided under [COPYRIGHT.md](COPYRIGHT.md). This repository contains no source code and grants no open-source licence.
