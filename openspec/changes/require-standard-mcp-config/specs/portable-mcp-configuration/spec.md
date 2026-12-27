## ADDED Requirements

### Requirement: MCP plugins provide portable configuration

市场 MUST 对正式插件和可安装 RC 执行标准 MCP 配置校验。宿主 manifest 的非空 `mcpServers` 声明或根 `.mcp.json` 的非空服务集合表明插件使用 MCP，此时 MUST 提供根 `mcp.json`；其中 MUST 覆盖宿主声明的服务名称。不使用 MCP 的插件 MAY 省略 `mcp.json`。

#### Scenario: A plugin declares native MCP without portable configuration
- **WHEN** 插件声明宿主 MCP 服务但缺少根 `mcp.json`
- **THEN** 市场检查失败并指出插件及缺失文件

#### Scenario: A skills-only plugin omits MCP configuration
- **WHEN** 插件没有 MCP 声明且不存在 `mcp.json`
- **THEN** MCP 配置检查通过且不创建空文件

#### Scenario: An empty portable file hides a native service
- **WHEN** 宿主声明服务但标准配置没有包含该服务名称
- **THEN** 市场检查失败并指出缺失的服务

### Requirement: Present portable MCP configurations are validated

已提供的 `mcp.json` MUST 为 JSON 对象，仅包含必需的 `$schema` 和 `mcpServers`；Schema MUST 为 Agent Plugins 1.0.0 或 1.1.0 的规范 MCP 标识，根 `plugin.json` MUST 声明匹配版本。每个服务 MUST 使用标准传输类型及其允许字段。标准包路径 MUST 在真实路径解析后保持包内。市场校验 MUST 汇总错误而不是因单个无效文件崩溃。

#### Scenario: A portable configuration is malformed
- **WHEN** `mcp.json` JSON、字段、Schema 或服务配置无效
- **THEN** 市场检查失败并报告文件或服务错误

#### Scenario: A portable MCP configuration is valid
- **WHEN** 标准配置有效且覆盖所有宿主声明服务
- **THEN** MCP 静态检查通过但不声称握手、授权或业务调用成功

#### Scenario: Versioned MCP extensions
- **WHEN** 根清单与 MCP 配置采用 1.1.0，服务提供带命名空间的对象扩展
- **THEN** 接受合法扩展，拒绝非对象扩展和跨版本混用，既有 1.0.0 包继续按原版本检查

#### Scenario: Additional host declarations
- **WHEN** Claude Code、Antigravity 等宿主通过包内文件或清单声明服务
- **THEN** 检查宿主所需服务在标准配置中均有对应项，拒绝包外引用及无效服务集合

### Requirement: Multiclient marketplace preview
市场 MUST 从固定来源构建单独的多宿主验证版本。构建时保留完整技能正文、引用、执行脚本和原有宿主扩展，生成匹配的 1.1.0 标准文件与各宿主入口。仅支持 1.0.0 的 Codex 兼容副本 MUST 与标准包的技能逐文件一致。若宿主限制主文长度，分段后 MUST 可逐字还原原文，入口必须明确引用移出的段落。候选不得改变已发布版本或覆盖用户配置。安装验收 MUST 从 https://github.com/partme-ai/full-aigc-plugins.git 同步对应版本，禁止将独立仓、临时目录或单独下载作为安装源。

#### Scenario: A client opens the marketplace
- **WHEN** 用户通过 Codex、ZCode、Kimi、Antigravity、Claude 或其他受支持的本机宿主使用市场
- **THEN** 插件身份和技能一致，MCP 使用对应宿主的包根路径，已有专属能力保留，未提供的服务不虚构

#### Scenario: Rich skill is improved
- **WHEN** 插件需要修正元数据、示例或补充异常处理
- **THEN** 旧技能正文和资源保留，示例可按实际输入操作，TRACE 基分和内容复核分别记录

#### Scenario: Source or runtime unavailable
- **WHEN** 输入身份不符、扩展越界、必要执行文件缺失或宿主未发现插件
- **THEN** 阻止将对应版本标为通过，并报告具体插件和原因

#### Scenario: Local preflight works from an interactive terminal
- **WHEN** 宿主保持输入管道打开，运行 MiniMax 的 `check`，或上游工具的登录提示包含私人信息
- **THEN** 预检不得读取终端输入或原样回显上游登录内容。只返回依赖、配置来源及可操作的脱敏提示，保留原有检查与查询接口，不触发生成

