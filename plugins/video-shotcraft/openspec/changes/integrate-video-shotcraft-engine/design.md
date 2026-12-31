## Context

`video-factory-plugin`（v0.5.3）已具备完备的本地确定性剪辑内核：`VideoPlan` / `EditDecision` 封闭 Schema、`quote → approval` 哈希绑定、`job-ledger` 原子台账与断点续跑、`ffmpeg-compiler` 内容寻址片段缓存、`evaluate` 14 项硬门禁 + 8 项 Advisory 门禁（含 VLM 语义打分）以及口播 ASR 切片（`episode-slice` / `episode-roughcut`）。

`Vincentwei1021/video-shotcraft` 提供了 10 大类 124 张配方卡（150 个样式）及 Remotion 4.0 组件库（含 `PageCam`、`ClipCard` 等）、`promo-energy-arc` 全片能量骨架与 `workbench` 可视化多轨微调台。本设计在保留 `video-factory` 全部工程底座的前提下，将其原地升级为 `video-shotcraft-plugin`，解决“所有 150 种剪辑方式必须仅靠提示词即可自动编排并先产出完整剪辑脚本”的核心诉求。

## Goals / Non-Goals

**Goals:**
- 实现**前置剪辑脚本硬门禁**：任何渲染开始前，必须先产出并校验通过一份完整覆盖全片的 `VideoPlan` v1.2.0 剪辑脚本。
- 实现**100% 覆盖 124 卡 / 150 式**：每一张卡、每一种样式均可通过 `shotcraftClip` JSON 声明直接渲染，无需 Agent 每次手写完整 Remotion 工程。
- 实现**双引擎统一内容寻址**：FFmpeg 片段与 Remotion 片段在同一条 `EditDecision` 时间轴上混排、缓存、恢复与质检。
- 实现**生态闭环**：直接消费 `volcengine-design` ASR、`minimax-design` / `dreamina-design` / `image-factory` 素材，并导出 `jianying-job/v2` 交接给 `jianying-draft-plugin`。

**Non-Goals:**
- 不在插件仓内捆绑 `node_modules`、画廊预览 MP4 或 Remotion 无头浏览器二进制文件。
- 不内置远端视频/图像生成 API Key（生成素材继续由上游生态插件完成，本插件只消费 `--input-root` 内的已落盘带哈希素材）。
- 不引入 `omniailab-ai-director` 中带有禁止二次分发声明的文件。

## Decisions

### 1. 如何确保全部 124 卡 / 150 式仅靠提示词就能完成？——三层统一适配架构

如果只参数化其中 15–40 张卡，其余卡片仍需要手写 TSX，就无法满足“所有剪辑方式依据提示词就能完成”的要求。因此采用**三层全覆盖适配**：
- **Tier A（标准参数化组件）**：核心高频卡直接导出 `*_DEFAULTS` + `props` + `zod` schema（文案、字号、配色、媒体路径、数据条目），节奏/缓动命门锁死在组件内。
- **Tier B（统一主题/素材注入包装器 `ShotcraftAdapter`）**：对其余尚未逐项拆解的 Demo 组件，通过统一的上下文注入层在编译/渲染期覆盖 `Brand`（品牌名/Logo/Slogan）、`Look`（8 套暗/亮色板或自定义 `themeTokens`）、`textures`（本地截图路径）与 `ClipCard`（本地视频路径），使其**全部 150 个样式在第一天即可直接通过 `card` + `style` + `props` JSON 驱动渲染**。
- **Tier C（`custom_tsx` 逃生舱）**：允许特殊定制镜头指定局部 TSX 组件路径。

### 2. 前置剪辑脚本（Editing Script）工作流契约

所有自动化剪辑严格遵守四步串行门禁，**未产出并校验脚本前禁止触发任何渲染**：
1. **素材与意图解析（只读）**：`probe` + 读取用户输入/本地素材/ASR `words.jsonl`，通过 `cards list` / `cards inspect` 与 `promo-energy-arc` 骨架选定分镜结构与卡片组合。
2. **脚本编译与校验（`compile-script` / `validate-plan`）**：生成完整 `VideoPlan` v1.2.0 JSON（含 `themeTokens`、`beatGrid`、`assets`、`editDecision.clips[]`、`output.audioTracks`），校验所有 `card`/`style` 存在于 `cards/library.json`、校验 `props` 类型与必填素材、校验时间轴连续性。
3. **报价与审批（`quote` → `approval`）**：输出分阶段估算与 Remotion 许可提示，绑定 `planHash` + `editHash`。
4. **双引擎执行与质检（`run` → `evaluate` → `accept`）**：逐段渲染（命中 `segmentKey` 则复用）→ FFmpeg 统一混音合成 → 14+8 门禁校验 → 弹出 Workbench 或导出 `jianying-job/v2`。

### 3. `VideoPlan` v1.2.0 增量扩展方案

保持对既有 `1.0.0` / `1.1.0` 计划的 100% 向后兼容：
- `editDecision.clips[]` 新增 `shotcraftClip` 变体（通过 `engine: "remotion"` 区分，既有未标 `engine` 的 `literalClip` / `anchoredClip` 默认走 `ffmpeg`）。
- `shotcraftClip` 支持与 `anchoredClip` 相同的 `anchor: { at: "moment:<id> | speech:start | tick:<n>", offsetTicks }` 机制，从而直接绑定 `volcengine-design` 的词级语音事件。
- `segmentKey` 计算包含 `{ rendererVersion, id, engine, card, style, propsHash, themeTokensHash, assetHashes, durationTicks, profile }`，确保任何文案/配色改动只重渲受影响镜头。

### 4. 按需懒加载运行时沙箱（`~/.partme/shotcraft-runtime`）

- 插件代码仓不放 `node_modules`，保持纯轻量分发。
- `src/runtime-sandbox.mjs` 在检测到 `engine: "remotion"` 或 `workbench` 命令时，检查 `~/.partme/shotcraft-runtime` 版本锁；首次使用时执行 `bootstrap` 安装锁定的 `remotion@4.0.484` 等依赖，并自动探测本机 Chrome / Edge / `chrome-headless-shell` 路径，通过 `REMOTION_BROWSER_EXECUTABLE` 注入，避免国内网络下载卡死。

### 5. 剪映导出改为 `jianying-job/v2` 生态交接

放弃原 `video-shotcraft` 的 `pyJianYingDraft` Python 脚本，由 `src/jianying-handoff.mjs` 渲染无字幕静音 `plate.mp4` 并直接输出符合 `jianying-draft-plugin` 契约的 `jianying-job/v2` JSON（分镜切段、原生字幕轨、SFX/BGM 音轨），复用 Rust 单栈的校验与跨平台写入能力。

## Risks / Trade-offs

- **Remotion 首次初始化耗时与网络**：首次使用 Remotion 引擎需联网 `npm install`（约 1 分钟）。缓解：纯 FFmpeg 流程完全不触发安装；沙箱自动复用本机已安装浏览器，不重复下载 Chromium。
- **插件 ID 更名的存量迁移**：市场 `catalog.json` 从 `video-factory` 改为 `video-shotcraft` 后，旧客户端需重新安装新 ID。缓解：在 `README.md` 与 `CHANGELOG.md` 明确迁移指引，且保留内部 CLI 对历史 `video-plan` v1.0/v1.1 的完全兼容。
- **Remotion 商业许可**：Remotion 对 4 人及以上公司商业使用要求付费许可。缓解：在 `README.md`、`quote` 输出及技能规范中显式提醒，不隐瞒许可边界。
