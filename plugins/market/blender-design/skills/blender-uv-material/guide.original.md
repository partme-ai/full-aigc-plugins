---
name: blender-uv-material
description: 需要检查模型接缝处的贴图错位时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“接缝两侧木纹方向不一致，怎么定位？” Prepare UVs and physically based Blender materials for editable product or character assets, including texture color-space and normal-map semantics. 需要检查模型接缝处的贴图错位时使用。
---
> [中文示例 · 接缝两侧木纹方向不一致，怎么定位？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# UV and material workflow

Apply intended object scale before unwrapping. Obtain a fresh topology-bound selection, mark deliberate seams, unwrap selected faces and pack islands with explicit margins. Re-query selections after topology edits. Use `uv.inspect` to check missing, out-of-bounds and degenerate UVs; the current checker does not prove islands are non-overlapping, so visually inspect important assets.

Create PBR materials with finite normalized values. Connect base-color images as sRGB and roughness, metallic and normal data as Non-Color. Normal usage must pass through a Normal Map node. Import textures only from approved asset roots and preserve their source paths in delivery evidence.

Use `material.create_node_group` for the supported reusable shader controls and `material.bake` only with an active UV layer and approved output root. Save a working `.blend` before making paths relative, pack required images, then reopen the packed project from an independent directory.

Check node links, image paths, color spaces, UV coverage and material assignment before export. UV island overlap detection and arbitrary shader-node authoring remain outside the current verified interface; state that limitation rather than treating a successful bake as complete look development.

## 什么时候使用（When to Use）

资产需要 UV 展开、PBR 材质、纹理色彩空间、法线贴图、材质烘焙或依赖打包时使用。

## 输入与前置条件（Prerequisites）

- 明确对象、拓扑版本、scale、seam 意图、texel 目标、贴图来源和输出根目录。
- 纹理必须来自批准资产根；烘焙前确认活动 UV 和目标图像。

## 执行流程（Workflow）

Step 1. 应用预期 scale，获取绑定当前拓扑的面选择并标记 seams。
Step 2. 展开并按明确 margin 打包，运行 UV 缺失、越界和退化检查。
Step 3. 创建有限范围 PBR 参数并按语义连接纹理与 Normal Map 节点。
Step 4. 在授权目录烘焙，保存工作 `.blend`，打包依赖并相对化路径。
Step 5. 从独立目录重开，检查材质分配、链接、色彩空间与预览。

## 验证与交付证据（Validation）

提供 UV layer、覆盖/越界/退化统计、seam 与 margin、节点链接、图像路径、色彩空间、烘焙文件哈希和重开结果。

## Rules 与能力边界（不适用场景）

当前检查不证明 islands 无重叠，也不支持任意 shader 节点创作；成功烘焙不等于完整 lookdev。

## Gotchas（常见问题与恢复）

- UV 拉伸：复核 scale、seam 与投影方式后重展。
- 法线方向错误：确保数据纹理为 Non-Color 并经过 Normal Map 节点。
- 独立打开丢贴图：检查 pack 与相对路径，再执行重开验证。

## 快速开始与能力边界说明

什么时候使用？需要检查模型接缝处的贴图错位时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查模型接缝处的贴图错位，先只读检查。”
- “请对照两个版本，列出UV 岛、接缝和纹理方向的差异。”
- “出现了‘重复材质名称掩盖贴图版本差异’，先给修复建议，保留原件。”

- **擅长**　核对UV 岛、接缝和纹理方向，比较版本差异，复查“重复材质名称掩盖贴图版本差异”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对UV 岛、接缝和纹理方向，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“重复材质名称掩盖贴图版本差异”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先用棋盘格对照纹理与 UV。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从UV 岛、接缝和纹理方向开始。
3. **容易误判什么？**　重复材质名称掩盖贴图版本差异。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　用棋盘格对照纹理与 UV。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
