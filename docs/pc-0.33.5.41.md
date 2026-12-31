# DroneFlames PC 0.33.5.41 简体中文补丁

[返回首页查看 PC 0.42 和启动器补丁](../README.md)

**v1.1.0 修复了工坊、对局弹窗和国家列表里的俄文残留。** 适用于 **Windows PC 移植版 0.33.5.41**，默认使用简体中文。补丁由社区独立制作，需自行准备游戏本体。

**汉化适配与维护**　YunShan_You（悠云山）　·　[完整署名](credits-0.33.5.41.txt)

**[下载汉化补丁 ZIP · v1.1.0](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/download/v1.1.0/DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip)**　·　[发行说明](https://github.com/Wizard-CY/DroneFlames-ZH-CN/releases/tag/v1.1.0)　·　[校验值](../SHA256SUMS.txt)

> [!IMPORTANT]
> 先用记事本打开游戏目录下的 `version_info.json`，确认 `version` 为 `0.33.5.41`。该版本的主菜单底部可能显示 `0.33.5.39`，请以版本文件为准。补丁只支持上述 PC 版本，游戏本体请自行准备。

![中文主菜单，可见开始游戏、多人游戏、模组、教程和设置](images/main.png)

## 从 v1.0.0 或 v1.0.1 升级

退出游戏，备份旧版的 `df_zh/texts.zip`。从下载的 ZIP 中取出同名文件，替换游戏目录下的 **`df_zh/texts.zip`**，然后重新启动。引导脚本和安装配置沿用旧版，无需删除存档或重装游戏。

## 首次安装

1. 退出游戏，打开包含 `DroneFlames.exe` 的文件夹。若已有 `override.cfg` 或 `df_zh`，请先备份并确认其来源，避免覆盖其他扩展。
2. 解压上方下载的补丁 ZIP。把里面的 **`override.cfg` 和整个 `df_zh` 文件夹** 放到 `DroneFlames.exe` 旁边。保留 `df_zh` 里的 `texts.zip`，不要再解压它。
3. 使用原来的快捷方式或 `Start_DroneFlames.bat` 启动。无需打开模组功能。想继续使用当前汉化时，更新提示请选择 **稍后再说 / 取消下载**。

压缩包内的 `CREDITS.txt` 记录了原作、移植和汉化的署名，无需复制到游戏目录。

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

如果下载了 GitHub 自动生成的源码压缩包，请打开其中的 [patch](../patch) 文件夹，只复制其内部的两项。不要把仓库目录或名为 `patch` 的外层文件夹放进游戏目录。

## 汉化效果

### v1.1.0 修复了哪些漏译

| 位置 | 现在可以看到的中文内容 |
| --- | --- |
| 创意工坊（模组与本地地图） | 当前目录中 16 个模组的名称、介绍、详情和标签，本地地图的地形与陆地占比，以及安装、更新和审核提示 |
| 游戏内通知 | 军团与城市事件、建造失败原因、资源瓶颈、外交提案和收件箱中的条约效果 |
| 国家与城市 | 外交列表及国家详情、贸易伙伴和积分榜中的国名，包括分裂后带方位的国名。改名框也会显示游戏生成的中文城名 |
| 其他界面 | 建图和读档中的动态提示、外观与称号、部分模组的对局提示 |

| 模组目录 | 游戏内通知 |
| --- | --- |
| [![模组目录中的中文名称、介绍与作者](images/workshop.png)](images/workshop.png) | [![对局顶部显示军团与城市的中文消息](images/notice.png)](images/notice.png) |
| **外交列表** | **条约提案** |
| [![外交列表中的国家名称](images/countries.png)](images/countries.png) | [![收件箱中显示互不侵犯条约和违约后果](images/treaty.png)](images/treaty.png) |

点击图片可看大图。截图来自单机测试对局，通知与提案由测试触发。模组原作者的署名保留在界面中。

### 菜单和教程

| 选择语言 | 新建对局 |
| --- | --- |
| [![语言菜单中的简体中文选项](images/language.png)](images/language.png) | [![新对局中的国旗、地图和开局选项](images/setup.png)](images/setup.png) |

主菜单、设置与键位、开局、建设、经济、军事、防空、舰队、贸易、外交和存档等界面均已适配。程序生成的国名、城市名等有 23,478 个中文显示名。

**教程** 提供 139 条中文讲解。播放、暂停或拖动进度条时，旁边的金色标记会指向当前步骤。按空格暂停，上下方向键切换视频，Esc 返回。保留了原视频和声音，画面中仍可见内嵌的外文。

![经济入门视频与同步中文讲解](images/tutorial.png)

## 切换语言和卸载

- **切换语言**　进入「设置 → 语言」选择「简体中文」。英文界面对应 Settings → Language。
- **临时停用**　退出游戏，把本补丁的 `override.cfg` 改名为 `override.cfg.df_zh_off`。恢复原名即可重新启用。
- **卸载或升级游戏**　退出游戏，移走本补丁的 `override.cfg` 和 `df_zh` 文件夹。如果安装前另有配置，请还原备份。无需删除存档和游戏设置。

仅在手动切换语言后，补丁才会将偏好写入独立的 `df_zh_language.cfg`。停用补丁后，原版继续使用原有的语言设置。

## 已知范围与反馈

本次复测了同一组 67 个界面状态。旧版有 82 条不同的文本含俄文字母，新版在这组界面中未再检出。另检查了单机建都、改名、存读档、原版读取测试存档和 22 段视频讲解。详见[测试范围与限制](notes.md#验证范围)。

多人部分只检查了本地菜单和登录、注册界面，未实联对战。玩家输入、后来更新的公告或模组内容、模组自行绘制的文字，以及原视频画面里的文字仍可能显示原文。

欢迎[提交错译或显示问题](https://github.com/Wizard-CY/DroneFlames-ZH-CN/issues/new)。请附上游戏版本、进入该界面的步骤及去除个人信息的截图。

## 署名与致谢

| 项目 | 贡献者与来源 |
| --- | --- |
| 原作《DroneFlames》 | SNAIPIX STUDIO · 游戏设计 Oleksandr Kolesnyk，主要开发 Oleksandr Posmarenko，军事技术顾问 Mykyta Povar |
| PC 移植 | `@good_boy_irl`、`@droneflamesmod` 社区，加载页列出的主开发者为 `@nufxa` · [makkaX2/DroneFlames-PC-Port](https://github.com/makkaX2/DroneFlames-PC-Port) |
| 模组资料 | [模组目录](https://github.com/makkaX2/DroneFlames-Mods)及[作者署名](credits-0.33.5.41.txt) |
| 基础中文词库 | [zxw0627/droneflames-web](https://github.com/zxw0627/droneflames-web) 中的 `zh.po` |
| 本版汉化适配与维护 | **YunShan_You（悠云山）** |

[完整署名](credits-0.33.5.41.txt)　·　[来源、适配说明与校验方法](notes.md)
