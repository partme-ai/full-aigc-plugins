---
name: blender-quality-validation
description: 需要检查交付前模型质量时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“打印模型看起来封闭，能直接交付吗？” Measure Blender geometry, character, prop, collision, motion, and camera acceptance criteria against explicit objects, frames, proxies, and tolerances. 需要检查交付前模型质量时使用。
---
> [中文示例 · 打印模型看起来封闭，能直接交付吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender quality validation

Use only explicit targets and intent supplied by the task: objects, armature bones, frame intervals, contact points, collision proxies and numeric limits. Do not infer every performance intention from scene geometry.

Run the relevant `validation.*` checks and return the measured value, affected object or bone, frame range, limit and pass/fail result. Character work commonly combines limb length, planted-foot drift, prop handoff and floor penetration; camera work adds visibility and motion-discontinuity checks.

Technical thresholds are necessary but do not replace visual review. After numeric checks, inspect silhouette, balance, contact readability and composition. If a check lacks a required proxy or frame interval, identify that exact missing input; do not silently broaden the target set.

## 什么时候使用（When to Use）

任务给出几何、角色、道具、碰撞、运动或相机的可测验收标准，需要形成通过/失败证据时使用。

## 输入与前置条件（Prerequisites）

- 显式目标对象、骨骼、帧区间、接触点、代理体、单位和容差。
- 验收标准必须来自任务或批准 brief；缺少意图时不得自行推导阈值。

## 执行流程（Workflow）

Step 1. 将每条标准映射到具体 `validation.*` 检查及输入。
Step 2. 固定场景修订和帧区间，运行检查并保存原始测量值。
Step 3. 对失败项定位对象、骨骼和帧，不扩大目标集合。
Step 4. 数值检查后补充轮廓、平衡、接触和构图的视觉审阅。
Step 5. 输出逐项 PASS、FAIL 或 UNVERIFIED，并说明缺失输入。

## 验证与交付证据（Validation）

每项包含检查名、目标、修订、帧区间、测量值、单位、阈值、容差、状态和预览引用。

## Rules 与能力边界（不适用场景）

技术阈值不能替代审美接受；无代理体或帧区间时必须标记 UNVERIFIED，不得默认通过。

## Gotchas（常见问题与恢复）

- 单位错误：回到场景单位和对象 scale 后重测。
- 目标不存在：停止该项并报告准确名称。
- 边界帧漏检：扩充明确采样点，但不得超出批准帧区间。

## 快速开始与能力边界说明

什么时候使用？需要检查交付前模型质量时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查交付前模型质量，先只读检查。”
- “请对照两个版本，列出几何异常、材质依赖和渲染抽样的差异。”
- “出现了‘几何通过就判视觉合格’，先给修复建议，保留原件。”

- **擅长**　核对几何异常、材质依赖和渲染抽样，比较版本差异，复查“几何通过就判视觉合格”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对几何异常、材质依赖和渲染抽样，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“几何通过就判视觉合格”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分开记录结构问题与视觉检查。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从几何异常、材质依赖和渲染抽样开始。
3. **容易误判什么？**　几何通过就判视觉合格。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分开记录结构问题与视觉检查。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
