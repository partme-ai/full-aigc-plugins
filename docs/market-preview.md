# 多宿主验证分支

验证入口为 `https://github.com/partme-ai/full-aigc-plugins.git` 的 `verify-aigc-20261227` 分支。它覆盖 16 个 AIGC 插件。不要将这组索引作为正式发布配置合并。原有正式快照仍在 `plugins/<名称>`，通用验证包位于 `plugins/preview/<名称>`。Codex 0.180.0 通过同仓的 `plugins/codex/<名称>` 加载 1.0.0 兼容副本，两者技能逐文件一致。原正式目录、发行标签、办公市场归属和供应商权限保持不变。

## 验证方法

单独设置临时的宿主配置目录，避免覆盖用户已添加的同名市场。Codex 示例使用空的临时目录。

```sh
export CODEX_HOME="$(mktemp -d)"
codex plugin marketplace add https://github.com/partme-ai/full-aigc-plugins.git --ref verify-aigc-20261227 --json
codex plugin add dreamina-design@full-aigc-plugins --json
codex plugin list --json
```

其他宿主应使用同一个仓库、分支和市场名。Kimi 清单为 `kimi-marketplace.json`，Antigravity 清单为 `antigravity/marketplace.json`（含同仓 ZIP 的 SHA-256）。Claude、CodeBuddy、Cursor 使用各自的市场清单。ZCode 使用根清单。仅支持默认分支的客户端须先确认其同步结果和版本。不能用独立插件仓、手动复制或加载本地目录替代安装验收。

在从上述入口同步的验证分支执行 `node scripts/dsh-install.mjs --preview --list` 查看 DSH 预览目录，使用 `--preview --profile <临时配置名> --all --dry-run` 复核同一 Git 提交的子目录。去掉 `--dry-run` 才执行安装。未传 `--preview` 时仍使用正式索引。

## 构建与完整性

`scripts/preview-inputs.json` 固定来源。开发工作区的 `build_preview.py` 结合已同步的即梦、EasyEDA 快照以及剪辑编辑器构建清单，生成本地对照包。`stage_preview.py` 从对照包生成独立目录，排除 13 个已归属办公市场的插件。只在验证分支使用生成的索引。源锁与安装包不同的技能在 `ai.partme/` 记录原锁及变更摘要。EasyEDA 的 V2 示例工程展开目录另以 ZIP 完整保存，避免 Windows 检出路径超限。

按 [Agent Plugins 1.1.0](https://agent-plugins.org/specification) 和 [Agent Skills](https://agentskills.io/specification) 校验。在已含 Python、PyYAML、jsonschema 和 Node.js 的环境，把 [官方 Schema](https://agent-plugins.org/schemas) 的 plugin、mcp 和 hooks 三个 1.1.0 文件置于同一目录，运行 `python3 -B scripts/check_preview.py . --schemas <目录>`。检查不会安装插件或提交生成任务。宿主发现、授权、服务握手和成品验收分别核实。

## 渠道差异

Antigravity 仍使用 1.1.0。为避免 64 字符工具名限制，Blender、即梦设计、剪映时间轴在该宿主上的 MCP 服务名分别为 `b`、`d`、`j`，工具本名不变。超过 24,000 字节的技能按连续章节分段，正文链接的章节仍为必读内容。

验证分支的正式入口副本位于 `channels/production/`，执行 `python3 -B scripts/check_release_channel.py` 可在独立目录重跑正式发布校验。不要在验证分支根目录使用正式市场的 `--write` 生成命令。

Antigravity CLI 可直接批量读取分支中的市场目录。不要省略目录，省略后会发现正式渠道的旧包。

```sh
agy plugin install https://github.com/partme-ai/full-aigc-plugins/tree/verify-aigc-20261227/antigravity/bulk
agy plugin list --json
```

ZCode 对 GitHub 源码归档有 200 MiB 上限，并且最多接受 20,000 个条目。源码归档仅分发标准预览包及原始正式包。Codex 请用上面的 Git 市场命令直接同步兼容副本。Antigravity 通过 Git 克隆上面的分支路径，或按清单读取同仓 ZIP。重新生成、检查所有宿主包时请使用完整 Git 克隆。

## DeepSeek Harness 发现页

在临时配置中打开自定义插件索引后，添加 [同仓验证索引](https://raw.githubusercontent.com/partme-ai/full-aigc-plugins/verify-aigc-20261227/dsh/preview.json)。索引固定到已同步的 Git 提交，使用实际的组合包名。正式索引仍位于 `dsh/index.json`。

更新验证包后，先提交并同步插件内容，再从本市场 Git 克隆运行 `python3 -B scripts/check_preview_channels.py --pin HEAD`。检查索引变更后提交。省略 `--pin` 只检查索引和归档，不写文件。归档大小为本地 Git 估算，最终由 ZCode 下载结果确认。
