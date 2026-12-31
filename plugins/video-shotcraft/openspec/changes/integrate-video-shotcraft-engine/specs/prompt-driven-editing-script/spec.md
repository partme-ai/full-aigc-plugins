## Purpose

建立「先生成完整剪辑脚本、再自动执行渲染」的提示词驱动动效装配契约，确保 `video-shotcraft` 全部 124 张镜头配方卡（150 个动效样式）均可通过自然语言提示词编译为确定的 `VideoPlan` JSON 并无代码报错地完成渲染。

## ADDED Requirements

### Requirement: Full shot recipe catalog coverage for all 124 cards and 150 styles
插件 MUST 维护覆盖全部 10 个分类、124 张配方卡及 150 个动效样式的结构化索引（`cards/library.json`），并提供本地只读查询命令（`cards list` 与 `cards inspect`）。

#### Scenario: Query catalog by category or energy
- **WHEN** Agent 或用户执行 `cards list`（可选 `--category` 或 `--energy` 过滤）
- **THEN** 返回匹配的卡片 ID、样式列表、适用场景、默认帧数、能量等级与所需素材类型

#### Scenario: Inspect card parameters and invariants
- **WHEN** Agent 或用户执行 `cards inspect <card-id>`
- **THEN** 返回该卡的可配置 `props` Schema、默认值以及不可降档的节奏/视觉命门说明

### Requirement: Pre-execution editing script gate before any rendering
所有自动化剪辑任务在触发任何渲染动作（`run`）之前，MUST 先依据提示词与输入素材生成一份完整、确定性的剪辑脚本（`VideoPlan` v1.2.0），包含全片 `themeTokens`、资产清单、分镜序列（`clips[]`）、转场与音轨配置，并通过 `validate-plan` 与 `quote` 校验。

#### Scenario: Reject rendering without a validated editing script
- **WHEN** 试图执行 `run` 但 `VideoPlan` 缺失、包含未在 `cards/library.json` 注册的 `card`/`style`、或未通过 `validate-plan`
- **THEN** 命令 MUST 拒绝启动任何 FFmpeg 或 Remotion 渲染，并返回明确的结构化校验错误

#### Scenario: Compile prompt-selected shots into a deterministic script
- **WHEN** 调用 `compile-script`（或由 `video-shotcraft-plan` 技能产出 `VideoPlan` JSON）并运行 `validate-plan`
- **THEN** 输出包含规范化 `planHash` 的完整剪辑脚本，且同一脚本重复执行 `validate-plan` 得到完全一致的哈希

### Requirement: Zero-TSX prompt execution for all 150 styles
全部 150 个动效样式 MUST 支持通过 `shotcraftClip` JSON 配置（`card`、`style`、`props`、`themeTokens`）直接驱动渲染，Agent 无需为每个项目手写或复制修改 TSX 源码。

#### Scenario: Render parameterized or adapted style purely from JSON props
- **WHEN** `shotcraftClip` 指定 150 个样式中的任意一个并传入 `props`（文案、配色、本地截图或视频资产 ID）
- **THEN** 渲染适配器将 `props` 与 `themeTokens` 注入对应组件（缺省字段回退到安全默认值），并成功渲染出确定性 MP4 片段

#### Scenario: Preserve motion invariants while allowing context customization
- **WHEN** 剪辑脚本修改了文案、字号、配色或素材路径
- **THEN** 卡片内部的缓动曲线、错峰延迟与核心 hold 帧数等节奏命门保持不变，不被外部参数破坏

### Requirement: Audio role and music uniqueness validation in editing script
剪辑脚本中的音轨与带音频视频素材 MUST 声明 `audioRole`（`music`、`effect`、`brand`、`voice`、`source`）或在 `output.audioTracks` 中显式标记 `role`；`validate-plan` MUST 阻止全片出现多条主配乐（`music`）或未静音源视频配乐与主配乐直接叠加冲突。

#### Scenario: Reject duplicate music tracks in editing script
- **WHEN** `VideoPlan` 的 `output.audioTracks` 中存在多于 1 条 `role: "music"` 的主配乐
- **THEN** `validate-plan` MUST 拒绝该脚本并指出音轨冲突
