# 多宿主验证标签

验证入口为 `https://github.com/partme-ai/full-aigc-plugins.git` 的 `verify-aigc-20261227` 标签。它覆盖 16 个 AIGC 插件。不要将这组索引作为正式发布配置合并。原有正式快照仍在 `plugins/<名称>`，通用验证包位于 `plugins/preview/<名称>`。Codex 0.180.0 通过同仓的 `plugins/codex/<名称>` 加载 1.0.0 兼容副本，两者技能逐文件一致。原正式目录、发行标签、办公市场归属和供应商权限保持不变。

此标签保留原验证分支的安装地址。正式市场使用 `main`，已发布的验收提交由 `market-release.json` 的 `verifiedCommit` 固定。后续预览请另选新的引用名称并同步更新 `scripts/stage_preview.py` 的 `REF`，不要移动归档标签。

## 验证方法

单独设置临时的宿主配置目录，避免覆盖用户已添加的同名市场。Codex 示例使用空的临时目录。

```sh
export CODEX_HOME="$(mktemp -d)"
codex plugin marketplace add https://github.com/partme-ai/full-aigc-plugins.git --ref verify-aigc-20261227 --json
codex plugin add dreamina-design@full-aigc-plugins --json
codex plugin list --json
```

其他宿主应使用同一个仓库、标签和市场名。Kimi 清单为 `kimi-marketplace.json`，Antigravity 清单为 `antigravity/marketplace.json`（含同仓 ZIP 的 SHA-256）。Claude、CodeBuddy、Cursor 使用各自的市场清单。ZCode 使用根清单。仅支持默认分支的客户端须先确认其同步结果和版本。不能用独立插件仓、手动复制或加载本地目录替代安装验收。

在从上述入口同步的验证标签执行 `node scripts/dsh-install.mjs --preview --list` 查看 DSH 预览目录，使用 `--preview --profile <临时配置名> --all --dry-run` 复核同一 Git 提交的子目录。去掉 `--dry-run` 才执行安装。未传 `--preview` 时仍使用正式索引。

## 构建与完整性

`scripts/preview-inputs.json` 固定来源。开发工作区的 `build_preview.py` 结合已同步的即梦、EasyEDA 快照以及剪辑编辑器构建清单，生成本地对照包。`stage_preview.py` 从对照包生成独立目录，排除 13 个已归属办公市场的插件。只在验证标签使用生成的索引。源锁与安装包不同的技能在 `ai.partme/` 记录原锁及变更摘要。EasyEDA 的 V2 示例工程展开目录另以 ZIP 完整保存，避免 Windows 检出路径超限。

