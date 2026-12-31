DroneFlames 启动器简中补丁 v2.0.0
适用版本  Windows x64 DroneFlames Launcher 1.1.20
原作 SNAIPIX STUDIO · PC 移植 @droneflamesmod · 汉化 YunShan_You（悠云山） / Wizard-CY

本包只调整启动器界面。游戏内的补丁请使用配套的 PC 0.42.13.11 下载项。
请自行准备原启动器。补丁不负责下载游戏、登录账号、启动服务或修改网络设置。

安装

1. 使用当前 Windows 用户先运行一次原启动器，让它创建自己的设置文件。
   如果正在下载或编辑主页，请先完成操作并保存。退出游戏，从系统托盘完全退出启动器。
   只关闭窗口有可能仍在后台运行。

2. 将整个补丁解压到独立目录，保留 Launcher-ZH.exe 旁的 data 文件夹。
   不要直接覆盖原启动器目录，也不要在 ZIP 内运行。
   双击 Launcher-ZH.exe，点“选择文件”，找到原版 DroneFlamesLauncher.exe。
   请勿选择游戏的 DroneFlames.exe 或补丁工具本身。

3. 点击“安装简中”。提示完成后，继续用原来的启动器或快捷方式启动。
   本工具不需要账号密码，不会自动打开游戏。首次应用后可在首页核对“版本”和“开始游戏”。
   设置里的基础语言仍列出 English 和 Русский，建议使用 English。

还原

  从托盘完全退出启动器，再打开 Launcher-ZH.exe，选中同一个原启动器，点“还原原版”。
  更新或重装原启动器前建议先还原。已升级时请勿强行套用本补丁。
  备份只含当前 1.1.20 的两份原字体与两份媒体目录文件。请保留它们，直到还原成功。
  备份目录为 %LOCALAPPDATA%\DroneFlamesLauncher\DFZH-Restore-1.1.20。
  如果原界面由其他整合包或工具安装，请用原来的方式还原，避免交叉覆盖。

工作方式

  工具核对原程序和界面文件的 SHA-256，修改 ui/assets 下两份字体及两份媒体目录。
  它使用当前 Windows 用户的 %LOCALAPPDATA%\DroneFlamesLauncher\config.json，
  只写入 mcp_custom_css 和 mcp_element_overrides 两项外观偏好。
  还原时将本补丁的两项偏好恢复为空值。已有的非空个人定制不会被覆盖。
  外观设置由同一 Windows 用户的启动器共用。工具不启用 MCP，不安装系统字体，
  不修改启动器主程序、Guard、游戏或存档，不读取单独的账号文件，也不发送任何网络请求。

常见问题

  文件不符或出现个人定制提示时，先核对版本、目录及已有补丁。不要强行替换已有资源。
  请使用可写的本地实际目录。工具遇到符号链接、目录联接、文件锁定或未知文件时会停止。
  如缺少备份，请使用安装时的 Windows 用户，或通过原发行方的安装包恢复原始资源。
  本社区工具没有 Windows 数字签名，需 Windows 自带的 .NET Framework 4.x。
  可先比对 SHA-256，或审阅随包的 LauncherPatch.cs 并按仓库说明自行编译。

翻译范围

  覆盖首页、常用设置、版本说明和更新日志、媒体标题和介绍、部分博客与常见弹窗。
  部分动态文字由界面字体在显示时转换，复制、搜索、朗读或悬停时仍可能遇到原文。
  新的服务器返回消息、个别长句或换行、系统弹窗和图片或视频内嵌的文字未必显示为中文。
  浏览器打开 Guide.html 即可离线搜索中英俄对照并查看联机说明。

  完整署名见 CREDITS.txt，字体许可见 OFL.txt，解压文件校验值见 SHA256SUMS.txt。
  https://github.com/Wizard-CY/DroneFlames-ZH-CN