#### Scenario: Operators follow credential examples
- **WHEN** 用户参考 Blender 远程传输或 MiniMax 的凭据指导
- **THEN** 使用受控环境注入或隐藏输入，说明生效范围、退出方式和缺项处理，不建议直接在命令行或启动文件写入明文。保留原有接入方式、参数含义和全部业务步骤

#### Scenario: Explain which result can be trusted
- **WHEN** 用户需要排查问题或比较两个版本
- **THEN** 技能应区分缺少记录、基准不同与可核查的实际差异，解释具体业务误判与交付限制。新增资料可从入口到达，保留原有业务流程。译文与原说明有差异时阻止未经复核的重新构建。

#### Scenario: Inspect an existing Maya video without starting a DCC
- **WHEN** 通过市场插件核对已有 MP4，输入未提供帧率、画幅或时长
- **THEN** 对可读媒体按同一视频轨道的采样数和采样时长计算平均帧率，补齐回执。不得把时间刻度当作有效帧率，拒绝截断或无效的采样表。保留显式填写的字段和不上传的本地流程。

#### Scenario: Preserve embedded images during package installation
- **WHEN** 从市场安装包含上游忽略文件的 EasyEDA 资料
- **THEN** 构建时对照原始快照摘要保存忽略文件原文，防止其改变分发结果。API 阅读版直接引用经校验的本技能内图片，无需另装相邻技能。

#### Scenario: Complete a first response with the available evidence
- **WHEN** 只需检查本地视频、整理创作需求或改写已有内容
- **THEN** 无上传的已有视频回执可由公开命令在无 Maya 环境下生成并复核。需求整理不启动生成。内容任务在入口列明首轮交付项及无法核实事实时的处理方式。

#### Scenario: Choose the right skill from a concrete request
- **WHEN** 使用者需要区分相邻功能、根据已有材料判断或拒绝超范围操作
- **THEN** 每项技能提供实际请求、依据、可直接使用的答复及相邻需求的去向。三类边界各列三个具体例子，单项使用不依赖其他技能文件。中文入口保留所有原有业务指导和原参数，检查时可逐字还原。

#### Scenario: Preserve original routing while explaining use in Chinese

- **WHEN** a packaged entry includes an English routing paragraph
- **THEN** explain that decision in Chinese before invocation, retain the complete previous entry and verify its original digest
- **AND** require content tasks to distinguish a readable positioning file, an absent file and an unavailable project without inventing product facts

#### Scenario: Deliver an answer from a concrete brief

- **WHEN** a reader needs the result of a common task or needs to distinguish neighboring tasks
- **THEN** each skill links to a worked example with a specific request, reproducible checks, the exact reply and an alternate route if the intent changes
- **AND** preserve prior examples and original commands, distinguish illustrative outputs from executions, and keep operation and verification headings distinct in Chinese

#### Scenario: Install the local Comfy MCP dependencies

- **WHEN** a user runs the packaged setup on macOS, Linux or Windows
- **THEN** install the pinned Windows API package only on Windows and retain every other dependency pin, including the MCP server protocol dependency

#### Scenario: Verify Maya frame timing independently of clock frequency

- **WHEN** running the upstream probe and playblast regressions against the packaged scripts
- **THEN** use a video handler and a valid sample timing table, distinguish 24 frames per second from 24000 ticks per second and verify the fresh receipt
- **AND** keep rejecting missing video handlers and timing tables even with a matching file digest

#### Scenario: Keep local Comfy dependencies across host reinstalls

- **WHEN** the host replaces its plugin cache or upgrades Comfy Design with the same dependency lock and Python ABI
- **THEN** reuse the verified per-user environment without network access and execute the server from the current plugin directory
- **AND** check, UI and bootstrap agree on readiness, never installing dependencies automatically
- **AND** isolate incompatible locks or ABIs, reject incomplete or damaged environments and publish a replacement only after an explicit successful setup

#### Scenario: Publish the tested packages through the same marketplace

- **WHEN** promoting a verified marketplace revision
- **THEN** expose the stable catalog and keep explicitly installable candidates distinguishable with their original prerelease status
- **AND** exclude development-only entries, preserve upstream snapshots and verify every packaged file against the accepted revision except for distribution versions in host manifests
- **AND** resolve each host entry through the same marketplace repository, with DSH pinned to the published package commit
