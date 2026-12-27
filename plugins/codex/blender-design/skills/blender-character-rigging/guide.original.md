---
name: blender-character-rigging
description: 需要检查手臂弯曲后衣袖穿模时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“举手时袖口穿进手腕，静止时正常。” Build and inspect editable Blender armatures, skin weights, IK controls, pole targets, joint limits, and prop constraints for character work. 需要检查手臂弯曲后衣袖穿模时使用。
---
> [中文示例 · 举手时袖口穿进手腕，静止时正常。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Character rigging

Establish scene scale and character height before creating bones. Build a named hierarchy with positive bone lengths and deform flags, then bind one intended body mesh and assign explicit, topology-bound weights. Inspect bound meshes and bone lengths after binding.

Use IK targets and pole controls for limbs that need planted or directed endpoints; keep FK available through the underlying pose bones. Add joint limits only where their axes and ranges are understood. Test that moving a hand or foot controller changes the intended chain without moving unrelated controls.

For props, keep one object and use an explicit constraint whose influence can be animated. Check world-space continuity at every ownership switch. Rebuild or rescale from recipe parameters when height changes; do not fake a rig by keyframing disconnected body-part objects. Current automatic weight painting and production deformation cleanup are not claimed—use explicit groups and inspect the result.

`rig.rigify_status` distinguishes a bundled module from an enabled add-on. After explicit approval,
use gated `rig.rigify_install`: prefer the bundled Blender 5.2 module, optionally persist user
preferences, and do not use the network. Set `allowDownload: true` only when Rigify is genuinely
absent and the user authorized an official Extensions download; the command accepts no custom URL or
package ID. Call `rig.rigify_generate` only when status reports its operator available and the selected
armature is a compatible metarig. Rigify creates controls and bones; it does not replace mesh skinning
or weight validation.

## 什么时候使用（When to Use）

角色需要可编辑骨架、蒙皮、IK 控制、关节限制或道具约束时使用。仅制作动作时交给 `blender-character-animation`。

## 输入与前置条件（Prerequisites）

- 已确认角色网格、场景单位、目标身高、拓扑版本和变形需求。
- 明确骨骼命名、层级、对称规则、IK 链、pole 方向和关节活动范围。

## 执行流程（Workflow）

Step 1. 检查网格变换、法线、非流形区域和对象比例，保存基线修订号。
Step 2. 建立正骨长、明确 roll 与 deform 标记的层级并验证对称关系。
Step 3. 绑定唯一目标网格，创建显式顶点组并清理未归一权重。
Step 4. 添加 IK、pole、限制和道具约束，逐个移动控制器验证影响范围。
Step 5. 保存重开，并以极限姿态测试主要关节和接触区域。

## 验证与交付证据（Validation）

报告骨骼数、零长度骨骼、层级、绑定网格、未加权顶点、权重和、控制器测试与极限姿态预览。Rigify 还需记录状态探测和 operator 可用性。

## Rules 与能力边界（不适用场景）

骨架生成不等于高质量蒙皮；自动权重必须人工检查。本技能不声称完成人脸绑定、肌肉系统或生产级变形清理。

## Gotchas（常见问题与恢复）

- 网格不随骨架：检查 modifier、对象绑定和顶点组名称。
- IK 不稳定：复核 bone roll、pole 角和链长。
- 权重爆点：定位受影响顶点并归一化，不重绑整个角色掩盖问题。

## 快速开始与能力边界说明

什么时候使用？需要检查手臂弯曲后衣袖穿模时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查手臂弯曲后衣袖穿模，先只读检查。”
- “请对照两个版本，列出骨骼层级、权重和极限姿态的差异。”
- “出现了‘把错误权重当拓扑问题’，先给修复建议，保留原件。”

- **擅长**　核对骨骼层级、权重和极限姿态，比较版本差异，复查“把错误权重当拓扑问题”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对骨骼层级、权重和极限姿态，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把错误权重当拓扑问题”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照左右关节附近的权重分布。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从骨骼层级、权重和极限姿态开始。
3. **容易误判什么？**　把错误权重当拓扑问题。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照左右关节附近的权重分布。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
