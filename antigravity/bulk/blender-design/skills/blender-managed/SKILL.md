---
name: blender-managed
description: 需要核查受管 Blender 实例能否复用时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“我正在手工改模型，能另开一个会话做预览吗？” 需要新建受控的前台会话或打开已授权工程时使用。
---
> [中文示例 · 我正在手工改模型，能另开一个会话做预览吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 两个进程都打开同名工程，可以关较早的吗？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　复核京东商品页的旋转展示图时，先核对工程修订号与目标机位。在飞书表格中只填脱敏后的复核结论。
> **问**　昨天开的受管实例还在，能直接接着做吗？　**示例答复**　先只读查询实例。工程一致且无冲突任务时可复用，有未保存的陌生内容时保留现场并另选会话。
> [查看检查过程](references/examples.md#完整示范)　无响应时优先找恢复文件，不强制关闭。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 托管 Blender 会话

需要新建受控的前台会话或打开已授权工程时使用。从插件根目录执行 `python3 scripts/launch_harness.py --session-id <unique-id> --output-root <approved-root>`，占位符分别换成唯一会话标识和已批准根目录。工程路径必须指向已授权的普通 `.blend` 文件，新设计可省略。

- 自动任务得到授权后添加 `--execution-mode auto_with_budget`，根据实际格式重复提供 `--export-format blend --export-format mp4`。只有用户允许原创替代资产时才加 `--allow-designed-proxies`。
- 只读会话添加 `--execution-mode review_only`。省略模式时保留交互方式。启动器以前台模式执行 `scripts/managed_bootstrap.py`，启用 `--disable-autoexec`。不要改 Blender 偏好。
- 等待权限为 `0600` 的私有会话描述文件就绪，再用 `harness_cli.py` 通信。保留 Blender 进程直至用户关闭或批准 `session.close`。启动失败不得回退到未经复核的任意 Python。

检查 `session.status` 返回的模式。临时 Codex Live Session 面板和视口标题栏可查看进度并接管。界面复查用 `view.set`、`view.focus`、`playback.set_frame` 和 `playback.set`，不用专家脚本。缺前台视口时明确告知用户当前不可见。详细条件见[前台命令说明](references/foreground-policy.md)。

[对照原说明](guide.original.md)（凭据示例已安全化，授权与操作步骤以本页为准）。

## 快速开始与能力边界说明

什么时候使用？需要核查受管 Blender 实例能否复用时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核查受管 Blender 实例能否复用，先只读检查。”
- “请对照两个版本，列出实例归属、应用版本和工程路径的差异。”
- “出现了‘误关用户自行打开的实例’，先给修复建议，保留原件。”

- **擅长**　核对实例归属、应用版本和工程路径，比较版本差异，复查“误关用户自行打开的实例”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对实例归属、应用版本和工程路径，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“误关用户自行打开的实例”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先只操作本任务明确拥有的实例。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从实例归属、应用版本和工程路径开始。
3. **容易误判什么？**　误关用户自行打开的实例。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　只操作本任务明确拥有的实例。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
