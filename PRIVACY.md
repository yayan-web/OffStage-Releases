# Privacy Notice · OffStage

**Applies to:** OffStage v0.7.6 (Windows x64)
**Effective:** 2026-12-29

**English** · [简体中文](PRIVACY.zh-CN.md)

This is a plain-language explanation of how OffStage handles information. OffStage is a local Windows desktop utility: it needs no account and contains no telemetry, advertising SDK, analytics service, or automatic update check.

## 1. Information handled on your device

| Information | Why OffStage uses it | Is it sent by OffStage? |
|---|---|---|
| Names, process IDs, titles, window handles and executable architecture of visible top-level windows | Show the window list and let you choose a window to protect; search by process name or title | No |
| Process names, process IDs, executable paths and process counts of running applications in the current Windows session | List tray and background programs and find them by localized app name, process name or executable path | No |
| Windows display-affinity state of a window you asked OffStage to protect | Verify that protection is still active and restore the window when you ask or when the app exits | No |
| Hidden-surface display state of a protected window | Keep a minimized-to-tray window's cached picture out of shared or recorded output while it is hidden, and clear that temporary state before restoration finishes | No |
| Protected window handle, process ID, window-instance token, display mode, original display affinity and ownership, and restoration goal | Recover only changes OffStage made when protection survives an interrupted session, avoid clearing the application's own privacy setting, and recognize a new window that reused the same handle | No; stored locally in `state.tsv` |
| Theme, free-notice acknowledgement and privacy-notice acknowledgement | Remember your appearance choice, avoid showing the first-run notice again, and remember that you acknowledged the one-time livestream privacy notice | No; stored locally in `settings.txt` |
| Filter text and operation status | Provide the current interface session | No; held in memory only |
| Extracted 32-bit helper executable | Protect and restore 32-bit windows, including setting and clearing their hidden-surface state, when the main 64-bit process cannot do so directly | No; written locally from bytes embedded in `OffStage.exe` |

OffStage does not read the text, files, messages or media displayed inside a protected window. To request a display-affinity or hidden-surface display-state change, OffStage may open the target window's process with the Windows API, write a small thread stub into the process's memory and start a short-lived thread. For a 64-bit target this is done directly by the main process; for a 32-bit target the extracted x86 helper performs it. For hidden-surface state the helper may also ask the target to load `dwmapi.dll` so the short-lived thread can call the DWM function. The stub only asks Windows to set or clear the requested display state and then exits. It is not used to read, collect or transmit window content.

## 2. Local storage

OffStage keeps its data in:

`%LOCALAPPDATA%\OffStage`

- `state.tsv` lists only windows whose protection may still be active, together with the ownership information needed to restore them after an unexpected exit. If reading, parsing or writing fails, the original file is preserved and the failure is reported rather than being replaced with empty content.
- `settings.txt` stores the light/dark theme, whether the free first-run notice was acknowledged, and whether the one-time livestream privacy notice was acknowledged.
- `helper\offstage-helper32.exe` is a local copy of the helper embedded in the main executable, used for 32-bit windows. It is verified against the embedded bytes before use.

These files stay on your computer and are not uploaded to the developer. Recovery records contain only window identifiers, ownership and recovery state, not window content or titles. You can remove them after exiting OffStage and restoring all protected windows. Deleting the application does not by itself remove data in `%LOCALAPPDATA%\OffStage`.

## 3. Network access and links

OffStage itself does not send analytics, crash reports, window titles, process information, settings, or other usage data over the network. Its window enumeration, process handling and recovery logic work locally.

The application opens a web page in your default browser only when you click a link:

- **Support** / **支持开发者** opens `https://gengleida.cn/support/`.
- If the .NET Framework 4.x runtime required by the optional 32-bit helper is missing, a notice can open Microsoft's official runtime page at `https://dotnet.microsoft.com/en-us/download/dotnet-framework/net48`. OffStage does not download or install the runtime automatically.

Those web pages are operated by their respective providers and are governed by their own privacy policies. Like any ordinary web visit, the site can receive your IP address, browser details and request metadata. OffStage does not attach window titles, process names, settings or other local data to the browser launch. You can use 64-bit protection and the rest of the application without opening these links.

The website at `https://offstage.xin/` is a static page that sets no cookies and loads no advertising or third-party analytics scripts. To count visits and downloads, the page sends one anonymous count request to `https://gengleida.cn/` (operated by the same author), containing the page path, referrer, time, browser details and IP address used for deduplication; download links also redirect through `gengleida.cn` before returning to the EXE on `offstage.xin`. These counts set no cookies, are not used for advertising profiling, and never include OffStage's window or local data.

## 4. Collection, sharing and tracking

- OffStage has no account system, analytics backend, crash upload, behavioural profiling or advertising component.
- OffStage does not sell, rent or share your window information, protected-window records, settings or usage data. The developer receives none of that information through the app.
- There is no automatic update check. If you download an update, your browser or GitHub handles that request under its own privacy policy.
- Microphone, camera, location, contacts, messaging and file-content access are not used by OffStage.

If a future version adds a networked feature or other material change to these practices, this notice and the release notes will describe it before that change takes effect.

## 5. Security and scope

OffStage changes how selected windows appear in screen capture on the local Windows session. It is not an anti-malware product or a boundary against an administrator, kernel-level recorder, camera, or someone looking at your physical screen. The source is published in the [OffStage repository](https://github.com/yayan-web/OffStage). Download official builds from its GitHub Releases page and verify the published SHA-256 checksum.

## 6. Questions and changes

For privacy questions or data-flow reports, open an issue in [the OffStage repository](https://github.com/yayan-web/OffStage/issues). Do not post access tokens, private window contents or other sensitive information in a public issue.

This notice applies to the version named above and is updated when data practices change.
