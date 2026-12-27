---
name: blender-scene-assembly
description: 需要核查多文件场景的重复实例时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“两个外链文件都带同一张会议桌，怎么去重？” Organize Blender scenes, collections, object identity, transforms, visibility, and authorized reusable assets without losing editability or provenance. 需要核查多文件场景的重复实例时使用。
---
> [中文示例 · 两个外链文件都带同一张会议桌，怎么去重？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Scene and asset assembly

Inspect the current scene and units first. Use stable object IDs for continued work while retaining names for human readability. Put functional groups and helper geometry in named collections; distinguish independent duplicates from linked-data instances. When parenting an already placed object, use world-preserving parenting unless local-space relocation is intentional.

Import or link only from approved asset roots. Choose append when the project must own editable data, and link when provenance and shared updates matter. Record source paths, imported object receipts and any missing dependency. Do not download assets, install import extensions, or infer third-party license rights.

Before delivery, verify collection membership, local/world transforms, visibility in viewport and render, stable IDs after rename, linked versus copied data, and successful save/reopen. A successful simple fixture import does not guarantee compatibility with every external FBX, OBJ or glTF producer; disclose untested format features.

## 什么时候使用（When to Use）

需要组织场景、集合、对象身份、父子关系、可见性或导入已授权复用资产时使用。

## 输入与前置条件（Prerequisites）

- 明确场景单位、命名规则、功能分组、资产根目录、授权来源和 append/link 策略。
- 区分独立副本与共享数据实例，记录必须保持世界变换的对象。

## 执行流程（Workflow）

Step 1. 检查现有集合、对象 ID、变换与冲突名称。
Step 2. 按功能创建集合并移动对象，已有摆放对象默认使用保持世界变换的 parenting。
Step 3. 从批准根目录 append 或 link，记录来源、依赖和导入收据。
Step 4. 检查视口/渲染可见性、局部/世界变换、实例语义与稳定 ID。
Step 5. 保存重开，复核重命名和引用仍保持。

## 验证与交付证据（Validation）

提交集合树、对象稳定 ID、变换、可见性、linked/copied 状态、资产来源、缺失依赖和重开结果。

## Rules 与能力边界（不适用场景）

不下载资产、不安装导入扩展、不推断第三方许可；简单 fixture 成功不代表所有 FBX/OBJ/glTF 生产器兼容。

## Gotchas（常见问题与恢复）

- Parenting 后跳位：恢复原矩阵并使用保持世界变换方式重做。
- 链接资产不可编辑：确认是否应 append，不静默断开 provenance。
- 缺失依赖：报告原路径和受影响对象，等待授权替换。

## 快速开始与能力边界说明

什么时候使用？需要核查多文件场景的重复实例时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核查多文件场景的重复实例，先只读检查。”
- “请对照两个版本，列出资源引用、实例层级与坐标原点的差异。”
- “出现了‘导入后同位置叠加两份模型’，先给修复建议，保留原件。”

- **擅长**　核对资源引用、实例层级与坐标原点，比较版本差异，复查“导入后同位置叠加两份模型”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对资源引用、实例层级与坐标原点，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“导入后同位置叠加两份模型”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先按来源与世界变换列出可疑重复项。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从资源引用、实例层级与坐标原点开始。
3. **容易误判什么？**　导入后同位置叠加两份模型。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　按来源与世界变换列出可疑重复项。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
