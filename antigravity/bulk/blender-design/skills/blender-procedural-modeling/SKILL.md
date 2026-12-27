---
name: blender-procedural-modeling
description: 需要排查节点阵列间距异常时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“排十块砖，首尾中心相距 90 厘米，间距是多少？” Build or update reusable Blender Geometry Nodes systems and parameterized environments with version-probed node and socket semantics. 需要排查节点阵列间距异常时使用。
---
> [中文示例 · 排十块砖，首尾中心相距 90 厘米，间距是多少？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Procedural modeling

Inspect `geometry_nodes` capability availability for the running Blender version. Create declared group inputs, then address nodes by stable names and sockets by identifier or explicit name—never by UI position. Keep instances until downstream editing or export requires realization.

Use `recipe.procedural_courtyard` for the supported courtyard layout and its update recipe for dimensions, arch count and rubble density. Preserve object and node-group names so cameras and references survive parameter changes.

Inspect group interface, nodes and links after construction; evaluate the resulting mesh and review density, scale, clipping and scene complexity visually. A node type unavailable in the running Blender version must return a capability error, not fall back to expert Python or silently install an extension.

## 什么时候使用（When to Use）

需要可复用 Geometry Nodes、参数化环境、重复实例或可通过输入更新的生成系统时使用。

## 输入与前置条件（Prerequisites）

- 明确 Blender 版本、节点能力、输入参数、对象/节点组稳定名称和性能预算。
- 记录实例是否必须保留，以及何时允许 realization。

## 执行流程（Workflow）

Step 1. 探测运行时节点与 socket 能力，缺失时返回明确能力错误。
Step 2. 创建命名 group inputs，按稳定节点名和 socket identifier 建立节点与链接。
Step 3. 使用小规模参数验证拓扑和语义，再扩展密度与范围。
Step 4. 检查接口、节点、链接及评估网格，并从交付视角审阅。
Step 5. 更新时复用稳定名称，只改变已声明参数，不重建无关引用。

## 验证与交付证据（Validation）

报告节点组接口、节点/链接清单、输入值、实例/实现状态、评估几何统计、性能信息和预览。

## Rules 与能力边界（不适用场景）

不通过 expert Python 或静默安装扩展绕过缺失节点；不在下游没有要求时实现全部实例。

## Gotchas（常见问题与恢复）

- Socket 不匹配：按 identifier/name 重新探测，不依赖 UI 位置。
- 场景过重：降低密度并保留实例，记录性能预算。
- 更新破坏引用：恢复稳定对象和节点组名称后重新验证依赖。

## 快速开始与能力边界说明

什么时候使用？需要排查节点阵列间距异常时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “排查节点阵列间距异常，先只读检查。”
- “请对照两个版本，列出节点输入、实例变换和对象比例的差异。”
- “出现了‘未应用的缩放改变实际距离’，先给修复建议，保留原件。”

- **擅长**　核对节点输入、实例变换和对象比例，比较版本差异，复查“未应用的缩放改变实际距离”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对节点输入、实例变换和对象比例，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“未应用的缩放改变实际距离”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对局部与世界空间的间距。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从节点输入、实例变换和对象比例开始。
3. **容易误判什么？**　未应用的缩放改变实际距离。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对局部与世界空间的间距。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
