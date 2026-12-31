# DroneFlames 简体中文补丁

**v2.0.0** 适配 Windows PC 移植版 **0.42.13.11** 和 **DroneFlames Launcher 1.1.20**。游戏内简中补充和启动器中文界面可以独立安装，也可以一起使用。

原作 **SNAIPIX STUDIO**　·　PC 移植 **@droneflamesmod**　·　汉化适配与维护 **[YunShan_You（悠云山）](https://github.com/Wizard-CY)**　·　[完整署名](CREDITS.txt)

## 选择下载

| 你想汉化的部分 | 适用版本 | 下载 | 安装方法 |
| --- | --- | --- | --- |
| 游戏内的地名、媒体、工坊和弹窗 | PC 0.42.13.11 | **[游戏补丁 ZIP](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/download/v2.0.0/DroneFlames-ZH-CN-PC-0.42.13.11-v2.0.0.zip)** | [把文件放入游戏的 bin 目录](#游戏补丁) |
| 打开游戏前的启动器 | Launcher 1.1.20 | **[启动器补丁 ZIP](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/download/v2.0.0/DroneFlames-ZH-CN-Launcher-1.1.20-v2.0.0.zip)** | [用随包工具安装或还原](#启动器补丁) |
| 旧版游戏 | PC 0.33.5.41 | [旧版 v1.1.0 ZIP](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/download/v1.1.0/DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip) | [旧版安装、升级和截图](docs/pc-0.33.5.41.md) |

[发行说明](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v2.0.0)　·　[SHA-256 校验值](SHA256SUMS.txt)　·　[测试与构建说明](docs/pc-0.42.md)　·　[PC 移植团队下载归档](https://droneflames.fun/en/downloads/archive/)

> [!IMPORTANT]
> 请自行准备匹配的游戏或启动器。游戏版本以 `version_info.json` 为准，主菜单可能只显示 v0.42.12。补丁不会授予测试版或服务器访问权限。0.33 和 0.42 两代补丁的目录结构不同，请勿混装。

![启动器离线预览，中文首页包含版本概览、视频介绍和开始游戏按钮](docs/images/launcher-1.1.20/home.png)

*图片来自隔离的启动器界面预览，昵称、路径、时长和联网状态均为示例数据。*

## 游戏补丁

在游戏原有简体中文的基础上，补充部分工坊、菜单和 PC 提示，调整新闻标题与评论、外交信件和确认弹窗。名称词表包含 **49,061 种拼写**，对应 **23,478 个不同中文显示名**。转换只作用于显示，保留存档中的原始标识。

1. 从启动器的版本列表打开 **0.42.13.11** 的目录，退出游戏。找到与 `version_info.json` 同级的 `bin`，备份已有的 `override.cfg`、`dfzh_ui` 和重要存档。
2. 解压游戏补丁，将 **`bin/dfzh_ui`** 放入游戏的 `bin`。检查 `bin/dfzh_ui/main.gd`、`zh.json` 和 `names.json` 是否在同一目录。
3. 如果原来没有 `bin/override.cfg`，复制补丁里的同名文件。如果已经有配置，请保留原来的内容，在 `[autoload]` 段中添加下面一行。缺少该段时，先单独写一行 `[autoload]`。同一项只注册一次。

   ```ini
   DFChineseSupplement="*res://dfzh_ui/main.gd"
   ```

4. 使用原启动器进入游戏，在设置中选择**简体中文**。切换到其他语言时，补充翻译会停用。

**卸载**　退出游戏，移走本次添加的 `dfzh_ui` 和 `override.cfg`。手动合并过配置的玩家只需移除上述注册行。安装前有同名文件时，请还原自己的备份。详见[游戏补丁说明](pc-0.42/game/README.txt)。

## 启动器补丁

覆盖首页、设置、版本列表、已知版本的更新说明、部分博客内容、登录与联机提示，以及 **8 个视频和 10 个横幅**的标题和介绍。

1. 原启动器至少运行一次，让它建立本机配置。等待下载完成，保存正在编辑的内容，关闭游戏，并从系统托盘**完全退出启动器**。
2. 将启动器补丁完整解压到一个独立目录，保留 `Launcher-ZH.exe` 旁的 `data` 文件夹。
3. 双击 **`Launcher-ZH.exe`**，点「选择文件」，选择原来的 **`DroneFlamesLauncher.exe`**，再点「安装简中」。完成后使用原来的快捷方式打开启动器。
4. 如需还原，同样从托盘完全退出，重新运行补丁工具并点「还原原版」。更新启动器前建议先还原。请保留当前用户目录中的原始资源备份，详见[启动器补丁说明](pc-0.42/launcher/README.txt)。

社区工具未作 Windows 代码签名。可对照[校验值](SHA256SUMS.txt)，也可查看[工具源码](pc-0.42/launcher/LauncherPatch.cs)和[自行编译方法](docs/pc-0.42.md#编译启动器工具)。工具仅在本机运行，核对版本，备份原来的两套字体和两份媒体目录，应用两项界面偏好。遇到未知资源或非空个人外观定制时会停止。

| 启动器设置 | 联机登录提示 |
| --- | --- |
| [![中文版设置面板](docs/images/launcher-1.1.20/settings.png)](docs/images/launcher-1.1.20/settings.png) | [![未登录时可选离线游玩或登录并联机](docs/images/launcher-1.1.20/online.png)](docs/images/launcher-1.1.20/online.png) |

### 仍可能看到外文的地方

启动器基础语言仍显示 English 或 Русский。部分动态文字靠本地字体显示中文，搜索、复制、屏幕朗读、悬停和系统提示可能保留原文。后续公告、长句换行、第三方模组、玩家输入、未触发的随机事件和视频画面内嵌文字也可能出现外文。两个 ZIP 都附带 **`Guide.html`**，可离线查找 1,151 条中英俄对照。

### 和好友联机

两人使用相同的游戏版本，各自从原启动器登录。房主可在「多人游戏 → 在线 → 创建房间」选择「通过代码」，好友从「在线 → 输入代码」加入。同一网络也可以尝试 LAN。具体操作见包内 `Guide.html`。

补丁沿用原有登录和联机服务。此前单客户端已验证在线建房和 LAN 建房，**两个账号共同开局及进度同步尚未验证**。如需[反馈漏译或安装问题](https://github.com/Wizard-CY/DroneFlames-ZH-CN/issues/new)，请写明游戏和启动器版本、操作步骤及原文，上传截图前遮住账号、房间码和个人信息。

## 署名与致谢

| 项目 | 贡献者与来源 |
| --- | --- |
| 原作 DroneFlames | SNAIPIX STUDIO · 游戏设计 Oleksandr Kolesnyk，主要开发 Oleksandr Posmarenko，军事技术顾问 Mykyta Povar |
| PC 移植与原启动器 | [Drone Flames PC](https://droneflames.fun/) · [@droneflamesmod](https://t.me/droneflamesmod) |
| 简中补充、界面适配及维护 | **YunShan_You（悠云山）** · [Wizard-CY](https://github.com/Wizard-CY) |
| 早期移植与名称规则 | @good_boy_irl、@nufxa 及 [makkaX2/DroneFlames-PC-Port](https://github.com/makkaX2/DroneFlames-PC-Port) |
| 旧版中文词库与模组资料 | [zxw0627/droneflames-web](https://github.com/zxw0627/droneflames-web)、[模组目录](https://github.com/makkaX2/DroneFlames-Mods)及[目录所列作者](CREDITS.txt) |
| 启动器界面字体 | DF Han UI、DF Han Head 基于 Noto Sans SC 修改，采用 [SIL OFL 1.1](pc-0.42/launcher/OFL.txt) |

本项目由社区独立维护。原游戏和原有翻译的完整署名以游戏内名单为准。感谢原作者、移植团队和所有反馈问题的玩家。
