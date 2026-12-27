---
name: blender-hard-surface
description: 需要定位硬表面模型上的不正常高光时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“倒角边缘出现断裂高光，要加细分吗？” Create editable hard-surface, product, mechanical, or prop geometry with registered Blender mesh, modifier, collection, and recipe commands. 需要定位硬表面模型上的不正常高光时使用。
---
> [中文示例 · 倒角边缘出现断裂高光，要加细分吗？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Hard-surface modeling

Inspect the scene, units, capability details, and supplied dimensions before mutation. Preserve separate functional parts and an editable modifier order. Prefer Mirror/Array for repetition, Boolean for openings, Bevel for manufactured edges, Solidify for sheet thickness, and Subdivision only when the intended silhouette needs it.

Use `recipe.hard_surface_shell` or `recipe.spear` when its declared output matches the task. Otherwise combine registered object, mesh, modifier, curve, and collection commands. Never use expert Python to claim missing hard-surface coverage.

After topology changes, discard old mesh selections and query a new topology version. Inspect designated solids with `mesh.inspect`; explicitly set `allowOpenSurface` only for intentionally open surfaces. Check dimensions, modifier order, helper visibility, normals, degenerate geometry, and whether requested parts remain independently editable. L2 recipe output is not L3 until a saved, reopened, visually reviewed and reimported deliverable passes.

If a required asset, exact dimension, unsupported modifier parameter, or extension is missing, report it. Only invent a proxy when the task already authorizes original design, and list that proxy in delivery.

## 什么时候使用（When to Use）

创建产品、机械件、道具、外壳、开孔和可编辑重复结构时使用；需要有机雕刻时改用表面雕刻技能。

## 输入与前置条件（Prerequisites）

- 明确单位、关键尺寸、公差、功能分件、对称/阵列规则和参考素材授权。
- 记录允许的 modifier、开放表面意图和必须保持独立编辑的部件。

## 执行流程（Workflow）

Step 1. 检查比例与命名，按功能拆分对象和集合。
Step 2. 先完成主轮廓，再按意图添加 Mirror、Array、Boolean、Bevel、Solidify。
Step 3. 保持可解释 modifier 顺序，拓扑改变后重新查询选择与版本。
Step 4. 检查尺寸、法线、退化几何、helper 可见性和独立编辑性。
Step 5. 保存重开并从交付相机审阅制造边缘与轮廓。

## 验证与交付证据（Validation）

提交实际尺寸、对象/集合清单、modifier 顺序、`mesh.inspect` 结果、开放表面声明、预览和重开证据。

## Rules 与能力边界（不适用场景）

不以 expert Python 冒充缺失能力，不下载未授权资产，不把简单夹具通过当成所有格式或生产制造验证。

## Gotchas（常见问题与恢复）

- Boolean 破面：检查应用 scale、相交体和求解器，不堆叠重复 Boolean。
- Bevel 不均匀：先处理对象 scale 与法线。
- 尺寸漂移：回到参数和基准面，禁止用视觉缩放代替精确值。

## 快速开始与能力边界说明

什么时候使用？需要定位硬表面模型上的不正常高光时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “定位硬表面模型上的不正常高光，先只读检查。”
- “请对照两个版本，列出倒角宽度、法线和曲面转折的差异。”
- “出现了‘重复面造成阴影断层’，先给修复建议，保留原件。”

- **擅长**　核对倒角宽度、法线和曲面转折，比较版本差异，复查“重复面造成阴影断层”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对倒角宽度、法线和曲面转折，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“重复面造成阴影断层”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对几何重叠再检查法线。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从倒角宽度、法线和曲面转折开始。
3. **容易误判什么？**　重复面造成阴影断层。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先核对几何重叠再检查法线。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
