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

# Video Shotcraft 调用规范

执行通道是本插件随附的 Node CLI：`bin/video-shotcraft` / `src/cli.mjs`（FFmpeg + Remotion 双引擎与**验证式**合成）。
依赖：`ffmpeg/ffprobe` 在 PATH；使用 Remotion 动效卡时首次通过 `bootstrap` 按需初始化用户级沙箱（`~/.partme/shotcraft-runtime`）并自动复用本机 Chrome/Edge。

## 1. 子命令面

```
video-shotcraft probe                                          # 环境与沙箱探测（第一步）
video-shotcraft bootstrap                                      # 按需初始化 Remotion 渲染沙箱
video-shotcraft cards list [--category <cat>] [--energy <e>] [--query <q>]
video-shotcraft cards inspect <card-or-style>                  # 查看 124 卡/150 式的参数 Schema 与命门
video-shotcraft tts providers                                  # 查看内置 5 家 TTS 平台就绪状态（默认关闭）
video-shotcraft tts synthesize --provider <id> --text "..." --out voice.wav
video-shotcraft compile-script <spec.json> [--out plan.json]   # 提示词→前置完整剪辑脚本编译
video-shotcraft analyze <video>                                # 镜头分析
video-shotcraft analyze-finalize <shots.json> --track <track.json> --frames <frames-dir>
video-shotcraft validate-plan <plan.json>                      # 计划校验（未过不进 quote）
video-shotcraft quote <plan.json> --stage rough|final
video-shotcraft run <plan.json> --stage rough|final --approval <approval.json> [--rough-ledger <rough.job.json>]
video-shotcraft review-sync <rough-cut> <shots.json>
video-shotcraft workbench <plan.json> [--ledger <job.json>]    # 生成 Motion Workbench 多轨清单
video-shotcraft export-jianying <ledger.json> <plan.json> [--out jianying-job.json]
video-shotcraft episode-slice <words.jsonl> --out-dir <out>    # 口播切片（词级时间轴→切点）
video-shotcraft episode-roughcut <cutlist.json> --output rough-cut.mp4
```

`episode-*` 与 `wordsToSpeechMoments` 的 words 时间轴来自 `volcengine-design` 插件的豆包 ASR（词级毫秒时间戳）；口播场景全链见 `video-episode-slicing` 技能。

## 2. 硬规则（前置剪辑脚本 + 双阶段审批 + 音轨防冲突）

- **前置剪辑脚本硬门禁**：在任何剪辑/渲染动作（`run`）开始之前，必须先依据用户提示词与素材生成完整的确定性剪辑脚本（`VideoPlan` v1.2.0 JSON），并通过 `validate-plan` 与 `quote` 校验。
- **124 卡 / 150 式全量无代码驱动**：所有 Shotcraft 镜头统一通过 `shotcraftClip`（`engine: "remotion"`, `card`, `style`, `props`）写入剪辑脚本；可参考 `cards/sequences/promo-energy-arc.md` 四段骨架（低开品牌 → 单主角立传 → 功能爬升 → 峰值收场）并用 `cards list` / `cards inspect` 选卡，无需手写 TSX。
- **audioRole 唯一性**：全片 `output.audioTracks` 与 `assets[].audioRole` 中最多只允许 **1 条** `music` 主配乐；禁止未静音原视频配乐与主配乐直接叠加。
- **rough 短样确认门禁**：`rough`（含关键短样）→ 人工审 → `final` 是唯一节奏；`final` 阶段必须持 `approval` 文件并校验前置 `rough` 已确认。

## 3. 标准工作流

1. **环境与选卡**：`probe` → 根据提示词意图用 `cards list` / `cards inspect` 选定动效卡，或用 `analyze` 分析已有素材。
2. **前置脚本编译与报价**：写脚本规格 → `compile-script` 生成 `plan.json` → `validate-plan` → `quote --stage rough`；超预算/超时长约束就不 run，如实上报。
3. **短样 / 粗剪**：`run --stage rough` → 人工审粗剪 → `review-sync` 对轨。
4. **终剪与多端交付**：拿到批准后 `run --stage final --rough-ledger <rough.job.json>` → `evaluate` 校验 → 输出成片 MP4、自动生成 `workbench.ts`（可在 Motion Workbench 可视化微调），或执行 `export-jianying` 输出 `jianying-job/v2` 交接给 `jianying-draft-plugin`。

## 3a. 语义一致性门（advisory，不软化硬门）

`evaluate` 产出 14 个硬门 + 8 个 advisory 门。`semanticConsistency` 由宿主 agent 的视觉能力按四维（构图/光影/材质/细节，满分 10）打分回填，永远保持 advisory：PASS 不软化硬门 FAIL，FAIL 不阻止人工批准或驳回。

## 3b. 轮次纪律与素材获取阶梯

- 评分必须独立上下文；连续 2 轮无提升或同一缺口出现 2 次即停手重审并交人类裁定。
- 素材按「外部下载（默认禁止）→ 生成式素材（`image-factory` / `minimax-design` / `dreamina-design`）→ 本地建模（`blender-design`）→ 程序化」顺序判定；所有输入必须落在 `--input-root` 内并携带 `sha256`。

## 4. 许可与纪律

- Remotion 引擎对个人与 ≤3 人小团队免费，4 人及以上公司商业使用需确认 Remotion 官方许可；`quote` 输出与 `README.md` 已显式提示。
- CLI 每步输出是事实来源；ffmpeg / remotion 失败原文上报，不转述、不自动重试。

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
