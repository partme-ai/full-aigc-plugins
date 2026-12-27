---
name: blender-recover
description: 需要定位最近可恢复的场景版本时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“崩溃后发现两个自动保存版本，怎么选？” Rollback a failed Blender milestone or resume from the latest confirmed checkpoint without replaying uncommitted commands. 需要定位最近可恢复的场景版本时使用。
---
> [中文示例 · 崩溃后发现两个自动保存版本，怎么选？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender Recovery

Inspect transaction and checkpoint state first. Roll back the active transaction and require
`restoration=confirmed` before continuing. After a crash, reopen the latest committed checkpoint
and replay committed idempotent requests only.

Never retry a timed-out mutation whose status is unknown. Query status first. If restoration
fails, stop mutations and preserve the recovery evidence.

## 快速开始与能力边界说明

什么时候使用？需要定位最近可恢复的场景版本时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “定位最近可恢复的场景版本，先只读检查。”
- “请对照两个版本，列出检查点、未保存对象和源工程标识的差异。”
- “出现了‘把恢复副本覆盖到原工程’，先给修复建议，保留原件。”

- **擅长**　核对检查点、未保存对象和源工程标识，比较版本差异，复查“把恢复副本覆盖到原工程”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对检查点、未保存对象和源工程标识，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把恢复副本覆盖到原工程”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先单独打开候选并对照关键对象。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从检查点、未保存对象和源工程标识开始。
3. **容易误判什么？**　把恢复副本覆盖到原工程。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　单独打开候选并对照关键对象。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
