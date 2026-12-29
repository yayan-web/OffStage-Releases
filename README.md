# OffStage — 屏幕共享时隐藏窗口的 Windows 隐私工具

[简体中文](README.md) | [English](README.en.md)

### 共享屏幕，不共享那个窗口。

OffStage 是一款完全免费的 Windows 窗口隐私工具。选择本机正在显示的窗口，让它在屏幕共享、直播、录屏或截图中**消失**，或者显示为**黑屏**；窗口在你自己的屏幕上仍然正常显示、正常操作。OffStage 不会最小化窗口，也不会把它从你的屏幕上藏起来。

**Windows 10 / 11 · x64**　｜　**完全免费，全部功能开放**　｜　**单个便携 EXE，无需安装**　｜　**无需账号，无遥测**

[**下载 OffStage v0.7.6（Windows）→**](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.7.6/OffStage-v0.7.6.exe)　·　[官方网站 offstage.xin](https://offstage.xin/)　·　[Microsoft Store](https://apps.microsoft.com/detail/9NPHG4SCR9MD)  
[GitHub Releases](https://github.com/yayan-web/OffStage-Releases/releases/latest) · [旧站入口（保留）](https://gengleida.cn/Offstage/)

> **源码不公开，也不是开源项目。** 本仓库只发布编译好的公开版本、使用说明和隐私声明，不包含源代码，也不授予开源许可证。请从本仓库 Releases、官方网站或 Microsoft Store 获取官方版本；[版权与使用条款](COPYRIGHT.md)说明了允许的使用方式。

<p align="center">
  <a href="assets/protection-demo.png"><img src="assets/protection-demo.gif" alt="OffStage 保护示意动画：同一台电脑上，本机屏幕仍显示示例笔记窗口，共享画面中的该窗口消失。" width="100%"></a>
</p>
<p align="center"><sub><strong>保护示意动画，不是实机录屏。</strong> 演示的是“防捕获（从共享画面消失）”模式；示例文档为虚构内容。实际表现取决于共享或录制软件及系统。点击图片查看高清静态图。</sub></p>

## 下载 v0.7.6

- [OffStage-v0.7.6.exe](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.7.6/OffStage-v0.7.6.exe)
- [OffStage-v0.7.6.exe.sha256](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.7.6/OffStage-v0.7.6.exe.sha256)
- 官网页面会持续提供最新版；GitHub 和 Microsoft Store 的更新可能存在延迟。

**SHA-256：**

```text
CEA481EAA57E68FE0634EE755438C12F3CEB3594AAD89F3B9DDEDE8BD5AB9686  OffStage-v0.7.6.exe
```

下载后可在 PowerShell 中核对：

```powershell
Get-FileHash .\OffStage-v0.7.6.exe -Algorithm SHA256
```

计算结果的十六进制值应与上方一致（不区分大小写）。

## 一览

| | |
|---|---|
| **平台** | Windows 10 2004 及以上、Windows 11，x64 |
| **价格** | 完全免费，功能全部开放，没有付费墙 |
| **安装** | 单个 EXE，无需安装 |
| **保护方式** | 防捕获（在共享画面中消失）或黑屏 |
| **适用范围** | 64 位窗口，以及通过内置助手处理的 32 位（WOW64）窗口 |
| **界面语言** | 简体中文、English；自动跟随 Windows 显示语言 |

## 实际界面

<p align="center"><img src="assets/app-dark.webp" alt="OffStage v0.7.6 深色主题的实际主界面：保护状态、应用规则、窗口搜索与窗口列表。" width="680"></p>

<p align="center"><sub>OffStage v0.7.6 实际界面（English，深色主题）；界面中的窗口及应用名称仅为示例。</sub></p>

## 功能

- **防捕获与黑屏**：防捕获模式下，观众在共享或录制画面里看不到该窗口，本机仍正常显示；黑屏模式下，共享画面里显示为黑色，本机仍可正常使用。
- **仅此窗口 / 整个应用**：可以只保护当前窗口，也可以为程序建立应用规则。规则开启后，它新打开的窗口（例如 QQ 新的聊天窗口）也会自动受到保护。应用规则可在程序中确认后取消；单窗口恢复不会结束规则，也不会被规则立刻重新保护。
- **搜索运行中的应用**：窗口列表自动更新，可按进程名、窗口标题或应用名过滤。只在托盘或后台运行、当前没有可见窗口的应用也能搜到；可以提前为它开启应用规则，之后再打开窗口就会自动保护。
- **同时支持 64 位和 32 位程序**：32 位（WOW64）目标由内嵌在主程序里的 x86 助手处理，不需要另外分发文件。32 位助手依赖 Microsoft .NET Framework 4.x；缺失时界面会提示并给出微软官方下载链接，不会自动下载或安装。
- **保护会持续复查**：窗口显示、隐藏、从托盘恢复或标题变化时都会触发检查；Windows 改回保护属性时，OffStage 会尝试重新应用。新窗口的自动保护会先走事件驱动的快速预检，仍保留低频审计作为兜底。
- **恢复更干净**：恢复单窗口、全部恢复或退出时，会在窗口仍被遮住时撤销保护并刷新缓存画面，减少残影；只撤销确认属于 OffStage 的隐藏缓存状态，不接管应用自己的保护设置。
- **托盘中运行与安全退出**：关闭受保护窗口前会先确认，先异步恢复所有窗口并确认恢复记录写入成功，再退出。主窗口可最小化到系统托盘，托盘菜单可打开主界面、全部恢复或退出 OffStage。
- **异常退出可恢复**：保护记录和恢复所需的所有权信息保存在本机。若上次异常退出时保护仍生效，下次启动只会尝试恢复原状，不会再次保护；记录不可读或不可写时会保留原文件并显示错误。
- **本机隐私**：无需账号，无遥测、无广告 SDK、无统计分析、无自动更新检查；窗口列表和处理逻辑都在本机运行。发送的网络请求只来自你主动打开官网、商店或支持页面，或下载更新时的浏览器/GitHub。

## v0.7.6 重点

- **全新品牌图标**：深午夜蓝圆角底、酒红丝绒舞台幕与浅蓝磨砂玻璃窗；同步更新应用图标、系统托盘图标、官网与社交分享图，以及 Microsoft Store 包内素材。
- **修复微信重新打开时的闪白屏**：隐藏到托盘的窗口在取消保护后不会再于重新显示时闪出白色缓存画面。若隐藏状态无法安全恢复，OffStage 会保留遮盖与恢复记录，等窗口真正显示时自动完成恢复。
- **修复没有保护窗口却仍提示退出**：只剩等待窗口重新显示后恢复的休眠记录时，顶栏不再把它计为活动保护，关闭程序会保存恢复记录后直接退出，不会弹窗或强行显示目标窗口。仍有实际受保护窗口、待处理操作或应用规则时，退出确认照常列出并恢复。
- Windows 10 2004 及以上、Windows 11 x64；同时支持 64 位与 32 位目标。发布版未做商业代码签名。

## 系统要求与注意事项

- Windows 10 2004（build 19041）或更高版本，Windows 11；x64 系统。尚未验证 Windows on ARM64 上的 x64/x86 模拟。
- 32 位目标需要系统的 Microsoft .NET Framework 4.x；64 位保护不受影响。
- 发布版没有商业代码签名，首次运行可能出现 SmartScreen 提示。请只从本仓库 Releases、官网或 Microsoft Store 下载，并用上方 SHA-256 核对文件。
- OffStage 是屏幕共享/截图层面的隐私工具，**不是安全边界**，不能防御内核级录屏、摄像头拍摄、管理员权限的恶意软件，也不能阻止别人直接看你的屏幕。
- 新窗口自动保护和首次从托盘唤出时的预保护都不是零帧保证。处理敏感内容时，建议先打开目标窗口并确认保护生效，再开始共享；直播时优先使用指定窗口采集或隐私场景。
- Windows 11 可能把托盘图标放进“隐藏的图标”面板；这是系统设置，不影响保护本身。
- 应用规则只保存在本次运行中，退出 OffStage 后会结束。不同共享软件、显卡驱动和系统版本的实际表现可能不同，请先在自己的共享预览中确认。

## 隐私、问题与版权

- [隐私声明（简体中文）](PRIVACY.zh-CN.md) · [Privacy Notice (English)](PRIVACY.md)
- [问题与反馈](https://github.com/yayan-web/OffStage-Releases/issues) · [支持页面](https://gengleida.cn/support/)
- [版权声明](COPYRIGHT.md) · [商标与品牌使用](TRADEMARKS.md) · [安全漏洞报告](SECURITY.md)
- [发布校验、SBOM 与来源记录](docs/RELEASE_VERIFICATION.md) · [Rust 第三方组件与许可证清单](docs/THIRD_PARTY_NOTICES.md)

OffStage 会按 [COPYRIGHT.md](COPYRIGHT.md) 的条款提供编译版本和文档；本仓库不包含源代码，也不提供开源许可证。

发布包未做商业代码签名；请从官方渠道下载后核对哈希。清理构建与官方发布的字节差异、GitHub 来源证明的适用范围，以及“哪些不是安全审计或法律注册”，都在[发布验证说明](docs/RELEASE_VERIFICATION.md)中如实列明。
