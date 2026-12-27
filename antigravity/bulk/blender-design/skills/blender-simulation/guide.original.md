---
name: blender-simulation
description: 需要核对模拟缓存是否来自本轮输入时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“改了碰撞体，布料播放结果怎么还是旧的？” Configure and validate Blender rigid-body, collision, cloth, soft-body, smoke, point-cache, and fluid-cache workflows. 需要核对模拟缓存是否来自本轮输入时使用。
---
> [中文示例 · 改了碰撞体，布料播放结果怎么还是旧的？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# Blender simulation

Declare active/passive roles, collision shapes, physical parameters, frame range and approved cache location. Verify object scale and collision proxies before simulation.

Use `blender-background-jobs` with `BAKE_POINT_CACHES` for expensive baking. Query the terminal receipt, reopen the baked project, and check physical measurements plus visual behavior. Cache paths must stay inside the job directory.

Free or invalidate caches before parameter changes. Never auto-retry an interrupted bake, and do not require cross-device byte identity. Low-resolution fixtures prove the workflow, not film-quality fluid or cloth.

## 什么时候使用（When to Use）

配置刚体、碰撞、布料、软体、烟雾、点缓存或流体缓存，并需要可恢复烘焙时使用。

## 输入与前置条件（Prerequisites）

- 明确 active/passive 角色、碰撞形状、物理参数、帧范围、单位、代理体和批准缓存目录。
- 烘焙前应用或记录对象 scale，并确认缓存空间预算。

## 执行流程（Workflow）

Step 1. 检查对象角色、变换、碰撞代理与依赖顺序。
Step 2. 用低分辨率短区间验证参数和方向。
Step 3. 对昂贵烘焙提交 `BAKE_POINT_CACHES` 后台作业并轮询终态。
Step 4. 参数变化前释放或失效旧缓存，禁止混用旧结果。
Step 5. 重开烘焙工程，完成物理测量和视觉审阅。

## 验证与交付证据（Validation）

报告模拟类型、对象角色、参数、帧范围、缓存路径、作业收据、碰撞/穿透测量和首中末预览。

## Rules 与能力边界（不适用场景）

不自动重试中断烘焙，不要求跨设备字节一致；低分辨率 fixture 只证明流程，不代表电影级结果。

## Gotchas（常见问题与恢复）

- 穿透或爆炸：检查 scale、碰撞 margin、步数和初始重叠。
- 缓存陈旧：明确释放后重烘，不覆盖来源不明缓存。
- 后台中断：保留终态和日志，等待显式 resume。

## 快速开始与能力边界说明

什么时候使用？需要核对模拟缓存是否来自本轮输入时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对模拟缓存是否来自本轮输入，先只读检查。”
- “请对照两个版本，列出烘焙范围、碰撞对象和参数版本的差异。”
- “出现了‘复用旧缓存导致运动不更新’，先给修复建议，保留原件。”

- **擅长**　核对烘焙范围、碰撞对象和参数版本，比较版本差异，复查“复用旧缓存导致运动不更新”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对烘焙范围、碰撞对象和参数版本，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“复用旧缓存导致运动不更新”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先对照缓存时间和参数调整点。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从烘焙范围、碰撞对象和参数版本开始。
3. **容易误判什么？**　复用旧缓存导致运动不更新。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　对照缓存时间和参数调整点。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
