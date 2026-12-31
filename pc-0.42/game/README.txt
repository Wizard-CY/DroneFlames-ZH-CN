DroneFlames 游戏简中补丁 v2.0.0
适用版本  Windows x64 PC 移植版 0.42.13.11
原作 SNAIPIX STUDIO · PC 移植 @droneflamesmod · 汉化 YunShan_You（悠云山） / Wizard-CY

只想汉化启动器的玩家，请下载单独的 Launcher 1.1.20 补丁。
游戏和启动器均需自行准备。原版已有简体中文，本补丁补充部分缺失或不自然的显示文本。

安装

1. 在启动器的版本列表找到 0.42.13.11，打开该版本的目录，退出游戏。
   这个目录内应同时有 version_info.json、PLAY.cmd 和 bin。
   请用记事本确认 version_info.json 中的 version 为 0.42.13.11。
   主菜单可能显示 v0.42.12，以版本文件为准。不能将旧版 0.33 的补丁混用。

2. 解压本补丁，备份目标 bin 下已有的 override.cfg、dfzh_ui 和重要存档。
   将补丁 bin 里的 dfzh_ui 文件夹放进游戏的 bin。请勿把第二层 bin 套在 bin 里面。
   将 main.gd、zh.json 和 names.json 保留在同一个 dfzh_ui 文件夹中。

3. 如果游戏的 bin 里没有 override.cfg，复制补丁中的 bin/override.cfg 即可。
   已有该文件时请勿覆盖。在原有 [autoload] 段中加入下面一行，缺少该段时先补上段名。
   如果已有 DFChineseSupplement，请先核对原来的文件，避免重复注册。

   DFChineseSupplement="*res://dfzh_ui/main.gd"

4. 用原启动器启动游戏，在设置中选择简体中文。切到其他语言会停用补充翻译。
   如果已经装有同一套 0.42.13.11 简中补充，无需重复安装。

目录核对

  0.42.13.11/
    version_info.json              游戏原文件
    bin/
      DroneFlames.exe              游戏原文件
      DroneFlames.pck              游戏原文件
      override.cfg                 新增或手动合并
      dfzh_ui/
        main.gd
        names.json
        zh.json

覆盖范围

  部分工坊与菜单、PC 提示、媒体新闻与评论、外交信件与弹窗，以及部分国家和城市名。
  49,061 种名称写法中包含同一名称的不同拼法。补丁只更改名称显示，不改存档中的名称标识。
  玩家自定义内容、未触发的随机事件、第三方模组、更新的在线内容和视频画面可能保留原文。
  游戏脚本内部修订号为 1.0.0，v2.0.0 是本仓库同时提供游戏和启动器补丁的发行编号。

停用、还原与更新

  退出游戏。若 override.cfg 由本包新增，可将它和 dfzh_ui 移出 bin。
  若手动合并过配置，只移除上面的注册行。若安装前已有同名文件，请还原自己的备份。
  更新游戏前请备份 %APPDATA%\DroneFlames_Beta_PC\saves。更新后要重新核对版本。
  不需要删除存档、退出账号或更改游戏网络设置。

帮助

  浏览器打开 Guide.html 可离线查询 1,151 条中英俄对照并查看联机步骤。
  联机由原版提供。两个账号共同开局和进度同步尚未完成验证。
  完整署名见 CREDITS.txt，解压文件校验值见 SHA256SUMS.txt。
  https://github.com/Wizard-CY/DroneFlames-ZH-CN
