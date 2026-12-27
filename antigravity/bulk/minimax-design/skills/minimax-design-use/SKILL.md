---
name: minimax-design-use
description: '需要从一段品牌文案选择合适的视频入口时使用MiniMax的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“只有品牌文案，想先判断做静态图还是广告片。” Route MiniMax design requests: capability preflight first (mmx CLI login or MINIMAX_API_KEY), then H3 video generation (t2v, i2v, first/last-frame FL2VA), vendored h3-prompt-writing for prompt structure, or mmx toolkit for text, image, speech, and search. 需要从一段品牌文案选择合适的视频入口时使用。'
---
> [中文示例 · 只有品牌文案，想先判断做静态图还是广告片。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# MiniMax Design Router

Use this as the entry point. Before any paid generation, run the capability
preflight (step 0) — MiniMax authenticates per region, and a missing credential
must surface as actionable guidance, never as a raw API error.

## Step 0 — capability preflight (always first)

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/minimax_video.py" check
```

Read the output and act on it:

- `MINIMAX_API_KEY: 未设置` → tell the user exactly how to fix it: get a key at
  https://platform.minimax.cn (国内) / https://platform.minimax.io (国际) →
  用户中心 → 接口密钥, then `export MINIMAX_API_KEY=...` (shell config or
  project `.env`). Do not proceed to paid generation without it; do not ask the
  user to paste the key into chat.
- `mmx CLI: 未安装` → the general-purpose path (text/image/speech/vision/search)
  needs the official Token Plan CLI:
  `npm install -g mmx-cli && mmx auth login --api-key sk-xxx` (region
  auto-detected; if 401, `mmx config set --key region --value cn|global`).
  The v2 API path in `minimax-video-generation` works with just
  `MINIMAX_API_KEY` and no mmx login.
- Gateways: 国内 `https://api.minimax.cn`（默认，`MINIMAX_API_HOST` 可覆盖；
  旧账号 `api.minimaxi.com`）/ 国际 `https://api.minimax.io`. The key and the
  host must be from the same region or you get `Invalid API key`.

## Routing

- **H3 video generation** (t2v, i2v, first/last-frame FL2VA, reference-image) →
  `minimax-video-generation`. Prompt structure comes from the vendored
  `h3-prompt-writing` (T2VA/I2VA/FL2VA/L2VA/Ref2VA rewrite format) — always
  draft H3 prompts through it.
- **General generation via Token Plan CLI** (text chat, image generate, speech
  synthesize, vision describe, search) → vendored `minimax-multimodal-toolkit`.
- **Music / song generation** → `minimax-music-gen`; playlists →
  `minimax-music-playlist`. (mmx CLI itself has no music command; music goes
  through the API skills.)

## Credential setup (cross-platform)

`MINIMAX_API_KEY` resolution order: process env → project `.env` → plugin `.env` →
`~/.minimax-design/credentials.json`. Persist it on any OS with
`python3 scripts/minimax_video.py auth --api-key sk-...` (chmod 600); clear with
`auth --clear`. Windows session: PowerShell `$env:MINIMAX_API_KEY="sk-..."`;
persistent: `setx MINIMAX_API_KEY "sk-..."`. macOS/Linux persistent: append
`export MINIMAX_API_KEY=sk-...` to `~/.zshrc` / `~/.bashrc`.

## Never do

- Never run paid generation without the step-0 preflight passing.
- Never echo the API key value back into the conversation; show only the masked
  tail.
- Never mix gateways: 国内 (.cn / .minimaxi.com) and 国际 (.io) accounts are
  separate key spaces.
- Never resubmit a submitted v2 task id; `query` is the only resume path.

## 快速开始与能力边界说明

什么时候使用？需要从一段品牌文案选择合适的视频入口时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “从一段品牌文案选择合适的视频入口，先只读检查。”
- “请对照两个版本，列出受众、画幅和素材完整性的差异。”
- “出现了‘只有文案却要求沿用参考图’，先给修复建议，保留原件。”

- **擅长**　核对受众、画幅和素材完整性，比较版本差异，复查“只有文案却要求沿用参考图”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对受众、画幅和素材完整性，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“只有文案却要求沿用参考图”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先列缺图项和可行的文字方案。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从受众、画幅和素材完整性开始。
3. **容易误判什么？**　只有文案却要求沿用参考图。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　先列缺图项和可行的文字方案。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
