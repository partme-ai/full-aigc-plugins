---
name: dreamina-canvas-cli-ref2video
description: 需要核对参考图和首尾帧的顺序时使用即梦画布的此项技能。适用于画布对象或画布命令，不接管旧版任务。具体核对场景为“第一张是结尾，第二张才是开场，顺序怎么填？” 当用户要求即梦画布参考素材视频时使用；仅负责 m2v / first_last_frame 模式的输入、参数校验、草稿与场景验收，公共画布素材、付费运行和恢复由 dreamina-canvas-cli 维护。
license: Complete terms in LICENSE
---
> [中文示例 · 第一张是结尾，第二张才是开场，顺序怎么填？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 两张参考图一张管人物一张管背景，怎么交代？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　在即梦画布准备抖音竖屏样片时，先核对画布对象代号与操作类型。在飞书表格中只填脱敏后的复核结论。
> **问**　图一给角色外观，图二给街道，帮我列 4 秒镜头。　**示例答复**　以图一的衣着和轮廓为准，图二只提供街道布局。前两秒从左入画，后两秒在路牌前停住，相机不动。
> [查看检查过程](references/examples.md#完整示范)　只有首帧需要严格锁定时，改核对首帧生成能力。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露画布分享链接、登录信息与人物身份。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 即梦画布参考素材视频

## When to use · 适用情况
仅处理 参考素材视频。输入：图像/视频/音频参考；单图与多模态用 m2v，首尾两张图按序用 first_last_frame；无 i2v 或 multi_modal 模式。
提示词尚未确定时交给 `dreamina-prompt-image2video`；不能未经用户要求改写最终提示词。

> Sunset notice：本技能替代旧 dreamina CLI 的对应生成路径。

## 操作契约

| 项目 | 标准 |
|---|---|
| 输入与前置 | 用户确认的提示词、当前模型规格、projectId 及模式所需参考 |
| 副作用 | 不带 --run 的节点写入保存草稿；付费执行走公共 execution 操作 |
| 输出交接 | 返回的 nodeId 与 projectId；生成后另附 submitId 和校验后的资源 |
| 恢复规则 | 恢复使用原 submitId；只有明确 absent + resubmittable 才按原身份恢复提交 |

## Workflow · 操作流程
### Step 1：复用 `dreamina-canvas-cli` 的公共调用契约和已确认 projectId；缺少安装或登录时按名称交给 setup/auth 技能。
### Step 2：从当前模型/音色查询结果校验模式参数，读取 [参数规范](references/parameter-reference.md)。不套用旧 CLI 的 model_version、resolution_type 或 poll。
### Step 3：保存草稿，记录返回的 nodeId；修改已有节点时先读取当前状态，完整替换生成参数和引用，元数据才是稀疏更新。

```bash
dreamina-canvas --format json node create video --project-id <projectId> \
  --prompt "<prompt>" --mode m2v --model <model> --ratio <ratio> --duration <seconds> --ref node:<nodeId>
```

### Step 4：需要生成时交给 `dreamina-canvas-cli` 的 execution 操作：node quote → node confirm → node run。提交前记录稳定 submitId；任务技能不自行批准预算。
### Step 5：交给同一公共技能查询恢复与下载校验，核对本模式的实际产物。超时不换 submitId 重提。

## Rules · 执行规则
- 占位参数必须替换为当前 CLI 返回或用户确认的值；草稿命令不加 --run。
- 不混用其他模式的必填项，批量上限从模型能力查询。
- Never persist tokens, cookies or signed URLs；恢复只保留非敏感身份。
- 缺少配套技能时安装：`npx skills add full-aigc-skills/dreamina-skills --skill <skill-name>`。

## Progressive disclosure（按需读取）

- 需要逐 flag 的必填/取值/冲突规则时，读取 [参数规范](references/parameter-reference.md)。
- 需要从当前 discovery 结果选模型、比例、分辨率或时长时，读取 [模型或音色选择](references/model-guide.md)。
- 需要批量、异步、多项目、迭代等成段工作流时，读取 [常用场景组合](references/workflow-patterns.md)。
- 需要样片转正、视频超清或补帧时，读取 [视频后处理与样片](references/video-postprocessing.md)。
- 遇到超时、部分成功或恢复场景时，读取 [异常处理](references/error-recovery.md)。
- 交付前自检时，读取 [验收清单](references/validation-checklist.md)。
- 首次运行看 [成功场景](examples/happy-path.md)；批量/异步/多项目/拒绝越权/失败恢复样例见 `examples/` 目录。

## Validation checklist · 验收清单
- [ ] 输入与 m2v / first_last_frame 模式一致，参数经过实时发现。
- [ ] 返回的 projectId、nodeId 与 submitId 正确交接，不能将受理视为完成。
- [ ] 输出终态成功，下载后校验媒体类型、字节数和 SHA-256。

## Gotchas · 操作误区
- 节点生成编辑是 full replace，不能丢失原有引用。
- 登录状态、计费权限与生成成功是不同检查。
- 只生成用户要求的数量，不自动追加尝试。

## 不适用与边界

不适用于纯文字视频或本地剪辑。不能把两个普通参考图自动解释为首尾帧，先根据用户意图选择模式；只拿到参考链接不代表已生成。

只读取当前操作必要的账户与素材信息；不存储、记录或输出访问令牌、cookie 和临时签名链接。

## 快速开始与能力边界说明

什么时候使用？需要核对参考图和首尾帧的顺序时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核对参考图和首尾帧的顺序，先只读检查。”
- “请对照两个版本，列出素材标识、参考用途和时间顺序的差异。”
- “出现了‘把风格参考误当尾帧’，先给修复建议，保留原件。”

- **擅长**　核对素材标识、参考用途和时间顺序，比较版本差异，复查“把风格参考误当尾帧”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对素材标识、参考用途和时间顺序，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把风格参考误当尾帧”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先确认每张图的绑定角色。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从素材标识、参考用途和时间顺序开始。
3. **容易误判什么？**　把风格参考误当尾帧。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先确认每张图的绑定角色。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
