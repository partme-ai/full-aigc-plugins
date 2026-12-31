---
name: video-factory-harness
description: "Video Shotcraft calling spec: the Node CLI surface (probe/cards/compile-script/validate-plan/quote/run/workbench/export-jianying/episode-*), pre-execution editing script gate, 124-card Shotcraft library, rough-sample approval gate, audioRole conflict rules, and delivery discipline. Read this before producing or cutting any video."
---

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
