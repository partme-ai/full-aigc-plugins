---
name: jianyingcraft-shot-timeline
description: 把创意写成「短剧式分镜时间轴」：每镜一行，同时列出素材/滤镜/特效/文本/贴纸/音频/转场/字幕八类资源，再落成 jianying-cli 的 plan/v1 或面板 action。当用户要"更详细的分镜表/时间轴剧本/每个镜头用哪些素材和特效"时使用。
license: Apache-2.0
---

# 分镜时间轴（jianyingcraft-shot-timeline）

## 0. 为什么需要它

只写「时间 + 画面 + 字幕」会漏掉一半资源：滤镜、特效、贴纸、音效、花字动画都不会出现在表里，
最后成片与剧本对不上。本技能要求**每个镜头一行、八类资源同表**，先像短剧剧本一样写清楚，
再映射到 `jianying-cli-plan/v1`（或面板 action），保证「剧本 = 时间轴 = 草稿」。

## 1. 必填表头（一镜一行）

| # | 时间码 | 帧 | 镜头/画面 | 素材 | 滤镜（强度） | 特效 | 文本/花字（含动画） | 贴纸 | 音频 | 出转场 | 字幕 |
|---|---|---|---|---|---|---|---|---|---|---|---|

规则：

1. **时间码 + 帧** 都要写：`00:00:00` / `00:00:00` 起算的帧号范围（30fps 时 1 秒 = 30 帧）。
2. **素材** 写具体文件名（同一张图切两次时用独立文件，如 `cut-01`/`cut-02`，避免剪映合并素材）。
3. **滤镜** 必须带强度（0–100）与资源编号；**特效** 带编号；**转场** 带时长（≤1s）。
4. **文本/花字** 写内容 + 字体 + 入场/出场动画；**字幕** 写文案，并且与 SRT 完全一致。
5. **贴纸** 没有官方目录时也要写设计意图，并在执行状态表标 `planned`，**不得**在正文里假装已落盘。
6. 每镜后面补 2–4 句**导演笔记**：节拍、表演、声音、为什么用这个转场。

## 2. 资源编号从哪里来

- 转场 / 滤镜 / 特效 / 字体 / 文本动画：`catalogs/*.json`（插件仓）或 `jianying media catalog <kind>`；
- 只选本机已下载、`vip=false` 的条目；VIP 需 `allow_vip: true` 且用户已开通；
- 不要凭记忆写 19 位编号，查目录后复制。

## 3. 映射到 plan/v1

| 表列 | plan 字段 |
|---|---|
| 素材 | `tracks[video].segments[].source` |
| 滤镜 | `segments[].filters[{name,intensity}]` |
| 特效 | `segments[].effects[{name,params}]` |
| 出转场 | `segments[].transition_out{name,duration_us}` |
| 文本/花字 | `tracks[text].segments[]`（`text,font,size,x,y,color,animation_in/out`） |
| 贴纸 | `tracks[sticker].segments[]`（`sticker_id,resource_id`；无目录时不要写） |
| 音频 | `tracks[audio].segments[]`（BGM/音效分轨，`volume`,`fade`） |
| 字幕 | `--srt` 文件 + 字幕轨 |

## 4. 执行状态表（必须附）

| 类别 | 状态（executed/planned） | 落盘位置 |
|---|---|---|

只把真的写进草稿的标 `executed`；没目录/没权限的标 `planned` 并写原因。

## 5. 验证

```powershell
jianying project build plan.json --out draft --srt subs.srt --json
jianying project verify draft --json       # issues 必须为空
```

预览 `render proxy` 是近似（不渲染转场/特效/滤镜，图片轨可能只取首帧），不得拿预览当权威画面。
## 6. 参考示例

`examples/youth-timeline/`：12 镜、八类资源同表，附 script.md、	imeline.json、plan.json、subs.srt 与生成器。

## 快速开始与能力边界说明

什么时候使用？需要复核镜头表如何落到主轨时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “复核镜头表如何落到主轨，先只读检查。”
- “请对照两个版本，列出镜号、素材区间与时间线起点的差异。”
- “出现了‘混淆源时间码和序列时间码’，先给修复建议，保留原件。”

- **擅长**　核对镜号、素材区间与时间线起点，比较版本差异，复查“混淆源时间码和序列时间码”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。删除凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对镜号、素材区间与时间线起点，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“混淆源时间码和序列时间码”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先分别列出两套时间基。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从镜号、素材区间与时间线起点开始。
3. **容易误判什么？**　混淆源时间码和序列时间码。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　分别列出两套时间基。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
