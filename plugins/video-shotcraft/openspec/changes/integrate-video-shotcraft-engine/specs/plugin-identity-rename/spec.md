## Purpose

完成插件从 `video-factory` 到 `video-shotcraft` 的全链身份更名与多宿主清单同步，同时修复既有钩子路径缺陷并保持对历史 `VideoPlan` v1.0/v1.1 的兼容。

## ADDED Requirements

### Requirement: Consistent video-shotcraft identity across all host manifests
插件根目录 `plugin.json`、`package.json`、`.codex-plugin/plugin.json`、`.zcode-plugin/plugin.json`、`kimi.plugin.json`、`dsh/package.json`、`dsh/lib/index.js` 以及 `full-aigc-plugins/catalog.json` MUST 统一使用 `video-shotcraft` 作为不可变插件 ID。

#### Scenario: All host manifests and marketplace catalogs match
- **WHEN** 运行市场同步与一致性校验脚本（`sync-marketplaces.mjs`、`validate-dsh-index.mjs`）
- **THEN** 所有宿主清单与市场索引中的 `video-shotcraft` ID、版本号与技能列表完全一致且无报错

### Requirement: Self-integrity hook points to actual CLI entrypoint
`hooks/env_check.py` MUST 检查实际存在的 CLI 入口文件（`src/cli.mjs` / `bin/video-shotcraft`），而非不存在的 `scripts/cli.mjs`。

#### Scenario: Clean SessionStart hook execution
- **WHEN** 宿主触发 `SessionStart` 钩子运行 `hooks/env_check.py`
- **THEN** 完整包环境下钩子静默退出（退出码 0，无误报告警）
