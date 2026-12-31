## 1. M1：身份更名与全量 124 卡底座

- [x] 1.1 修复 `hooks/env_check.py` 路径检查（`src/cli.mjs`），并将插件仓各宿主清单、DSH 适配器、`bin/` 入口及 `THIRD_PARTY_NOTICES.md` 统一更新为 `video-shotcraft`（含单元测试更新）。
- [x] 1.2 从 `video-shotcraft` 移植精简版全量索引 `cards/library.json`（覆盖 10 类 124 卡 / 150 式，不含大体积预览 MP4 与示例大图），实现 `src/cards-registry.mjs` 与 `cards list` / `cards inspect` CLI 子命令及测试。
- [x] 1.3 移植 `assets/lib/`（含 `PageCam`、`ClipCard`、`DigitRoll`、`FlashCut`、`Caption` 等）与 `demos/_fixtures/` 基础件，构建标准化参数组件与统一 `ShotcraftAdapter` 注入包装层，覆盖全部 150 个样式的 JSON Props 驱动能力。
- [x] 1.4 在 `quote` 输出与 `README.md` 中接入 Remotion 商业许可提示与上游 Apache-2.0 署名校验。

## 2. M2：前置剪辑脚本门禁与双引擎渲染内核

- [x] 2.1 扩展 `schemas/video_plan.schema.json` 与 `schemas/edit_decision.schema.json` 至 v1.2.0（支持 `themeTokens`、`beatGrid`、`shotcraftClip` 与 `custom_tsx` 逃生舱），保持 v1.0/v1.1 向后兼容并补充 Schema 回归测试。
- [x] 2.2 在 `src/plan.mjs` 与 `src/cli.mjs` 实现 `compile-script` 与前置脚本校验门禁：`validate-plan` 校验全部 `card`/`style` 注册存在性、Props 合法性、`audioRole` 主配乐唯一性及时间轴一致性，未通过脚本校验禁止进入 `quote`/`run`；`run --stage final` 强制前置 `rough` 短样确认。
- [x] 2.3 实现 `src/runtime-sandbox.mjs`（管理 `~/.partme/shotcraft-runtime` 懒加载与本机 Chrome/Edge 自动探测，`bootstrap` 命令）及纯 FFmpeg 零依赖隔离测试。
- [x] 2.4 实现 `src/remotion-renderer.mjs`，支持单镜 `shotcraftClip` 与 `ClipCard` 混合视频渲染并产出带 `sha256` 的标准 `MediaArtifactReceipt`。
- [x] 2.5 更新 `src/orchestrator.mjs` 与 `src/ffmpeg-compiler.mjs`：按 `clip.engine` 路由 FFmpeg / Remotion 渲染器，统一计算包含 `card`/`style`/`propsHash` 的内容寻址 `segmentKey`，跑通混合时间轴合成、断点续跑与 `evaluate` 门禁测试。

## 3. M3：工作台、剪映交接与生态技能升级

- [x] 3.1 集成轻量 `workbench/` 并实现 `src/workbench-manifest.mjs`：每次 `run` 成片后自动生成同源 `src/workbench.ts` 清单并支持 `workbench` 命令一键拉起浏览器微调。
- [x] 3.2 实现 `src/jianying-handoff.mjs` 与 `export-jianying` 命令：渲染 `plate: true` 无字幕静音底片并输出符合 `jianying-draft-plugin` 的 `jianying-job/v2` JSON（含契约校验测试）。
- [x] 3.3 集成 `src/sfx-adapter.mjs`（Freesound 免 Key 检索与许可登记）与 `volcengine-design` 词级 ASR 到 `anchoredClip` 动效触发的映射。
- [x] 3.4 更新 `commands/` 与 `skills/`（`video-shotcraft-use/plan/run/judge/recover/harness`、保留 `video-shots`、`video-sync`、`video-episode-slicing`），明确「所有剪辑先出剪辑脚本、再执行渲染」及通道选择规范，通过无死链审计。

## 4. M4：市场同步与多宿主发布验证

- [x] 4.1 在 `full-aigc-plugins/catalog.json` 将 `video-factory` 条目更名为 `video-shotcraft` 并对齐版本，运行 `sync-marketplaces.mjs --write`、`validate-dsh-index.mjs` 与聚合包校验，完成双仓发版就绪检查。
