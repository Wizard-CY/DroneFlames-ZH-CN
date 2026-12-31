# PC 0.33.5.41 的来源、适配说明与校验方法

[旧版下载与安装](pc-0.33.5.41.md)　·　[新版游戏和启动器补丁](../README.md)

## 适用版本

| 项目 | 版本 |
| --- | --- |
| 简中补丁 | [v1.1.0](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.1.0) |
| Windows PC 移植版 | [v0.33.5.41](https://github.com/makkaX2/DroneFlames-PC-Port/releases/tag/v0.33.5.41) |
| 参考源码 | [makkaX2/DroneFlames-PC-Port · f1cb913](https://github.com/makkaX2/DroneFlames-PC-Port/tree/f1cb9131836c952233f0b6a4e55d41ca10f25cf4) |
| 模组资料 | [PC 移植版内置目录](https://github.com/makkaX2/DroneFlames-PC-Port/tree/f1cb9131836c952233f0b6a4e55d41ca10f25cf4/mods)与[模组目录](https://github.com/makkaX2/DroneFlames-Mods/blob/main/catalog.json) |
| 基础中文词库 | [zxw0627/droneflames-web · 3f7f2ff](https://github.com/zxw0627/droneflames-web/blob/3f7f2ff9e01a3a48020a6fb3e314527ac5d0a334/payload.zip) 中的 `zh.po` |

## 署名与来源

- **原作《DroneFlames》**　SNAIPIX STUDIO。片头列出的游戏设计为 Oleksandr Kolesnyk，主要开发为 Oleksandr Posmarenko，军事技术顾问为 Mykyta Povar。
- **PC 移植**　[移植项目源码](https://github.com/makkaX2/DroneFlames-PC-Port/blob/f1cb9131836c952233f0b6a4e55d41ca10f25cf4/core/mod_manager.gd#L158-L159)将 `@good_boy_irl` 列为移植作者。移植版由 `@droneflamesmod` 社区维护，通过 [makkaX2/DroneFlames-PC-Port](https://github.com/makkaX2/DroneFlames-PC-Port) 发布。
- **加载页署名**　[移植版加载页](https://github.com/makkaX2/DroneFlames-PC-Port/blob/f1cb9131836c952233f0b6a4e55d41ca10f25cf4/ui/loading.gd#L173)另列出移植团队 `@droneflamesmod` 与主开发者 `@nufxa`。
- **模组说明**　目录作者包括 `@good_boy_irl`、`@CryptoAngelazaz`、`@tokio_drifter`、`@witching1`，各模组保留原作者栏。
- **基础中文词库**　采用 [zxw0627/droneflames-web](https://github.com/zxw0627/droneflames-web) 提供的 `zh.po`，并针对 PC 版补译和校对。
- **汉化适配与维护**　YunShan_You（悠云山）。负责本版 PC 界面适配、补译、地名映射和教程中文讲解。

本项目由社区维护，与 DroneFlames 原作者及 PC 移植团队没有官方隶属关系。感谢原游戏团队、PC 移植社区和译文贡献者。游戏、截图所示画面、上游代码及已有译文的权利归各自权利人所有。本仓库没有为这些材料另行授予开源许可。

### 更新记录

- **v1.1.0**　补齐地图工坊、模组浏览、通知、外交提案和国名显示。升级时替换 `df_zh/texts.zip` 即可。
- **v1.0.1**　发行包新增[署名文件](../CREDITS.txt)，安装文件与 [v1.0.0](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.0.0) 相同。

## 补丁内容

- `override.cfg` 指定引导脚本 `df_zh/boot.gd`。它保留游戏的数据迁移入口，核对版本后再加载本地语言包。简中使用原游戏的界面字体和系统中文字体。
- `df_zh/texts.zip` 包含语言菜单、词库、名称映射、提示文本处理和教程讲解。发行包不含游戏程序、PCK、模组本体、字体、原视频或音频。
- 原始目录共 6,611 条，扣除 42 个俄语变格用的词尾片段，余下 6,569 条均提供中文。另有 884 条 PC 版等界面补录。加入工坊说明、称号、组合句、大小写与快捷键变体后，版本词库共 13,224 条，包含同义和显示变体。
- 在部分菜单中，游戏先翻译句型，再填入俄文国名、条约效果或资源名。简中显示时再检查这些值。顶部通知会先按完整消息翻译，再分成标题和正文。地图名称、作者栏、原有存档和其他语言设置无需转换。
- 23,478 个显示名包含 1,153 个基础国名。补丁识别常见变格和分裂国名的方位前缀。城市改名框显示译名，未编辑直接确认时保留原始名称。手动改名沿用游戏自身的保存逻辑。
- 原有 22 段教程配有 139 条同步中文讲解。当前步骤由视频播放位置决定，内嵌画面文字保持原样。

## 验证范围

主要检查环境为 Windows、1280 × 720、单机测试对局及独立测试存档。

| 检查 | 结果 |
| --- | --- |
| 同一组 67 个界面状态 | 旧版有 82 条不同的文本含西里尔字母，新版有 0 条。检查了控件文字、选项、提示和非密码输入框 |
| 创意工坊 | 逐一打开内置目录中的 16 个详情页，检查本地地图新建、修改、删除。另用模组目录数据模拟已安装和可更新状态，未下载或运行模组 |
| 对局消息 | 触发 16 条通知和 9 种外交提案，检查弹窗、收件箱、资源详情及贸易列表。另运行有 5 个电脑对手的加速对局 |
| 名称和动态句式 | 对照全部显示名、5,765 个带前缀的国名、3,459 个国名变格和 2,171 条格式化句子样例。单独检查了本地地图的 4 种地形以及混合语言的条约说明 |
| 菜单和存档 | 检查了语言切换、7 个工具栏、10 个面板和 6 种城市改名操作。用简中与未加载补丁的英文版分别读回测试存档 |
| 教学与字体 | 展示 25 步对局教学，逐段打开 22 段视频，检查暂停与跳转。13,398 次游戏内查表结果符合预期，三套字体可显示本次检查的 1,565 个中文字符及标点 |

以上数字只反映测试过的场景。控件检查无法覆盖图片、视频内嵌文字、所有自绘界面或未来的在线内容。多人部分只检查本地界面，未实联对战。

## 核对下载

玩家可以在下载目录中运行以下 PowerShell 命令，然后将输出与 [SHA256SUMS.txt](../SHA256SUMS.txt) 比对。校验为可选步骤。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip
```

如已克隆仓库，可用 Python 3.9 或更新版本检查 `patch` 目录。追加发行 ZIP 的路径，还会检查 ZIP 的文件清单和 SHA-256，并将三份安装文件及 `CREDITS.txt` 与仓库中的文件逐字节比对。脚本只用 Python 标准库，不执行补丁代码。

```powershell
python tools/verify.py
python tools/verify.py .\DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip
```
