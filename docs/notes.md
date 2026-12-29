# 来源、适配说明与校验方法

[返回下载与安装说明](../README.md)

## 适用版本

| 项目 | 版本 |
| --- | --- |
| 简中补丁 | [v1.0.1](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.0.1) |
| Windows PC 移植版 | [v0.33.5.41](https://github.com/makkaX2/DroneFlames-PC-Port/releases/tag/v0.33.5.41) |
| 参考源码 | [makkaX2/DroneFlames-PC-Port · f1cb913](https://github.com/makkaX2/DroneFlames-PC-Port/tree/f1cb9131836c952233f0b6a4e55d41ca10f25cf4) |
| 基础中文词库 | [zxw0627/droneflames-web · 3f7f2ff](https://github.com/zxw0627/droneflames-web/blob/3f7f2ff9e01a3a48020a6fb3e314527ac5d0a334/payload.zip) 中的 `zh.po` |

## 署名与来源

- **原作《DroneFlames》**　SNAIPIX STUDIO。片头列出的游戏设计为 Oleksandr Kolesnyk，主要开发为 Oleksandr Posmarenko，军事技术顾问为 Mykyta Povar。
- **PC 移植**　[移植项目源码](https://github.com/makkaX2/DroneFlames-PC-Port/blob/f1cb9131836c952233f0b6a4e55d41ca10f25cf4/core/mod_manager.gd#L158-L159)将 `@good_boy_irl` 列为移植作者。移植版由 `@droneflamesmod` 社区维护，通过 [makkaX2/DroneFlames-PC-Port](https://github.com/makkaX2/DroneFlames-PC-Port) 发布。
- **基础中文词库**　采用 [zxw0627/droneflames-web](https://github.com/zxw0627/droneflames-web) 提供的 `zh.po`，并针对 PC 版补译和校对。
- **汉化适配与维护**　YunShan_You（悠云山）。负责本版 PC 界面适配、补译、地名映射和教程中文讲解。

本项目由社区维护，与 DroneFlames 原作者及 PC 移植团队没有官方隶属关系。感谢原游戏团队、PC 移植社区和译文贡献者。游戏、截图所示画面、上游代码及已有译文的权利归各自权利人所有。本仓库没有为这些材料另行授予开源许可。

v1.0.1 在发行包中加入了[署名文件](../CREDITS.txt)。三份安装文件与 [v1.0.0](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.0.0) 逐字节相同，已安装的玩家无需重装。

## 补丁内容

- `override.cfg` 让 Godot 在启动时加载 `df_zh/boot.gd`。引导脚本保留原数据迁移入口，检查安装目录的版本信息，确认匹配后加载本地语言包。
- `df_zh/texts.zip` 包含为简中适配的语言处理脚本、语言选择界面、简中词库、地名映射、界面辅助脚本、教程清单和中文讲解。它借用原游戏已有的视频，并优先使用系统中的微软雅黑。未包含游戏可执行程序、PCK、字体、原视频或音频。
- 对照 PC 版目录中的 6,611 条记录，剔除 42 条俄语词尾处理片段，余下 6,569 条均有中文。另补录 884 条界面文字，涵盖 PC 键鼠、画质、模组和联机入口等。词库还收录了一些大小写、数值及按键组合变体。
- 23,478 个名称映射供程序生成的国名和地名等显示使用。改名输入框中有时会看到原始名称。安装过程无需转换存档。
- 22 段教程配有 139 条同步讲解。当前步骤由视频播放时间决定。

## 验证范围

发行前使用独立测试用户目录，在 1280 × 720 下检查了启动器、语言切换、7 个对局工具栏、10 个功能面板、建立首都和中文城市改名。保存后分别用中文补丁和原版英文界面读取了测试存档。逐段打开了全部 22 段教程，并用第一段检查了暂停和进度跳转。

词库在游戏内完成 12,678 次查表比对，包含复数和上下文调用，结果均符合预期。检查的 1,478 个中文字符及标点在正文、粗体和标题字体中均可显示。这些检查不代表覆盖了所有游戏流程、联机状态或分辨率。

## 核对下载

玩家可以在下载目录中运行以下 PowerShell 命令，然后将输出与 [SHA256SUMS.txt](../SHA256SUMS.txt) 比对。校验为可选步骤。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\DroneFlames-ZH-CN-PC-0.33.5.41-v1.0.1.zip
```

如已克隆仓库，可用 Python 3.9 或更新版本检查 `patch` 目录。追加发行 ZIP 的路径，还会检查 ZIP 的文件清单和 SHA-256，并将三份安装文件及 `CREDITS.txt` 与仓库中的文件逐字节比对。脚本只用 Python 标准库，不执行补丁代码。

```powershell
python tools/verify.py
python tools/verify.py .\DroneFlames-ZH-CN-PC-0.33.5.41-v1.0.1.zip
```
