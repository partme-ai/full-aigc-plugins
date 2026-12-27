---
name: jianyingcraft-text-to-video
description: 文案转竖屏成片：合成配音、按句分镜、画面按句对齐、配字幕、导出 1080x1920。当用户说"图文成片""文案转视频""口播视频""一键成片"时使用。 例如需要将文稿拆成待配图的镜头清单时，核对文案分句、目标时长和缺失素材，排查“把文字提纲当作实际成片”。
license: Apache-2.0
---
> [中文示例 · 这段文稿只有三个卖点，没有现成视频。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

# 图文成片（JianyingCraft）

输入一段文案（≤ 2000 字），输出一条竖屏成片。关键约束：**分镜时长由配音真实时长决定**，
不是估算值。

## 0. 命令核对

```
command_list {"filter": "tts"}
command_list {"filter": "timeline"}
command_list {"filter": "export"}
```

必须包含：`file.newProject`、`file.import`、`tts.voices`、`tts.create`、`tts.render`、
`timeline.place`、`captions.import`、`file.exportMedia`、`sequence.inspect`。
缺任何一个：停止并报告，不用相近命令替代。

## 1. 建工程与素材

```
file.newProject
file.import {"paths": ["media/bg-01.mp4", "media/bg-02.mp4"]}
```

序列设为竖屏 1080×1920 / 30fps（用 `command_list {"filter":"sequence"}` 找到序列设置命令；
找不到就停下报告，**不导出横屏冒充竖屏**）。

## 2. 配音（先做，它是时长的唯一依据）

```
tts.voices                       # 选音色，返回可用列表
tts.create {"text": "<第 1 段文案>", "voice": "<id>"}
tts.render {"path": "audio/seg-01.wav"}   # 参数以 command_list 文档为准
```

逐段生成，记录每段真实时长（`tts.inspect` 或音频文件元数据）。**不要按字数估时长。**

## 3. 分镜与放置

按"每段配音 → 一个画面"循环：

```
playhead.set {"seconds": <该段起点>}
timeline.place {"item": <素材 id>, "track": "V1", "audioTrack": "A1", "seconds": <该段起点>}
```

- 画面时长 = 该段配音时长；不足时用 `clip.frameHold` 冻结或换更长的素材。
- 素材不够就循环使用，但相邻两段不要用同一素材（观感割裂）。
- 配音片段放在 A1，与画面同起点。

## 4. 字幕

把每段文案转成 SRT（复用第 2 段的起止时间），然后 `captions.import {"path": "subs/ttv.srt"}`。
不要对配音再做一次识别。

## 5. 自检（必须逐条断言）

```
sequence.inspect
```

- 视频轨片段数 == 分镜数；音频轨片段数 == 分镜数；
- 总时长与配音总时长误差 ≤ 1 帧；
- 字幕条数 == 分镜数；
- 序列宽高 == 1080×1920。

## 6. 导出

```
file.exportMedia {"path": "renders/ttv-<yyyymmdd-HHmm>.mp4", "wait": true}
```

导出结果 `offlineMedia` 必须为空；非空则先修素材，**不交付占位帧**。

## 失败处理

| 现象 | 动作 |
|---|---|
| `tts.voices` 为空 | 报告"未启用语音合成"，可降级为无声成片并在结果首行写明 |
| 单段配音 < 1s 或 > 60s | 拆分/合并该段文案后重试，最多 2 次 |
| `timeline.place` 报轨道不存在 | 先 `sequence.inspect` 看真实轨道名，不要猜 V1/A1 |
| 导出 `offlineMedia` 非空 | 停止并列出缺失文件，不重试掩盖 |

## 禁止

- 不把长文案塞进一个片段。
- 不用 `render_frame` 截图代替成片。
- 不在产物里留占位文案（"示例文本"/"TODO"）。

## 快速开始与能力边界说明

什么时候使用？需要将文稿拆成待配图的镜头清单时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “将文稿拆成待配图的镜头清单，先只读检查。”
- “请对照两个版本，列出文案分句、目标时长和缺失素材的差异。”
- “出现了‘把文字提纲当作实际成片’，先给修复建议，保留原件。”

- **擅长**　核对文案分句、目标时长和缺失素材，比较版本差异，复查“把文字提纲当作实际成片”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对文案分句、目标时长和缺失素材，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把文字提纲当作实际成片”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先逐镜标明素材和生成状态。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从文案分句、目标时长和缺失素材开始。
3. **容易误判什么？**　把文字提纲当作实际成片。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　逐镜标明素材和生成状态。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
