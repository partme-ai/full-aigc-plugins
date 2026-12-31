## Purpose

将 FFmpeg 快轨引擎与 Remotion 动效引擎统一在同一编排器、内容寻址缓存、审批台账、媒体质量门禁与多端可编辑交付出口之下，并打通生态内上下游插件。

## ADDED Requirements

### Requirement: Unified dual-engine orchestration with content-addressed caching
`orchestrator.mjs` MUST 根据片段的 `engine` 字段（`ffmpeg` 或 `remotion`）调度对应渲染器，并为两类片段统一计算内容寻址 `segmentKey`，接入现有 `job-ledger` 断点续跑与 `quote → approval` 哈希绑定。

#### Scenario: Mixed FFmpeg and Remotion timeline composition
- **WHEN** 同一份 `VideoPlan` 同时包含 `ffmpeg` 片段（如口播切片或实拍）与 `remotion` 片段（如 `brand-ink-open`、`chart-live-moves`）
- **THEN** 编排器分别渲染各片段为标准化视频流，按时间轴合成统一规格的成片，并保留逐段 `MediaArtifactReceipt`

#### Scenario: Incremental reuse on single-shot edit
- **WHEN** 用户仅修改剪辑脚本中某一个 `shotcraftClip` 的文案 `props` 并重新审批运行
- **THEN** 其余未变更的 FFmpeg 与 Remotion 片段命中 `segmentKey` 缓存并标记 `reused: true`，仅重渲被修改的片段

### Requirement: Rough/sample confirmation gate before full final production
在执行 `final` 全片渲染前，MUST 先经过 `rough`（含关键短样/关键帧）阶段渲染与人工确认，禁止跳过 `rough` 直接产出 `final` 成片。

#### Scenario: Rough/sample stage precedes final approval
- **WHEN** 用户针对新剪辑脚本请求成片制作
- **THEN** 流水线先运行 `quote --stage rough` 与 `run --stage rough` 产出关键短样供确认，确认后方可进入 `final` 阶段

### Requirement: Hybrid AI/live footage wrapping via ClipCard
`shotcraftClip` MUST 支持引用 `VideoPlan.assets` 中的本地视频或上游插件（`minimax-design` / `dreamina-design`）生成的带回执 MP4，通过 `ClipCard` 包装后直接套用 2.5D 运镜与多格分屏动效卡。

#### Scenario: Wrap external video asset in a Shotcraft card
- **WHEN** `shotcraftClip` 的 `props` 引用一个 `kind: "video"` 的已登记资产并开启循环配置
- **THEN** 渲染器使用 `ClipCard` 交叉淡化循环包装该视频并受输入根目录边界约束，不发生尾帧冻结或音轨叠加爆音

### Requirement: Lazy local Remotion runtime sandbox without bloating the plugin package
插件仓库 MUST NOT 捆绑 `node_modules`、画廊预览 MP4 或浏览器二进制文件；Remotion 渲染运行时 MUST 在用户数据目录（`~/.partme/shotcraft-runtime`）按需懒加载，并优先探测复用本机浏览器。

#### Scenario: Pure FFmpeg workflow remains zero-dependency
- **WHEN** 用户仅执行 `probe`、`analyze`、`episode-slice` 或纯 FFmpeg 剪辑计划
- **THEN** CLI 直接运行且不触发 Remotion 沙箱初始化或网络安装

#### Scenario: Bootstrap runtime and reuse local browser
- **WHEN** 首次执行含 `engine: "remotion"` 的计划或 `bootstrap` 命令
- **THEN** 自动检测或初始化 `~/.partme/shotcraft-runtime`，并优先复用本机 Chrome / Edge / `chrome-headless-shell` 路径

### Requirement: Post-delivery Motion Workbench and JianYing v2 handoff
成片交付后 MUST 支持生成 `src/workbench.ts` 清单以在内置 Motion Workbench 中可视化微调，并支持通过 `export-jianying` 命令渲染干净底片后输出 `jianying-job/v2` JSON 交接给 `jianying-draft-plugin`。

#### Scenario: Export JianYing v2 job without Python draft scripts
- **WHEN** 用户对已完成的任务执行 `export-jianying <ledger.json>`
- **THEN** 系统渲染无字幕静音 `plate.mp4` 底片并输出符合 `jianying-job/v2` 契约的切段、字幕与音轨 JSON，不依赖 `pyJianYingDraft`
