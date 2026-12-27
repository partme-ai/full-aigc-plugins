---
name: blender-render-compositing
description: 需要核对合成节点是否影响最终输出时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“预览有辉光，导出的序列却没有。” Configure Blender Eevee or Cycles, render passes, color management, material baking, dependency packing, compositor nodes, and verified extended exports. 需要核对合成节点是否影响最终输出时使用。
---
> [中文示例 · 预览有辉光，导出的序列却没有。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Render and compositing

Probe devices before selecting Cycles GPU. Honor an explicit CPU fallback; never claim GPU rendering from engine selection alone. Configure resolution, samples, transparency, view transform/look, exposure and required view-layer passes before rendering.

Use reusable shader node groups and semantic texture connections. Bake only meshes with an active UV layer and approved output root, then pack required image dependencies and make paths relative before standalone delivery. Reopen the packed `.blend` in an independent directory.

Build the named compositor chain without deleting unrelated nodes; inspect links after configuration. Use the version-2 extended receipt for EXR, USD and Alembic so the legacy export receipt remains compatible. Verify each artifact exists, is non-empty and reopens or imports within the format's supported scope. Device, pass and format availability are runtime facts, not Add-on metadata assumptions.

For long animation delivery, prefer RENDER_ANIMATION_FRAMES over direct MP4 export. It binds PNG or multilayer EXR frames to the submitted `.blend` snapshot, records every frame hash, and supports explicit missing-frame recovery. Configure a File Output node only inside the approved output root. Reusable VSE looks belong in a compositor node group consumed by a COMPOSITOR strip modifier. Final MP4 composition is a separate COMPOSE_VIDEO job so encoding changes do not rerender 3D frames.

## 什么时候使用（When to Use）

配置 Eevee/Cycles、渲染通道、色彩管理、材质烘焙、依赖打包、合成节点或扩展格式交付时使用。

## 输入与前置条件（Prerequisites）

- 明确引擎、设备回退、分辨率、采样、色彩设置、通道、帧范围和输出根目录。
- 烘焙对象必须有活动 UV；长动画使用不可变快照与后台帧序列。

## 执行流程（Workflow）

Step 1. 探测设备和格式能力，选择引擎并记录真实设备，不能只凭配置宣称 GPU。
Step 2. 设置分辨率、采样、透明、view transform、曝光与 view-layer passes。
Step 3. 构建或复用命名材质/合成节点组，检查所有语义链接。
Step 4. 烘焙或渲染到批准目录；长动画逐帧输出后再独立合成视频。
Step 5. 打包依赖、相对化路径并在独立目录重开或重导入。

## 验证与交付证据（Validation）

提交设备探测、引擎、通道、色彩设置、节点链接、帧哈希、媒体探测、依赖清单和独立重开结果。

## Rules 与能力边界（不适用场景）

引擎选择不证明 GPU 实际工作；简单夹具不代表电影级质量。不得把视频编码变更触发为 3D 全量重渲。

## Gotchas（常见问题与恢复）

- GPU 不可用：按批准策略回退 CPU 并披露性能影响。
- 黑帧或缺通道：检查 view layer、相机、输出节点和帧清单。
- 外部打开丢贴图：重新检查打包与相对路径后独立重开。

## 快速开始与能力边界说明

什么时候使用？需要核对合成节点是否影响最终输出时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对合成节点是否影响最终输出，先只读检查。”
- “请对照两个版本，列出渲染层、通道与最终节点连接的差异。”
- “出现了‘预览节点有结果而输出节点未连接’，先给修复建议，保留原件。”

- **擅长**　核对渲染层、通道与最终节点连接，比较版本差异，复查“预览节点有结果而输出节点未连接”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对渲染层、通道与最终节点连接，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“预览节点有结果而输出节点未连接”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先沿最终输出回溯有效输入。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从渲染层、通道与最终节点连接开始。
3. **容易误判什么？**　预览节点有结果而输出节点未连接。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　沿最终输出回溯有效输入。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
