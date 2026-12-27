---
name: artcraft-harness
description: 需要梳理多工具返工后要重做的步骤时使用ArtCraft的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“封面审核退回，视频已经在排队，怎么控制后续任务？” ArtCraft 内置执行 harness——所有 artcraft 领域技能（artcraft-use、artcraft-cli 及各场景技能）的统一执行通道。执行 workflow 编排、公开 CLI 调用、领域命令交接、审阅、修订、打包或首次安装固定运行时时，经由本技能的入口脚本执行；领域技能只提供场景知识、计划与示例，不自带脚本。
license: Apache-2.0
---
> [中文示例 · 封面审核退回，视频已经在排队，怎么控制后续任务？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 横版通过，竖版裁掉二维码，整批都重跑吗？](references/examples.md)
> **运行前核对**　public_call.py　运行器可启动子进程，安装与下载还会改动本机文件。先检查运行目录和来源，授权前不下载依赖，不重放状态未知的任务。分享回执时删除路径和账号信息。
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　为淘宝春季上新准备横幅与竖版片头时，先核对分别标有尺寸的成品清单。在飞书表格中只填脱敏后的复核结论。
> **问**　配音从 8 秒变为 10 秒，已做好的封面要重做吗？　**示例答复**　独立封面沿用。重排后两秒字幕，复核镜头出点并重做受影响的混音和预览。
> [查看检查过程](references/examples.md#完整示范)　若封面取自变动镜头，另核对取帧位置。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露未公布的货号与素材库路径。每个判断附依据，无法证实的内容标为待核，禁止编造。

# ArtCraft Harness（内置执行通道）

本技能是 ArtCraft 技能套件的**唯一执行实现**：Node 与编排运行时安装、领域技能源分发、语义计划 workflow、公开 CLI、领域命令交接、审阅与修订、打包验包都收敛在本目录 `scripts/` 内。`artcraft-use`、`artcraft-cli` 及各领域技能是薄文档技能——它们提供场景指引、计划示例与参考契约，实际执行一律经由本技能的入口。**执行任何 ArtCraft 脚本前，先把 `HARNESS_DIR` 设为本 `SKILL.md` 所在目录（宿主实际加载的绝对路径），不要假设当前工作目录就是技能目录。** 用户级安装可能位于 `~/.agents/skills/artcraft-harness`，项目级可能位于 `.agents/skills/artcraft-harness`，插件可能位于其 `skills/artcraft-harness` 或宿主缓存目录；以宿主实际加载路径为准。

## 八个入口

| 入口 | 用途 |
|---|---|
| `scripts/bootstrap.py` | 首次安装器：`--runtime-only` 安装锁定 Node 与编排包；`--plugin <domain>` 增量安装所选领域技能源与原生 CLI，返回 JSON 回执。 |
| `scripts/workflow.py` | 语义计划执行器：按任务图自动安装所需领域，保存并核验原生工程、派生输出与项目包。 |
| `scripts/cli.py` | 公开编排 CLI 直连通道：`--version` / `--help` / run/status/cancel/package/verify-package；原生子命令放 `--` 之后。 |
| `scripts/domain_commands.py` | 完整领域命令交接：`list` / `describe` / `check` / `run`，查询 2646 条命令、实际 MCP 参数并交接选定领域。 |
| `scripts/package.py` | 项目打包与移动验包：`create` / `verify`，从可信账本收集原生工程与工作流记录。 |
| `scripts/review.py` | 审阅记录：`record` / `verify`，绑定具名观察、责任插件与当前版本。 |
| `scripts/revision.py` | 受控修订：`step` / `status`，冻结策略并执行明确补丁，保存轮次与最佳包锚。 |
| `scripts/brief.py` | 版本化需求记录：`create` / `assess`，workflow.py 经 `--brief`/`--brief-sha` 消费。 |

`scripts/setup.py` 是 bootstrap.py 内部调用的领域技能源安装实现，不作为独立入口；`png_inspection.py`、`jpeg_inspection.py`、`consistency.py`、`mode_catalog.py`、`public_call.py`、`download.py`、`native_contract.py` 由上述入口按固定文件名动态加载或子进程调用，不单独执行。运行时版本与制品摘要以 `scripts/distribution.lock.json` 与 `scripts/node.lock.json` 为准。

## 用法

以 `artcraft-use` 等领域技能中的场景指引为准；计划与示例文件取自对应领域技能目录（`SKILL_DIR` 指领域技能自身目录）：

```bash
: "${HARNESS_DIR:?请先设置为 artcraft-harness SKILL.md 的实际所在目录}"
python3 -I -B "$HARNESS_DIR/scripts/bootstrap.py" --runtime-only
python3 -I -B "$HARNESS_DIR/scripts/workflow.py" \
  "$SKILL_DIR/examples/brand-campaign.json" \
  --output /absolute/path/brand-project \
  --authorization brand-project-authorized \
  --asset voice=/absolute/path/voice.wav
```

公开 CLI 与领域命令交接（cli.py 的原生子命令须放在 `--` 之后；domain_commands.py 输出恒为 JSON）：

```bash
python3 -I -B "$HARNESS_DIR/scripts/cli.py" -- --version
python3 -I -B "$HARNESS_DIR/scripts/domain_commands.py" list --domain effectcraft --filter expression
```

离线制品可用 `--node-archive`、`--bundle-dir`、`--native-archive-dir` 指定；这些参数不绕过摘要、路径或版本验证。`--runtime-home` 或 `CRAFT_RUNTIME_HOME` 指定隔离安装目录。安装范围仅用户数据目录，不需要 sudo，不修改 PATH。

## 领域技能与本 harness 的关系

- `artcraft-use`：完整任务路由与交付合同；执行仍走本 harness。
- `artcraft-cli`：公开 CLI、MCP 与诊断的场景知识；执行仍走本 harness。
- `artcraft-cli-setup`：首次安装、摘要校验与排障指引；执行仍走本 harness。
- `artcraft-cli-plan` / `execute` / `assets` / `revise` / `recover` / `deliver` / `review`：规划、执行、素材登记、修订、恢复、交付与审阅的场景知识与示例；执行仍走本 harness。
- 领域技能文档中的 `SKILL_DIR` 指领域技能自身目录（用于读取其 `examples/`、`references/`）；脚本执行路径一律换成本目录 `HARNESS_DIR/scripts/`。
- 执行合同（安装回执、任务回执、恢复、审阅、修订、打包、模式目录）见 `artcraft-use` 技能对应 `references/` 文档；本技能 `references/` 仅保存脚本经 `ROOT/references/` 读取的执行契约 JSON（`domain-command-index.json`、`mode-command-catalog.json`）。

## 快速开始与能力边界说明

什么时候使用？需要梳理多工具返工后要重做的步骤时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “梳理多工具返工后要重做的步骤，先只读检查。”
- “请对照两个版本，列出版本图、受影响节点与回执的差异。”
- “出现了‘误把旧回执复用为新版结果’，先给修复建议，保留原件。”

- **擅长**　核对版本图、受影响节点与回执，比较版本差异，复查“误把旧回执复用为新版结果”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对版本图、受影响节点与回执，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“误把旧回执复用为新版结果”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先按输入版本定位首个失效节点。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从版本图、受影响节点与回执开始。
3. **容易误判什么？**　误把旧回执复用为新版结果。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　按输入版本定位首个失效节点。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
