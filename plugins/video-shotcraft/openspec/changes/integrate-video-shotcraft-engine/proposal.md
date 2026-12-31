## Why

`video-factory-plugin` 目前仅支持基于 FFmpeg 的实拍/口播剪辑合成，缺少产品界面展示、数据可视化、文字动效、转场与镜头节奏包装能力；而上游开源项目 `Vincentwei1021/video-shotcraft`（Apache-2.0）已沉淀 10 大类 124 张镜头配方卡（150 个动效样式）与 Remotion 确定性渲染体系，但作为纯 Skill 使用门槛高——需要每次手写/改写 React TSX 工程，且自身缺少素材生产、剪映跨平台底座与审批恢复台账。

将 `video-factory-plugin` 原地升级并更名为 `video-shotcraft-plugin`（唯一插件 ID：`video-shotcraft`），在保留现有确定性 FFmpeg、审批门禁、断点续跑台账与 14+8 媒体质量/语义门禁的同时，把 124 张配方卡 / 150 个动效样式全部纳入**“先生成完整剪辑脚本，再自动执行渲染”**的声明式流水线，并与生态内 `volcengine-design`、`image-factory`、`minimax-design`、`dreamina-design`、`jianying-draft` 打通，可让用户仅凭自然语言提示词即可完成专业级自动化剪辑与动效成片。

## What Changes

- **插件身份升级与更名**：将 `video-factory-plugin` 升级为 `video-shotcraft-plugin`（ID：`video-shotcraft`），同步更新 4 份宿主清单、DSH 适配器、Commands、Skills 及 `full-aigc-plugins` 市场目录；修复 `hooks/env_check.py` 检查路径错误（`scripts/cli.mjs` → `src/cli.mjs`）。
- **全量 124 卡 / 150 式提示词驱动与前置剪辑脚本门禁**：
  - 引入精简版 `cards/library.json`（覆盖全部 10 类 124 卡 / 150 式）与 `cards list / inspect` CLI。
  - 确立**前置剪辑脚本硬门禁**：任何剪辑/渲染动作（`run`）开始前，必须先根据提示词与素材生成完整的确定性剪辑脚本（`VideoPlan` v1.2.0），包含 `themeTokens`、`beatGrid`、全部片段选卡/参数（`shotcraftClip` / `literalClip` / `anchoredClip`）、转场与音轨表，并通过 `validate-plan` 与 `quote` 校验。
  - 为全部 150 个动效样式提供开箱即用的 JSON Props 注入层（标准化参数化组件 + 统一 `Brand/Look/Media` 注入包装器 + `custom_tsx` 逃生舱），确保**所有 150 种剪辑方式均可直接由提示词生成脚本并自动渲染，无需手写 TSX**。
- **双渲染引擎合一（FFmpeg + Remotion）**：
  - 新增 `src/remotion-renderer.mjs` 与 `src/runtime-sandbox.mjs`（按需懒加载 `~/.partme/shotcraft-runtime` 并优先复用本机 Chrome/Edge，不把 `node_modules` 与大体积预览媒体打入插件仓）。
  - 复用 `ClipCard` 将上游 AI 生成视频（`minimax-design` / `dreamina-design`）或实拍片段无缝嵌入 2.5D 动效卡。
  - 所有 Remotion 片段与 FFmpeg 片段共享内容寻址 `segmentKey` 缓存、`job-ledger` 断点续跑、`evaluate` 14+8 门禁与 `rounds` 停滞检测。
- **可视化工作台与生态导出**：
  - 集成轻量 `workbench/`（交付后自动生成 `src/workbench.ts` 打开浏览器多轨微调）。
  - 新增 `export-jianying` 命令输出标准 `jianying-job/v2` JSON，交接给 `jianying-draft-plugin` 生成可编辑剪映草稿（替代原 Python `pyJianYingDraft` 脚本）。
  - 对接 `volcengine-design` 词级 ASR 时间轴，支持口播关键词自动触发动效字卡与数据卡。

## Capabilities

### New Capabilities
- `prompt-driven-editing-script`: 全量 124 卡 / 150 式动效索引、前置完整剪辑脚本编译与校验门禁、提示词到确定性脚本的无代码参数映射。
- `dual-engine-composition`: FFmpeg 与 Remotion 双渲染引擎统一编排、`ClipCard` 混合素材包装、按需懒加载沙箱、Motion Workbench 与 `jianying-job/v2` 交接。
- `plugin-identity-rename`: `video-factory` 到 `video-shotcraft` 的全链身份同步（清单、Commands、Skills、Hooks 与市场目录）。

### Modified Capabilities
None.

## Impact

- **受影响核心文件**：`src/cli.mjs`、`src/orchestrator.mjs`、`src/plan.mjs`、`src/ffmpeg-compiler.mjs`、`schemas/video_plan.schema.json`、`schemas/edit_decision.schema.json`、`hooks/env_check.py`。
- **新增模块与资产**：`src/cards-registry.mjs`、`src/remotion-renderer.mjs`、`src/runtime-sandbox.mjs`、`src/jianying-handoff.mjs`、`cards/`（124 卡索引与组件适配层）、`workbench/`。
- **包体与依赖边界**：插件仓保持轻量（不入库 `node_modules`、`gallery/media/*.mp4` 与示例大图）；日常 FFmpeg / 拉片 / 口播切片保持零 npm 依赖；仅在使用 Remotion 引擎时按需初始化用户级沙箱。
- **许可证**：在 `THIRD_PARTY_NOTICES.md` 保留 `Vincentwei1021/video-shotcraft`（Apache-2.0）与 `eternityspring/reelbench-skills`（Apache-2.0）署名；在 `README.md` 与 `quote` 输出中显式提示 Remotion 官方商业许可条款。
