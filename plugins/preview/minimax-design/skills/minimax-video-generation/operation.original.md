---
name: minimax-video-generation
description: '需要核查视频任务是否真正生成完毕时使用MiniMax的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“视频请求已经返回任务号，是否能把路径发给同事？” Generate videos with MiniMax H3 via the v2 API: t2v, i2v, first/last-frame FL2VA anchored by white-model previs frames, and reference-image mode. Deterministic client, resumable queries, verified download. Prompts are drafted through the vendored h3-prompt-writing skill. 需要核查视频任务是否真正生成完毕时使用。'
---
> [中文示例 · 视频请求已经返回任务号，是否能把路径发给同事？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露请求头、声纹素材与临时下载链接。每个判断附依据，无法证实的内容标为待核，禁止编造。

# MiniMax Video Generation (H3 v2)

Deterministic client: `scripts/minimax_video.py`. Every paid call needs the
step-0 preflight from `minimax-design-use` to pass first. Model:
`MiniMax-H3`（480P/768P/2K，4~15s）or `MiniMax-H3-Max`（极速，480P/768P，5~15s）.

## Prompt discipline (h3-prompt-writing first)

H3 prompts are not free prose. Draft every prompt through the vendored
`h3-prompt-writing` skill, which fixes the structure per input mode:

- **T2VA** (text only): full audiovisual timeline —
  `integrated_multimodal_description` → `overall_soundscape` →
  `non_diegetic_music` (see `h3-prompt-writing/references/base-en.txt`).
- **I2VA** (first frame): start from the frame, develop forward.
- **FL2VA** (first + last frame): describe the continuous path BETWEEN the two
  frames — this is the white-model previs anchoring mode.
- **Ref2VA** (reference images/video/audio): six-section rewrite format
  (`references/ref-en.txt`).
- Duration 4–15s: the description must match the requested length exactly.
- Keep reference labels (`<Picture 1>` …) consistent; concrete details beat
  words like "cinematic".

## Modes via the client

1. **t2v** — text only (ratio required, not adaptive):

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/minimax_video.py" generate \
  --prompt "<h3-prompt-writing T2VA structure>" --ratio 16:9 \
  --duration 8 --resolution 768P --out generated/shot-01.mp4
```

2. **i2v** — first frame anchors composition:

```bash
python3 "${CLAUDE_PROJECT_DIR}/scripts/minimax_video.py" generate \
  --first-frame renders/shot-01_first.png \
  --prompt "<I2VA structure>" --out generated/shot-01.mp4
```

3. **first/last-frame (FL2VA)** — the white-model previs anchor (preferred for
   storyboarded work): render each shot's first and last frame from the Blender
   white model, then describe the continuous path between them:

```bash
python3 "${CLAUDE_PROJECT_DIR}/scripts/minimax_video.py" generate \
  --first-frame renders/shot-01_first.png --last-frame renders/shot-01_last.png \
  --prompt "<FL2VA structure>" --duration 6 --out generated/shot-01.mp4
```

4. **reference-image** — subject-consistent generation (S2V family; mutually
   exclusive with first/last frames): `--reference-image a.png --reference-image
   b.png`.

Local frames are embedded as data URLs automatically; `mm_file://{file_id}` and
public URLs pass through.

## Parameters

- `--duration 4..15` (H3-Max 5..15), `--resolution 480P|768P|2K`,
  `--ratio` (required for t2v; `adaptive` allowed for i2v/fl2v),
  `--model MiniMax-H3|MiniMax-H3-Max` (default env `MINIMAX_MODEL`).
- `--wait <seconds>` caps polling; a timeout prints the `task_id` — resume with
  `query --task-id <id>` (add `--out` to download on success). Never resubmit.
- `list` / `cancel --task-id` for task management.

## Style-leak discipline (white-model frames)

The white-model frame is gray primitives; i2v may keep that style. Run one A/B
shot before a batch: (a) white-model frame directly + an FL2VA restyle prompt;
(b) restyle the frame through an image model first (keep composition). Fix the
winning path into the episode's convention before spending on all shots.

## Never do

- Never submit paid generation without the preflight and the user's intent.
- Never resubmit a submitted task id; `query` is the only resume path.
- Never treat a polling timeout as failure — it is a resume state.
- Never mix first/last-frame mode with reference-image mode in one request.
- Never invent video facts in the prompt beyond what the frames and the user's
  brief support; h3-prompt-writing's retention rules apply to Ref2VA rewrites.

## 快速开始与能力边界说明

什么时候使用？需要核查视频任务是否真正生成完毕时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “核查视频任务是否真正生成完毕，先只读检查。”
- “请对照两个版本，列出模型、原任务编号和可下载结果的差异。”
- “出现了‘把已入队当作成片’，先给修复建议，保留原件。”

- **擅长**　核对模型、原任务编号和可下载结果，比较版本差异，复查“把已入队当作成片”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对模型、原任务编号和可下载结果，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把已入队当作成片”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先查询终态并复查文件时长与画面。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从模型、原任务编号和可下载结果开始。
3. **容易误判什么？**　把已入队当作成片。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　查询终态并复查文件时长与画面。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
