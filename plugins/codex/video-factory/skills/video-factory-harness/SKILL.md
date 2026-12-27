---
name: video-factory-harness
description: 需要核查粗剪批准后哪些镜头需要重渲染时使用视频工厂的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“粗剪已批准，只替换第三个镜头的图片。”视频工厂需要核实探测、分析、计划校验、估算、运行、同步审阅或分集命令时使用。先分清粗剪批准、人工审阅和终版批准，未获对应许可不渲染。
---
> [中文示例 · 粗剪已批准，只替换第三个镜头的图片。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 已批准成片计划，替换片头后哪些验收要重做？](references/examples.md)
> **团队示例**　给哔哩哔哩采访片做粗剪复查时，先核对片段版本和交付时长。在飞书表格中只填脱敏后的复核结论。
> **问**　片头换新后成片从 20 秒变成 21 秒，字幕没动。　**示例答复**　若正片整体后移 1 秒，将正片字幕后移 1 秒，片头专属字幕另查，复验片尾与总时长。
> [查看检查过程](references/examples.md#完整示范)　若原定片长固定，先回到剪辑计划。
> [对照原始触发条件、命令与完整工作流](operation.original.md)。下方保留操作步骤，参数有疑问时查阅原文。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露受访人联系方式、录制地点与未播画面。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 视频工厂调用规范

执行通道是本插件随附的 Node CLI：`<插件根>/src/cli.mjs`（自动剪辑与**验证式**合成）。
依赖：`ffmpeg/ffprobe` 在 PATH（媒体分析与合成必需）。

## 1. 子命令面

```
video-factory probe                          # 环境探测（第一步）
video-factory analyze <video>                # 镜头分析
video-factory analyze-finalize <shots.json> --track <track.json> --frames <dir>
video-factory validate-plan <plan.json>      # 计划校验（未过不进 quote）
video-factory quote <plan.json> --stage rough|final
video-factory run <plan.json> --stage rough|final --approval <approval.json>
video-factory review-sync <rough-cut> <shots.json>
video-factory episode-slice <words.jsonl> --out-dir <out>   # 口播切片（词级时间轴→切点）
video-factory episode-roughcut <cutlist.json> --output rough-cut.mp4
```

`episode-*` 的 words 时间轴来自 volcengine-design 插件的豆包 ASR
（词级毫秒时间戳）；口播场景全链见 `video-episode-slicing` 技能。

## 2. 硬规则（来自上游验证记录）

- **final 阶段必须持 approval 文件**——没有人工批准文件不进 final 合成。
- rough → 人工审 → final 是唯一节奏；跳过 rough 直接 final 属违规。
- `validate-plan` 不过的问题清单要逐条解决，不许带病 quote。

## 3. 标准工作流

1. **素材分析**：`probe` → `analyze` → `analyze-finalize` 产出 shots.json。
2. **计划与报价**：写 plan.json → `validate-plan` → `quote --stage rough`；
   超预算/超时长约束就不 run，如实上报。
3. **粗剪**：`run --stage rough` → 人工审粗剪 → `review-sync` 对轨。
4. **终剪**：拿到批准后 `run --stage final`，交付成片与验证报告。
5. **口播切片**（场景路径）：ASR 时间轴 → `episode-slice` → `episode-roughcut`，
   交付粗剪 MP4 + SRT + 切割清单三件套，人工精修。
6. 交付时列出：计划摘要、阶段产物路径、验证结论、未验证项。

## 3a. 语义一致性门（advisory，不软化硬门）

`evaluate` 产出 14 个硬门 + 8 个 advisory 门。advisory 中 `semanticConsistency` 是
**唯一**没有确定性生产者的门——它需要宿主 agent 的视觉能力来评分，CLI 只负责
产出物证与校验回填。

- `evaluate --target <image> --emit-evidence <dir>` 产出目标图 + 逐镜头关键帧
  （S##a/S##b）+ `semantic-evidence.json` 清单（每条帧带 sha256）。该路径
  不调用模型、不联网、不读凭据。
- `evaluate --target <image> --semantic-evidence <score.json>` 接收宿主评分，
  schema 校验（四维分数 0-3/0-3/0-3/0-1 + 可相加总分 + 每条缺口含帧标识、
  成因、修复方向），并校验评分引用的每个帧确实存在于物证清单中（防编造）。
- 该门**永远 advisory**：PASS 不软化硬门 FAIL，FAIL 不阻止人工批准或驳回。
- 无 `--target` 时该门 `NOT_RUN`，行为与未启用该能力时完全一致。

## 3b. 轮次纪律（何时停下，不交回自动循环）

宿主 agent 在多轮迭代视觉结果时，遵守以下纪律：

1. **评分必须独立上下文**：评分者不得继承实现该轮改动的 agent 的推理过程；
   换一个干净上下文再评，防止"实现者自评自通过"。
2. **跨轮回归要识别**：某一轮总分低于上一轮，下一轮评分应如实更低，不得
   为抬分而背离上一轮结论。
3. **停滞升级**：最佳分连续 2 轮未提升 ≥1 分，或同一缺口连续出现 2 次 →
   停手，整体重审（素材、镜头职责、结构），不继续微调。
4. **停滞收敛于人工**：架构级变更后仍停滞 → 交人类裁定，不自动循环、不
   自动重试。

## 3c. 素材获取阶梯（何时用哪一级，不走捷径）

宿主 agent 为 plan 准备素材时，按固定顺序逐级判定，不因时间、成本或主观
判断跳过前序级别：

1. **外部下载**：默认不允许，除非用户显式授权。授权状态记入素材记录的
   `source` 字段。
2. **生成式素材**：不视为"下载网络素材"。具备图像生成能力时，纹理、法线、
   天空盒应由生成式产出，禁止用纯色或程序化噪声替代——该选择对观感的贡献
   高于几何复杂度，不属于可省略细节。
3. **本地建模**：中性级别，由场景复杂度、可用工具与时间预算共同裁定；需要
   精细 3D 资产且本机装有 Blender 时给出正向评估，而非默认跳过。
4. **程序化**：最后一级。仅当它是仅剩选项，或确实产生最贴合目标的结果时才
   采用；不接受"更快""省 token""时间紧"作为理由。

每一级被判定为不可用时，记录具体不可用条件（无凭据、被显式禁止、无匹配
模型、目标不要求该级别细节），拒绝泛化表述。该阶梯不改变授权边界：素材
仍须落在授权根内并携带哈希，URL 仍不能直接写入 asset path。

## 4. 纪律

- 各 `video-factory-*` 技能（plan/run/judge/recover/use）已随插件分发：
  **对应阶段先读对应技能**；场景级入口见 `/video-episode`。
- CLI 每步输出是事实来源；"应该剪好了"不算数，验证结论必须来自命令输出。
- 配额与时长约束以 quote 输出为准；ffmpeg 失败原文上报，不转述。

## 快速开始与能力边界说明

什么时候使用？需要核查粗剪批准后哪些镜头需要重渲染时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核查粗剪批准后哪些镜头需要重渲染，先只读检查。”
- “请对照两个版本，列出批准版本、剪辑区间和输出标识的差异。”
- “出现了‘素材改动后沿用旧批准’，先给修复建议，保留原件。”

- **擅长**　核对批准版本、剪辑区间和输出标识，比较版本差异，复查“素材改动后沿用旧批准”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对批准版本、剪辑区间和输出标识，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“素材改动后沿用旧批准”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先列出变更范围及待确认部分。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从批准版本、剪辑区间和输出标识开始。
3. **容易误判什么？**　素材改动后沿用旧批准。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　列出变更范围及待确认部分。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