按 [Agent Plugins 1.1.0](https://agent-plugins.org/specification) 和 [Agent Skills](https://agentskills.io/specification) 校验。在已含 Python、PyYAML、jsonschema 和 Node.js 的环境，把 [官方 Schema](https://agent-plugins.org/schemas) 的 plugin、mcp 和 hooks 三个 1.1.0 文件置于同一目录，运行 `python3 -B scripts/check_preview.py . --schemas <目录>`。检查不会安装插件或提交生成任务。宿主发现、授权、服务握手和成品验收分别核实。

## 渠道差异

Antigravity 仍使用 1.1.0。为避免 64 字符工具名限制，Blender、即梦设计、剪映时间轴在该宿主上的 MCP 服务名分别为 `b`、`d`、`j`，工具本名不变。超过 24,000 字节的技能按连续章节分段，正文链接的章节仍为必读内容。

验证标签的正式入口副本位于 `channels/production/`，执行 `python3 -B scripts/check_release_channel.py` 可在独立目录重跑正式发布校验。不要在验证标签根目录使用正式市场的 `--write` 生成命令。

Antigravity CLI 可直接批量读取标签中的市场目录。不要省略目录，省略后会发现正式渠道的旧包。

```sh
agy plugin install https://github.com/partme-ai/full-aigc-plugins/tree/verify-aigc-20261227/antigravity/bulk
agy plugin list --json
```

ZCode 对 GitHub 源码归档有 200 MiB 上限，并且最多接受 20,000 个条目。源码归档保留完整标准预览包，省略部分旧渠道副本和测试文件。Codex 请用上面的 Git 市场命令直接同步兼容副本。Antigravity 通过 Git 克隆上面的标签路径，或按清单读取同仓 ZIP。重新生成、检查所有宿主包时请使用完整 Git 克隆。

## DeepSeek Harness 发现页

在临时配置中打开自定义插件索引后，添加 [同仓验证索引](https://raw.githubusercontent.com/partme-ai/full-aigc-plugins/verify-aigc-20261227/dsh/preview.json)。索引固定到已同步的 Git 提交，使用实际的组合包名。正式索引仍位于 `dsh/index.json`。

更新验证包后，先提交并同步插件内容，再从本市场 Git 克隆运行 `python3 -B scripts/check_preview_channels.py --pin HEAD`。检查索引变更后提交。省略 `--pin` 只检查索引和归档，不写文件。归档大小为本地 Git 估算，最终由 ZCode 下载结果确认。

## 使用完整市场的其他宿主

所有验证都使用同一个 Git 市场及验证标签。在新的隔离配置中操作，避免重名市场覆盖。安装后核对实际版本、来源和技能目录。仅查看市场列表不会安装插件。

- Grok Build 使用 `grok plugin marketplace add https://github.com/partme-ai/full-aigc-plugins.git --git-ref verify-aigc-20261227`，再按该市场列出的名称选择插件。确认来源后才允许加载其工具。
- Qoder CLI 的 `plugins marketplace add`、CodeBuddy 和 WorkBuddy 的 `plugin marketplace add` 可接收上面通过 Git 同步的**整个市场根目录**。先核对 `git remote get-url origin` 和 `git rev-parse HEAD`，然后通过 `插件名@full-aigc-plugins` 选取条目。不要使用子目录作为市场。
- Kimi Code 用 `/plugins marketplace https://raw.githubusercontent.com/partme-ai/full-aigc-plugins/verify-aigc-20261227/kimi-marketplace.json` 进入同仓验证目录，逐项核对工作区、来源和加载权限。
- Gemini CLI 按仓库安装扩展。根扩展合并了本市场所列插件的技能和 MCP 配置，使用一个开关控制整套扩展。用 `gemini extensions install https://github.com/partme-ai/full-aigc-plugins.git --ref verify-aigc-20261227` 从 Git 拉取，核对请求的服务与权限，再用 `gemini extensions list` 和 `gemini skills list` 检查。不要给 Git 源码 ZIP 配置该入口。ZIP 已含完整标准包，不再重复展开 Gemini 根扩展。
  - Gemini 每次加载都会验证扩展目录。不要在其中运行会原地创建虚拟环境或改写文件的安装脚本。即梦和 Blender 启动时不写 Python 字节码。
  - 需要本地 Comfy 服务时，先核实 Python 3.10+、网络和依赖安装权限。确认后可在该扩展根目录执行 `python3 -B scripts/gemini_comfy.py --setup`，仅将服务运行时与依赖放入用户数据区（Windows 使用 LOCALAPPDATA，其他系统使用 ~/.local/share，下设 full-aigc-plugins/gemini/comfy-design/插件版本）。默认目标是本机 8188，需要已有 ComfyUI。未配置时只报告缺项。

在尚未生成根扩展的验证暂存目录运行 `python3 -B scripts/gemini_market.py --generate`。命令只读取 `preview-sources.json` 声明的本市场插件，逐个校验插件名、版本和技能目录，将本地服务的工作目录指向对应的标准包。省略 `--generate` 仅比对所有技能内容和服务清单。若需重建，先产生新的暂存目录，不直接改写已安装的扩展。

## 中文使用案例

每个技能的 `examples/decision.md` 用一个具体请求说明可交付内容、判断依据和常见误判。请求与答复按技能名维护在 `scripts/field-cases.tsv`。构建会检查技能与案例的一一对应关系，已有资料冲突时停止。示例中的时间、文件或任务号仅为说明，实际操作要使用用户当前的输入和授权。

## 中文入口与场景核验

预览版第 4 次构建在每个技能的描述前给出中文适用条件。旧描述保留在元数据中，若超过 1024 字符则完整移到正文开头，原元数据另存于技能的 `references/route-source.yaml`。所有原有操作正文保留。选择技能时先按媒介、工程和执行入口区分，再按操作判断。即梦提示词、画布、网页 OpenCLI 与旧版命令不会自动互相重试。剪映原生草稿与独立工作台分开处理。

每项技能的 `examples/decision.md` 给出一组具体问答和错误做法。`examples/brief-card.md`、`missing-input.md`、`triage.md`、`clearance.md` 分别覆盖交付偏好、缺项提示、任务分流和对外使用边界。交付示例采用假设输入，不表示实际项目已执行或获得素材授权。修改中文入口时同时核对 `scripts/route-contexts.tsv` 和 `scripts/field-cases.tsv`。

第 5 次构建更新了内容工厂与 Gemini 汇总入口。内容工厂补充了首页写作与定位的分流、存量文章审计、草稿与发布边界。原文引用的 emails 技能并未包含在该市场，未提供邮件能力时只交付可编辑的序列提纲。内容工厂通用案例中的假设仅用于解释，未经用户同意不得写入任务的 assumptions。

## 第 6 次预览构建

16 个插件及 Gemini 汇总入口的预览版本后缀统一为 `preview.20261227.6`。每个技能增加两个按需读取的入口。`references/diagnosis/decision.md` 区分缺记录、基准冲突及可复核的现象。`references/acceptance/compare.md` 给出单版、两版和用途变化时的交付方式，以及本插件的独立练习。练习中的数据不能当作真实项目结论。

25 个 Blender 技能与 MiniMax 总入口采用中文操作说明。原入口另存于同级 `guide.original.md`，保留原来的链接位置。凭据配置示例改成会话注入。构建时检查来源、对照稿和被翻译区段的摘要，来源变化时需重新核对。MiniMax 的 `check` 不等待标准输入，也不转发登录命令的输出。状态命令成功只说明检查命令返回成功，不能证明付费额度、权限或生成可用。

另有 14 个长流程的中文入口按准备、执行和验收组织。执行前必须读取同级 `workflow.full.md`。它与上一版完整入口的 SHA-256 相同，保留原文、命令、表格、原始触发条件和相对链接。这些技能在 Antigravity 上同样使用完整流程，无须再单独移动其中的章节。

## 单项技能的参考链接

第 7 次预览只调整内容工厂、EasyEDA 及 Gemini 汇总版本。内容策略的无头 CMS 指南分别链接到 Sanity、Contentful 与 Strapi 的官方文档。EasyEDA 的工程、原理图和 PCB 格式说明直接链接随包 Markdown。上游文档和技术说明保留，校验时核对链接数量与本地目标。

EasyEDA 的 `upstream/format` 是带摘要的官方原始快照。应从 `references/bundled-official.md` 打开包内格式导航。导航对有原站路径的七份资料提供离线阅读版，其他章节直接指向原文。第 9 版从同一市场包配套的 easyeda-file-format 快照按路径读取五张原图，对照 skill-snapshot.json 后复制到 API 技能的 references/format/images。阅读版直接按相对路径引用，单项读取无需再找其他技能。

为防止上游忽略规则干扰 pnpm 打包，EasyEDA 三份 .gitignore 原文按同目录 gitignore.upstream.txt 分发。核对原始快照时在临时副本中改回原名，勿直接修改安装目录。

第 9 版还补足 MiniMax 文字简报的快速开始及六题问答、内容工厂五类常用交付要求。Maya 在仅用已有本地视频时允许通过 export 直接生成已复核回执，无须 Maya 运行时。损坏或缺采样表的文件会被拒绝。需要场景或授权链接时仍走原有流程。

### 中文操作说明与业务案例

每个技能都从入口链接到包内的 `references/examples.md`。示例区分能直接答复、需要补充材料和应交给其他能力处理的请求，附具体答复与交付依据。内容来自 `scripts/business-examples.tsv` 和 `scripts/nearby-tasks.tsv`。

58 个技能提供中文操作顺序，另有 45 个技能使用 `scripts/chinese-triggers.tsv` 解释中文触发条件。执行前要读同目录 `operation.original.md` 中的完整原入口，保留原参数、约束和示例。中文说明在 `scripts/operating-notes.tsv`。构建时用 `scripts/business-examples.tsv` 中的 SHA-256 核验全部 242 个原入口。上游变动后应先重新审校操作说明。检查阶段先还原改写前的入口，再逐项核对原有校验记录。内容工厂会区分已有定位、查过但未找到以及无法读取项目三种情况。可运行 `python -B -m unittest discover -s scripts -p test_business_examples.py` 检验示例与篡改检测。

第 12 版为全部 242 个入口保留逐字原稿，并在入口展示一个可以直接回答的具体问题。完整的用户问题、检查过程、示例答复和相邻需求处理方案维护在 `scripts/worked-examples.tsv`。示例用于说明操作与预期输出，不能充当外部服务的执行记录。涉及本地脚本的 20 项另从 `scripts/script-boundaries.tsv` 加载数据流与运行限制，脚本增加、改名或改变外发范围时需一并复核。

### 本地运行与媒体回归

Comfy Design 第 13 版保留 MCP 1.9.4，依赖锁中的 pywin32 312 只在 Windows 安装。在市场安装目录运行 `python3 -B scripts/setup_comfy_mcp.py` 后，用 `python3 -B scripts/comfy_local_setup.py check` 检查虚拟环境和本地服务。运行工作流还需要独立启动 ComfyUI。

Maya 继续使用第 12 版运行代码。`python3 -B -m unittest discover -s scripts -p test_maya_media.py` 默认核对分发包，可将 AIGC_INSTALLED_MAYA 指向宿主已安装目录。测试仅在临时副本补齐上游样本的视频轨和采样表，分别校验 24000 刻度每秒、24 帧每秒及 2 秒时长。缺少任一字段时，即使摘要一致也须拒绝。

### Codex 重装与升级

自 Comfy Design 验证包第 14 版起，首次运行 `python3 -B scripts/setup_comfy_mcp.py` 将依赖安装到用户数据目录。Linux 与 macOS 使用 XDG_DATA_HOME 或 ~/.local/share，Windows 使用 LOCALAPPDATA。环境位于 full-aigc-plugins/comfy-design 下，由锁文件与 Python 平台、ABI 共同标识。重装或兼容升级后，服务从当前插件加载源码，不依赖旧缓存中的可编辑安装。第 13 版及更早版本的缓存内环境需要首次重新配置一次。

运行 `python3 -B scripts/comfy_local_setup.py check` 检查状态。锁文件或解释器不兼容、依赖损坏时，应显式重新执行 setup。安装前后均检查固定依赖，失败时保留原环境。启动与检查不会自动安装。ComfyUI 后端仍需单独运行。

第 15 版的 check 输出区分 ready（校验通过）、missing（当前依赖组合尚未配置）和 invalid（环境已损坏或不完整）。全量复验统一递增预览版本，保证按版本判断更新的宿主会拉取全部 16 个验证包。除 Comfy Design 外，其余插件仅更新验证版清单和分发索引。
