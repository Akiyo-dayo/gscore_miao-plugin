# gscore_miao-plugin

将 Yunzai `miao-plugin` 迁移为可在 GsCore 运行的简化插件（首版）。

## 已移植能力（v0.3.0）

- 帮助：`喵喵帮助` / `喵喵菜单`
- 版本：`喵喵版本`
- 设置：`#喵喵设置`
- 设置项：
  - `#喵喵设置面板服务 <auto|miao|enka|mgg|hutao|mys>`
  - `#喵喵设置面板图 <开启|关闭>`
  - `#喵喵设置组队 <开启|关闭>`
  - `#喵喵设置星级 <开启|关闭>`
  - `#喵喵设置逗号 <2-8>`
  - `#喵喵设置历史`
  - `#喵喵设置导出`
  - `#喵喵设置重置`
- 更新日志：`喵喵更新日志`
- 权限控制：支持游客开关（关闭后仅管理员可用）
- WebUI 配置项（GsCore 网页控制台）：
  - EnableHelp
  - EnableVersion
  - EnableMiaoSetting
  - HelpTitle
  - HelpSubTitle
  - AllowedPanelServers
  - DefaultPanelServer
  - AllowGuestUse
  - RecentHistoryLimit
  - UpdateLogLimit
  - EnableSettingExport
  - EnableSettingReset
  - MaxCommaGroup

## 目录

- `gscore_miao_plugin/` 插件主体
- `gscore_miao_plugin/config_default.py` WebUI 配置模型
- `gscore_miao_plugin/config.py` StringConfig 注册
- `gscore_miao_plugin/database.py` WebUI 数据表映射（用户配置/历史）

## 说明

原 `miao-plugin` 为 Yunzai 生态（Node.js）插件，和 GsCore（Python）运行时差异较大。
当前版本为 **功能语义迁移（v0.3）**，重点迁移命令形态、配置管理、更新日志与基础权限控制能力。

## 更新日志（内置）

完整变更记录见 `CHANGELOG.md`。

- v0.3.0
  - 帮助改为结构化命令分组展示
  - 新增 `#喵喵设置星级` 与 `#喵喵设置逗号`
  - 新增 `#喵喵设置导出` 与 `#喵喵设置重置`
  - 设置读取支持默认值合并
- v0.2.0
  - 增加 `喵喵更新日志`
  - 增加 `#喵喵设置历史`
  - 增加游客开关与管理员限制
  - 统一版本信息源
