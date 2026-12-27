---
name: blender-to-dreamina
description: 需要准备一组即梦能辨认机位的参考图时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“只有一张主视图，要做即梦绕拍，背面怎么办？” Use an already enabled official Jimeng Blender uploader to render or select a local video and create a Jimeng Web handoff link. 需要准备一组即梦能辨认机位的参考图时使用。
---
> [中文示例 · 只有一张主视图，要做即梦绕拍，背面怎么办？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Official Jimeng Web Handoff

Use this Skill only when the user explicitly asks to upload/open a Blender
preview in Jimeng Web or use the official uploader. It delegates to the user's
installed add-on; this plugin does not bundle, install, enable, or reproduce
the uploader.

## 能力边界说明

### ✅ 能做

- 检查前台 Blender Connector 中是否已启用官方上传插件。
- 调用官方 `render_upload` 完成相机渲染并生成 Web 交接链接。
- 调用官方 `upload_existing` 将已有本地视频交接到即梦网页。
- 查询链接状态，并在用户明确要求时打开当前链接。

### ⚠ 需要用户准备

- Blender 必须处于前台 Connector 模式并由用户主动授权连接。
- 官方 `jimeng_blender_uploader` 必须由用户自行安装并启用。
- 相机、帧范围、输出目录或已有视频路径必须明确。

### ❌ 超出范围

- 不安装、复制、启用或修改官方插件。
- 不持久化本地 Bridge token、`thirdparty_id`、Cookie 或账号凭据。
- 不把网页链接就绪描述为 Seedance 生成完成。
- 不在失败或超时后自动再次渲染或上传。

## Workflow

1. Call `official_uploader.inspect`. If unavailable, stop with official
   installation guidance; do not mutate Blender.
   This command exists only in a foreground Connector session; managed and
   background sessions must report the route as unavailable.
2. For camera intent, collect the approved camera, resolution, frame range,
   output directory under the Connector's approved output root and prompt,
   then call
   `official_uploader.render_and_link` exactly once.
3. For an existing video, require a regular non-symlink file under an approved
   asset root, then call `official_uploader.link_existing` exactly once.
4. Call `official_uploader.status`. Report only the redacted origin and state.
5. Completion is `JimengLinkReady`. This does not mean Seedance Completed.
6. Call `official_uploader.open_link` only when the user explicitly asks to
   open the link; browser opening is a separate gated action.

## Privacy and safety

Treat scene paths, prompts, video paths and account context as private user
data. Keep them out of durable audit text where a hash or status is enough.
Never expose the loopback resource URL or its token. The official add-on owns
the Bridge lifetime and web protocol.

Durable audit output may contain only command, request ID, result status,
official task state, link origin, input SHA-256, and error category. It must
never contain raw prompt, input/output path, redirect URL, loopback token, or
`thirdparty_id`.

## 快速开始与能力边界说明

什么时候使用？需要准备一组即梦能辨认机位的参考图时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “准备一组即梦能辨认机位的参考图，先只读检查。”
- “请对照两个版本，列出视角、主体遮罩和导出尺寸的差异。”
- “出现了‘不同机位的物体比例不一致’，先给修复建议，保留原件。”

- **擅长**　核对视角、主体遮罩和导出尺寸，比较版本差异，复查“不同机位的物体比例不一致”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对视角、主体遮罩和导出尺寸，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“不同机位的物体比例不一致”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先核对相机焦距和场景版本。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从视角、主体遮罩和导出尺寸开始。
3. **容易误判什么？**　不同机位的物体比例不一致。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　核对相机焦距和场景版本。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
