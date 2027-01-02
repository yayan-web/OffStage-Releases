# OffStage — Hide Windows from Screen Sharing

English | [简体中文](README.md)

### Share your screen. Not that window.

**Current release: v0.8.0**

OffStage is a completely free Windows privacy tool. Pick a visible window on your computer and make it **disappear from screen sharing, livestreams, recordings, and screenshots**, or show up as a **black rectangle** in captures. The window remains visible and usable on your own display: OffStage never minimizes it or hides it from you.

**Windows 10 / 11 · x64**　｜　**Completely free, all features included**　｜　**One portable EXE, no installer**　｜　**No account, no telemetry**

[**Download OffStage v0.8.0 for Windows →**](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe)　·　[Official website: offstage.xin](https://offstage.xin/)　·　[Microsoft Store](https://apps.microsoft.com/detail/9NPHG4SCR9MD)<br>
[GitHub Releases](https://github.com/yayan-web/OffStage-Releases/releases/latest) · [Legacy site (kept online)](https://gengleida.cn/Offstage/)

> **Source-closed, not open source.** This repository publishes compiled public builds, usage notes, and privacy notices only. No source code is published here, and no open-source licence is granted. Get official builds from this repository's Releases, the official website, or the Microsoft Store. See the [copyright and usage terms](COPYRIGHT.md) for the permitted uses.

<p align="center">
  <a href="assets/protection-demo.png"><img src="assets/protection-demo.gif" alt="Illustrative OffStage animation: the sample note stays visible on the local screen but disappears from the shared view." width="100%"></a>
</p>
<p align="center"><sub><strong>Illustrative animation, not a screen recording.</strong> Shows exclude-from-capture mode; the sample document is fictional. Actual results depend on the capture app and system. Click the image for the high-resolution still.</sub></p>

## Download v0.8.0

- [OffStage-v0.8.0.exe](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe)
- [OffStage-v0.8.0.exe.sha256](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe.sha256)
- The official website always offers the latest build; GitHub and Microsoft Store updates may lag behind.

**SHA-256:**

```text
ECE380E76E855109104986C0E2222DF398F4DF6D051D969F20FCFBCCFF4907A6  OffStage-v0.8.0.exe
```

Verify the file in PowerShell after downloading:

```powershell
Get-FileHash .\OffStage-v0.8.0.exe -Algorithm SHA256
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
| **Interface** | Light / dark theme and Simplified Chinese / English, switchable instantly in Settings with your choice remembered |

## Interface

<p align="center"><img src="assets/app-dark.webp" alt="The actual OffStage v0.7.6 interface in its dark theme, showing protection status, app rules, window search and the window list." width="680"></p>

<p align="center"><sub>The v0.7.6 dark-theme interface (older screenshot); v0.8.0 adds compact status filters and Settings. Window and app names are examples.</sub></p>

## Features

- **Exclude from capture or black out.** In exclude mode, viewers cannot see the window in shares or recordings while it stays visible locally. In blackout mode, the window appears black in captures and remains usable on your display.
- **This window only or an entire app.** Protect one window, or create an app-wide rule so the program's new windows (for example, a new QQ chat window) are protected automatically. You can end an app rule after confirming; restoring a single window does not end the rule, and the rule does not immediately re-protect a window you restored.
- **Find running apps.** The window list updates automatically and filters by process name, window title, or app name. Apps running only in the tray or in the background, with no visible window right now, are also discoverable. You can arm an app rule before its first window opens.
- **See windows by state.** The compact toolbar offers Protected, App rules and Pending filters with counts, so a busy window list can be narrowed to what needs attention.
- **Lightweight Settings panel.** Switch between light and dark themes or Simplified Chinese and English from inside the app, and separately enable **Hide sensitive window titles**. When enabled, original titles are not used for rows, tooltips, accessibility names or search.
- **64-bit and 32-bit programs.** An embedded x86 helper handles 32-bit (WOW64) targets, so no extra file has to be shipped. It requires Microsoft .NET Framework 4.x. If the runtime is missing, the UI explains this and links to Microsoft's official download page; OffStage never downloads or installs it automatically. 64-bit protection is unaffected.
- **Protection stays enforced.** Showing, hiding, revealing from the tray, and title changes trigger rechecks. If Windows or an app clears a protection attribute, OffStage tries to reapply it. App-wide rules use a fast preflight for newly opened windows, backed by a low-frequency audit.
- **Careful restoration.** Restoring a window, restoring everything, or quitting removes protection and refreshes the cached image while the window is still obscured, reducing stale frames. OffStage only clears hide-cache state it has confirmed it owns and never takes over an app's own setting.
- **Tray support and a safe exit.** Closing while windows are protected asks for confirmation first, then restores all windows asynchronously and verifies the recovery record before exiting. The main window can be minimized to the system tray, whose menu can open the UI, restore everything, or quit OffStage.
- **Recovery after an interrupted session.** Protection records and the ownership needed for recovery stay on your computer. If protection was still active after an abnormal exit, the next launch only tries to restore the original state, never to protect the window again. Unreadable or unwritable records are preserved and reported.
- **Local privacy.** No account, telemetry, advertising SDK, analytics service, or automatic update check. Window enumeration and processing run locally. Network requests come only from pages you open yourself (website, Store, support page) or from your browser/GitHub when downloading an update.

## v0.8.0 highlights

- **A clearer interface.** The top statistics now live in a compact toolbar with Protected, App rules and Pending filters and counts. The lightweight Settings panel switches light / dark themes and Simplified Chinese / English with immediate, remembered choices.
- **Hide sensitive window titles.** This separate Settings option stops original titles being used in window rows, tooltips, accessibility names and search.
- **More reliable recovery.** Deferred-restore visibility handling is fixed; failed, cancelled or unverified restores keep their records; unfinished deferred restores can no longer be missed on exit. The update also fixes a journal-unavailable retry loop, premature clearing of journal errors, failed engine-command delivery and settings-file durability.
- **Packaging and integration fixes.** Debug builds use a separate `OffStage-Dev` data directory. Run the distributed copy from a normal folder without a Low integrity label so Windows does not reject the recovery journal.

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
- [Changelog](CHANGELOG.md)
- [Issues and feedback](https://github.com/yayan-web/OffStage-Releases/issues) · [Support page](https://gengleida.cn/support/)
- [Copyright notice](COPYRIGHT.md) · [Trademark and brand-use policy](TRADEMARKS.md) · [Report a security vulnerability](SECURITY.md)
- [Release verification, SBOM and provenance](docs/RELEASE_VERIFICATION.md) · [Third-party Rust components and licences](docs/THIRD_PARTY_NOTICES.md)

OffStage's compiled builds and documentation are provided under [COPYRIGHT.md](COPYRIGHT.md). This repository contains no source code and grants no open-source licence.

Release binaries are not commercially code-signed; download from an official channel and check the hash. The [verification record](docs/RELEASE_VERIFICATION.md) states plainly that this release provides no independent rebuild, the scope of any GitHub provenance, and what is not a security audit or legal registration.
