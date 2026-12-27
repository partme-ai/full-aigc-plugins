---
name: video-episode-slicing
description: '需要复核剧集切片是否在对白中间断开时使用视频工厂的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“访谈想拆成两集，候选切点落在一句话中间。” Talking-head slicing scenario: word-level ASR timeline → deterministic cut points (sentence punctuation + silence gaps) → rough-cut MP4 + aligned SRT + cutlist JSON for manual fine-tune in any editor. Use when the user wants to cut a long 口播/voiceover recording down, or mentions 切片/粗剪/口播精剪.'
---
> [中文示例 · 访谈想拆成两集，候选切点落在一句话中间。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露受访人联系方式、录制地点与未播画面。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Episode Slicing — 口播切片精剪

The scenario chains two plugins: **volcengine-design** (perception: word-level
timeline) and **video-factory** (assembly: deterministic slicing + rough cut).
The deliverable is a rough cut a human fine-tunes — not a finished video.

## Chain

1. **Timeline** (volcengine-design): `scripts/volcengine_asr.py submit → wait`
   on the source audio/video; export words as JSONL
   (`{"start","end","word","utterance_end"}` in milliseconds, one per line).
2. **Slice** (video-factory): `node src/cli.mjs episode-slice <words.jsonl>
   --out-dir <out>` — cut points = sentence-final punctuation + silence gaps
   (>400ms, tunable); short segments merge forward. Outputs `cutlist.json`
   (microsecond keep ranges + text) and `subtitles.srt` aligned to the rough cut.
3. **Rough cut**: `node src/cli.mjs episode-roughcut <out/cutlist.json>
   --output rough-cut.mp4` (ffmpeg concat; copy first, re-encode fallback).
4. **Hand off**: rough-cut.mp4 + subtitles.srt + cutlist.json. In 剪映: import
   the MP4, add the SRT (or use 识别字幕), consult cutlist for what was removed.

## Cost & credentials

- ASR runs on the user's Volcengine credentials (≈0.8 元/小时档) via the
  volcengine-design plugin; without credentials step 1 fails fast with setup
  guidance. Steps 2-3 are local and free.

## Honest boundary

剪映 6.0+ encrypts draft files — this scenario does NOT write native drafts.
The rough-cut MP4 + SRT + cutlist combo imports into any editor. Do not
reverse-engineer the encrypted draft format.

## 快速开始与能力边界说明

什么时候使用？需要复核剧集切片是否在对白中间断开时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核剧集切片是否在对白中间断开，先只读检查。”
- “请对照两个版本，列出台词结束点与候选切点的差异。”
- “出现了‘固定时长切断完整语句’，先给修复建议，保留原件。”

- **擅长**　核对台词结束点与候选切点，比较版本差异，复查“固定时长切断完整语句”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对台词结束点与候选切点，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“固定时长切断完整语句”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比较邻近停顿并保留前后文。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从台词结束点与候选切点开始。
3. **容易误判什么？**　固定时长切断完整语句。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比较邻近停顿并保留前后文。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
