# PC 0.42.13.11 与启动器 1.1.20 的适配与校验

[下载与安装](../README.md)　·　[完整署名](../CREDITS.txt)　·　[旧版 PC 0.33.5.41](pc-0.33.5.41.md)

## 版本与文件

v2.0.0 是这个仓库的发行编号。游戏补充脚本保留本次实测的内部修订号 1.0.0，启动器补丁工具使用 2.0.0.0。游戏及启动器由玩家按[移植团队的渠道](https://droneflames.fun/en/downloads/archive/)自行准备。部分发行版本可能有访问限制，支持列表仅说明已适配的文件。

| 内容 | 位置 |
| --- | --- |
| 游戏的脚本、注册项和两份中文词表 | [pc-0.42/game/bin](../pc-0.42/game/bin) |
| 启动器的字体、媒体与外观偏好 | [pc-0.42/launcher/data](../pc-0.42/launcher/data) |
| 安装和还原程序的 C# 源码 | [LauncherPatch.cs](../pc-0.42/launcher/LauncherPatch.cs) |
| 用于生成字体的短语、词表和补充字符 | [pc-0.42/font-source](../pc-0.42/font-source) |
| 离线说明与 1,151 条中英俄对照 | [guide.html](../pc-0.42/guide.html)，建议下载后在浏览器打开 |
| 构建与校验 | [release.py](../tools/release.py)、[build_fonts.py](../tools/build_fonts.py)、[TestLauncher.cs](../tools/TestLauncher.cs) |

## 补丁做了什么

**游戏**　[脚本](../pc-0.42/game/bin/dfzh_ui/main.gd)先核对 `version_info.json`，再根据游戏语言启用或停用显示补充。词表包含 290 条固定文本、56 个单位或实体用词、68 条上下文用词、95 条句子片段，以及 49,061 种地名写法。后一个数字包括俄文、拉丁转写和拼法变体。地名沿用[早期 PC 版本](https://github.com/makkaX2/DroneFlames-PC-Port/tree/f1cb9131836c952233f0b6a4e55d41ca10f25cf4)的生成规则和本项目的中文名称表。翻译层不改写存档文件。

**启动器**　工具检查原版 `DroneFlamesLauncher.exe` 和四个资源文件的 SHA-256。版本号相同但内容不同的构建也可能无法应用。用当前用户的本地设置启用 340 条文字和版式规则，配合两套字体及媒体目录的中文标题。部分控件显示中文时底层字符串仍保留原文。复制、搜索、朗读、悬停提示和系统弹窗可能有差异。媒体分类标识、文件名与播放路径按原版保留。视频画面内的原文不会被替换。

| 位置 | 处理范围 |
| --- | --- |
| 原启动器 `ui/assets/fonts` | 两份界面字体。仅在启动器目录使用，不安装到系统 |
| `ui/assets/banners/banners.json` 和 `ui/assets/videos/videos.json` | 10 个横幅、8 个视频的标题与介绍 |
| `%LOCALAPPDATA%\DroneFlamesLauncher\config.json` | 仅编辑 `mcp_custom_css` 和 `mcp_element_overrides`，不改变 MCP 开关、联网参数和其他偏好 |
| `%LOCALAPPDATA%\DroneFlamesLauncher\DFZH-Restore-1.1.20` | 当前用户的四份原始资源备份，不保存完整配置、账号和存档 |

应用或还原前先退出游戏，并从托盘完全退出启动器。遇到非空的个人定制、文件占用、未知哈希或缺失的还原资源，工具会停止。发生写入错误时会尝试回退已处理的文件。若操作中断，请保留备份，关闭启动器后再尝试还原。还原时两项外观偏好恢复到默认空值。原本缺少这两项的设置文件会留下空项。建议更新启动器前先还原，避免把旧规则应用到新界面上。

## 已检查的范围

- 本机核对启动器首页、已登录状态、所选版本和开始游戏按钮。使用隔离数据复查英、俄基础语言下的首页、版本、媒体、博客、更新日志和设置。四组窗口测试包括 1100×680、1240×780 和 1440×900，另用三档缩放与八种宽度检查公告换行。预览里的昵称、路径和联网状态均为模拟数据。
- 离线弹窗包括登录、注册、联机登录、登录过期、昵称冲突与连接失败。检查了安装与已安装两种按钮状态、视频分类切换及中英俄检索。未覆盖后续服务器返回的所有文案、随机事件和长文换行。
- 安装工具使用独立目录与虚构配置验证首次安装、重复安装、还原、未知资源、个人样式、损坏的备份和中途回退。测试未登录账号，也没有运行任何游戏程序。
- 游戏曾用单个已登录客户端建立在线房间和 LAN 房间。**没有完成双账号共同开局与进度同步的验证**。汉化不会增加联机权限，服务器和客户端兼容性由移植版决定。

## 验证下载

在 PowerShell 中运行 `Get-FileHash -Algorithm SHA256 -LiteralPath .\文件名.zip`，将结果与[仓库校验值](../SHA256SUMS.txt)比较。每个 ZIP 内还有一份清单，列出其余每个文件的摘要。

在 v2.0.0 标签对应的仓库目录运行以下命令，使用 Python 3.9 或更新版本即可。校验脚本仅用标准库，不启动补丁或游戏。可单独传入一个 ZIP，文件名请保留发行时的名称。

```powershell
python tools/release.py
python tools/release.py .\DroneFlames-ZH-CN-PC-0.42.13.11-v2.0.0.zip .\DroneFlames-ZH-CN-Launcher-1.1.20-v2.0.0.zip
python tools/verify.py .\DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip
```

## 编译启动器工具

发行附件内含未签名的社区工具及源码。下载 GitHub 自动生成的源码包时，需要自己编译启动器工具。以下命令针对 Windows x64 上的 .NET Framework 4.x。使用当前目录为仓库根目录的 PowerShell。

```powershell
$csc = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319\csc.exe'
New-Item -ItemType Directory -Force -Path .\dist | Out-Null
& $csc /nologo /optimize+ /debug- /target:winexe /platform:anycpu /utf8output /r:System.Windows.Forms.dll /r:System.Drawing.dll /r:System.Web.Extensions.dll /out:dist\Launcher-ZH.exe pc-0.42\launcher\LauncherPatch.cs
python tools/release.py --build dist\packages --tool dist\Launcher-ZH.exe --local
```

将生成的启动器 ZIP 完整解压后使用，或将自编译的程序放在独立补丁目录中，与 `data` 目录同级。旧版 .NET 编译器的输出可能因编译时间和程序集标识而不同。`--local` 用于打包自己的构建。发布包校验使用仓库记录的工具哈希。重新打包前请指定新的输出目录。

### 在隔离目录运行安装测试

以下命令适用于持有未改动的 1.1.20 启动器资源的维护者。请先将 `$original` 改成原启动器所在目录。工具加载的是你已检查的社区安装程序，只复制原启动器做文件匹配，不执行原启动器。它在新的测试目录里生成模拟配置和本地资源副本，没有读写当前账号的步骤。

```powershell
$original = 'D:\Games\DroneFlames\Launcher'
& $csc /nologo /debug- /utf8output /r:System.Windows.Forms.dll /r:System.Drawing.dll /r:System.Web.Extensions.dll /out:dist\TestLauncher.exe tools\TestLauncher.cs
.\dist\TestLauncher.exe dist\Launcher-ZH.exe pc-0.42\launcher\data "$original\DroneFlamesLauncher.exe" $original dist\fixture
```

## 复现界面字体

使用 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) 的可变字体和 fontTools 4.68.0。本次使用的源字体 SHA-256 为 `763146584cf0710223441356b4395e279021b0806c196614377a7a0174ae074a`。使用同一份输入已经复现两份发行字体。其他版本生成的字节可能不同。

```powershell
python tools/build_fonts.py "$env:WINDIR\Fonts\NotoSansSC-VF.ttf" dist\fonts
```

显示字体使用 DF Han UI 与 DF Han Head 两个内部名称。磁盘文件名沿用启动器识别的名称。字体按 [SIL OFL 1.1](../pc-0.42/launcher/OFL.txt) 发布。自定义字体后需同步修改安装工具和校验脚本中的对应资源摘要，再重新测试。

[完整署名](../CREDITS.txt)　·　原作 SNAIPIX STUDIO　·　PC 移植 @droneflamesmod　·　汉化 YunShan_You（悠云山） / Wizard-CY
