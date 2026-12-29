# DroneFlames 简体中文补丁

适用于 **Windows PC 移植版 0.33.5.41** 的非官方汉化。安装后默认显示简体中文，游戏内的 22 段视频教程也有了跟随播放进度的中文讲解。

**汉化适配与维护**　YunShan_You（悠云山）　·　[完整署名](CREDITS.txt)

**[下载汉化补丁 ZIP · v1.0.1](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/download/v1.0.1/DroneFlames-ZH-CN-PC-0.33.5.41-v1.0.1.zip)**　·　[发行说明](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.0.1)　·　[校验值](SHA256SUMS.txt)

> [!IMPORTANT]
> 先用记事本打开游戏目录下的 `version_info.json`，确认 `version` 为 `0.33.5.41`。该版本的主菜单底部可能显示 `0.33.5.39`，请以版本文件为准。补丁只支持上述 PC 版本，游戏本体请自行准备。

![中文主菜单，可见开始游戏、多人游戏、模组、教程和设置](docs/images/main.png)

## 安装

1. 退出游戏，打开包含 `DroneFlames.exe` 的文件夹。若已有 `override.cfg` 或 `df_zh`，请先备份并确认其来源，避免覆盖其他扩展。
2. 解压上方下载的补丁 ZIP。把里面的 **`override.cfg` 和整个 `df_zh` 文件夹** 放到 `DroneFlames.exe` 旁边。保留 `df_zh` 里的 `texts.zip`，不要再解压它。
3. 使用原来的快捷方式或 `Start_DroneFlames.bat` 启动。无需打开模组功能。想继续使用当前汉化时，更新提示请选择 **稍后再说 / 取消下载**。

压缩包内的 `CREDITS.txt` 记录了原作、移植和汉化的署名，无需复制到游戏目录。已安装 v1.0.0 的玩家无需重装。

安装后，目录中应能看到这些文件。

```text
DroneFlames.exe
DroneFlames.pck
version_info.json
override.cfg          ← 补丁
df_zh/                ← 补丁
├── boot.gd
└── texts.zip
```

如果下载了 GitHub 自动生成的源码压缩包，请打开其中的 [patch](patch) 文件夹，只复制其内部的两项。不要把仓库目录或名为 `patch` 的外层文件夹放进游戏目录。

## 汉化效果

| 选择语言 | 新建对局 |
| --- | --- |
| [![语言菜单中的简体中文选项](docs/images/language.png)](docs/images/language.png) | [![新对局中的国旗、地图和开局选项](docs/images/setup.png)](docs/images/setup.png) |

主菜单、设置与键位、开局、建设、经济、军事、防空、舰队、贸易、外交和存档等界面均已适配。程序生成的国名、城市名等有 23,478 个中文显示名。

**教程** 提供 139 条中文讲解。播放、暂停或拖动进度条时，旁边的金色标记会指向当前步骤。按空格暂停，上下方向键切换视频，Esc 返回。保留了原视频和声音，画面中仍可见内嵌的外文。

![经济入门视频与同步中文讲解](docs/images/tutorial.png)

## 切换语言和卸载

- **切换语言**　进入「设置 → 语言」选择「简体中文」。英文界面对应 Settings → Language。
- **临时停用**　退出游戏，把本补丁的 `override.cfg` 改名为 `override.cfg.df_zh_off`。恢复原名即可重新启用。
- **卸载或升级游戏**　退出游戏，移走本补丁的 `override.cfg` 和 `df_zh` 文件夹。如果安装前另有配置，请还原备份。无需删除存档和游戏设置。

仅在手动切换语言后，补丁才会将偏好写入独立的 `df_zh_language.cfg`。停用补丁后，原版继续使用原有的语言设置。

## 已知范围与反馈

已在 Windows 下验证单机建都、城市改名、存档读写和原版读取测试存档。多人部分只检查了本地菜单和登录界面，未进行实联对战。玩家消息、第三方模组、动态公告和少数运行时拼接的文本仍可能出现原文。

欢迎[提交错译或显示问题](https://github.com/Wizard-CY/DroneFlames-ZH-CN/issues/new)。请附上游戏版本、进入该界面的步骤及去除个人信息的截图。

## 署名与致谢

| 项目 | 贡献者与来源 |
| --- | --- |
| 原作《DroneFlames》 | SNAIPIX STUDIO · 游戏设计 Oleksandr Kolesnyk，主要开发 Oleksandr Posmarenko，军事技术顾问 Mykyta Povar |
| PC 移植 | `@good_boy_irl` 与 `@droneflamesmod` 社区 · [makkaX2/DroneFlames-PC-Port](https://github.com/makkaX2/DroneFlames-PC-Port) |
| 基础中文词库 | [zxw0627/droneflames-web](https://github.com/zxw0627/droneflames-web) 中的 `zh.po` |
| 本版汉化适配与维护 | **YunShan_You（悠云山）** |

[完整署名](CREDITS.txt)　·　[来源、适配说明与校验方法](docs/notes.md)
