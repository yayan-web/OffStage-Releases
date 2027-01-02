# OffStage — 屏幕共享时隐藏窗口的 Windows 隐私工具

[简体中文](README.md) | [English](README.en.md)

### 共享屏幕，不共享那个窗口。

**当前版本：v0.8.0**

OffStage 是一款完全免费的 Windows 窗口隐私工具。选择本机正在显示的窗口，让它在屏幕共享、直播、录屏或截图中**消失**，或者显示为**黑屏**；窗口在你自己的屏幕上仍然正常显示、正常操作。OffStage 不会最小化窗口，也不会把它从你的屏幕上藏起来。

**Windows 10 / 11 · x64**　｜　**完全免费，全部功能开放**　｜　**单个便携 EXE，无需安装**　｜　**无需账号，无遥测**

[**下载 OffStage v0.8.0（Windows）→**](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe)　·　[官方网站 offstage.xin](https://offstage.xin/)　·　[Microsoft Store](https://apps.microsoft.com/detail/9NPHG4SCR9MD)<br>
[GitHub Releases](https://github.com/yayan-web/OffStage-Releases/releases/latest) · [旧站入口（保留）](https://gengleida.cn/Offstage/)

> **源码不公开，也不是开源项目。** 本仓库只发布编译好的公开版本、使用说明和隐私声明，不包含源代码，也不授予开源许可证。请从本仓库 Releases、官方网站或 Microsoft Store 获取官方版本；[版权与使用条款](COPYRIGHT.md)说明了允许的使用方式。

<p align="center">
  <a href="assets/protection-demo.png"><img src="assets/protection-demo.gif" alt="OffStage 保护示意动画：同一台电脑上，本机屏幕仍显示示例笔记窗口，共享画面中的该窗口消失。" width="100%"></a>
</p>
<p align="center"><sub><strong>保护示意动画，不是实机录屏。</strong> 演示的是“防捕获（从共享画面消失）”模式；示例文档为虚构内容。实际表现取决于共享或录制软件及系统。点击图片查看高清静态图。</sub></p>

## 下载 v0.8.0

- [OffStage-v0.8.0.exe](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe)
- [OffStage-v0.8.0.exe.sha256](https://github.com/yayan-web/OffStage-Releases/releases/download/v0.8.0/OffStage-v0.8.0.exe.sha256)
- 官网页面会持续提供最新版；GitHub 和 Microsoft Store 的更新可能存在延迟。

**SHA-256：**

```text
ECE380E76E855109104986C0E2222DF398F4DF6D051D969F20FCFBCCFF4907A6  OffStage-v0.8.0.exe
```

下载后可在 PowerShell 中核对：

```powershell
Get-FileHash .\OffStage-v0.8.0.exe -Algorithm SHA256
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
| **界面** | 白天 / 夜间主题，简体中文 / English；可在设置中即时切换并记住选择 |

## 实际界面

<p align="center"><img src="assets/app-dark.webp" alt="OffStage v0.7.6 深色主题的实际主界面：保护状态、应用规则、窗口搜索与窗口列表。" width="680"></p>

<p align="center"><sub>v0.7.6 深色主题界面（旧版截图）；v0.8.0 新增紧凑状态筛选与设置入口，见更新日志。界面中的窗口及应用名称仅为示例。</sub></p>

## 功能

- **防捕获与黑屏**：防捕获模式下，观众在共享或录制画面里看不到该窗口，本机仍正常显示；黑屏模式下，共享画面里显示为黑色，本机仍可正常使用。
- **仅此窗口 / 整个应用**：可以只保护当前窗口，也可以为程序建立应用规则。规则开启后，它新打开的窗口（例如 QQ 新的聊天窗口）也会自动受到保护。应用规则可在程序中确认后取消；单窗口恢复不会结束规则，也不会被规则立刻重新保护。
- **搜索运行中的应用**：窗口列表自动更新，可按进程名、窗口标题或应用名过滤。只在托盘或后台运行、当前没有可见窗口的应用也能搜到；可以提前为它开启应用规则，之后再打开窗口就会自动保护。
- **按状态查看**：顶栏提供“已保护 / 应用规则 / 待处理”状态筛选与汇总数量，方便在窗口较多时只看需要处理的项目。
- **轻量设置面板**：在界面内切换白天 / 夜间主题与中英文界面，并可单独开启“隐藏敏感窗口标题”。开启后，窗口行、悬停信息、无障碍名称与搜索都不再显示原始标题。
- **同时支持 64 位和 32 位程序**：32 位（WOW64）目标由内嵌在主程序里的 x86 助手处理，不需要另外分发文件。32 位助手依赖 Microsoft .NET Framework 4.x；缺失时界面会提示并给出微软官方下载链接，不会自动下载或安装。
- **保护会持续复查**：窗口显示、隐藏、从托盘恢复或标题变化时都会触发检查；Windows 改回保护属性时，OffStage 会尝试重新应用。新窗口的自动保护会先走事件驱动的快速预检，仍保留低频审计作为兜底。
- **恢复更干净**：恢复单窗口、全部恢复或退出时，会在窗口仍被遮住时撤销保护并刷新缓存画面，减少残影；只撤销确认属于 OffStage 的隐藏缓存状态，不接管应用自己的保护设置。
- **托盘中运行与安全退出**：关闭受保护窗口前会先确认，先异步恢复所有窗口并确认恢复记录写入成功，再退出。主窗口可最小化到系统托盘，托盘菜单可打开主界面、全部恢复或退出 OffStage。
- **异常退出可恢复**：保护记录和恢复所需的所有权信息保存在本机。若上次异常退出时保护仍生效，下次启动只会尝试恢复原状，不会再次保护；记录不可读或不可写时会保留原文件并显示错误。
- **本机隐私**：无需账号，无遥测、无广告 SDK、无统计分析、无自动更新检查；窗口列表和处理逻辑都在本机运行。发送的网络请求只来自你主动打开官网、商店或支持页面，或下载更新时的浏览器/GitHub。

## v0.8.0 重点

- **更清楚的界面**：顶部统计合并为紧凑工具栏，新增“已保护 / 应用规则 / 待处理”状态筛选与数量汇总；轻量设置面板可切换白天 / 夜间主题，并即时切换简体中文 / English。
- **敏感窗口标题可隐藏**：在设置面板中单独开启后，窗口行、悬停信息、无障碍名称与搜索均不再使用原始标题。
- **恢复更可靠**：修复延迟恢复可见性的反向判断；恢复失败、取消或身份无法确认时保留记录，退出时不再遗漏尚未完成的延迟恢复。修复恢复日志不可写时的忙重试循环、日志恢复后错误过早清除、引擎命令发送失败仍等待无效确认，以及设置文件写入可靠性等问题。
- **发布与集成改进**：调试版本使用独立的 `OffStage-Dev` 数据目录；正式副本请放在普通目录运行，避免 Low 完整性标签使 Windows 拒绝写入恢复日志。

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
- [变更日志](CHANGELOG.md)
- [问题与反馈](https://github.com/yayan-web/OffStage-Releases/issues) · [支持页面](https://gengleida.cn/support/)
- [版权声明](COPYRIGHT.md) · [商标与品牌使用](TRADEMARKS.md) · [安全漏洞报告](SECURITY.md)
- [发布校验、SBOM 与来源记录](docs/RELEASE_VERIFICATION.md) · [Rust 第三方组件与许可证清单](docs/THIRD_PARTY_NOTICES.md)

OffStage 会按 [COPYRIGHT.md](COPYRIGHT.md) 的条款提供编译版本和文档；本仓库不包含源代码，也不提供开源许可证。

发布包未做商业代码签名；请从官方渠道下载后核对哈希。本次发布未提供独立重建；GitHub 来源证明的适用范围以及“哪些不是安全审计或法律注册”，都在[发布验证说明](docs/RELEASE_VERIFICATION.md)中如实列明。
