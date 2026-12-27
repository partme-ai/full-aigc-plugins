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
