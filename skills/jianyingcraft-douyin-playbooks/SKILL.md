---
name: jianyingcraft-douyin-playbooks
description: 需要检查抖音口播模板里的互动遮挡时使用剪辑工作台的此项技能。面向独立剪辑工作台，原生草稿应走剪映草稿流程。具体核对场景为“抖音竖屏口播，右侧互动图标挡住产品要点。” 抖音/剪映场景化剪辑配方库与批量复制机制。用搜索技能收集平台上的剪辑步骤，沉淀为可执行的 playbook（卡点/口播/美食/旅行/剧情/教程/测评/萌宠/毕业/健身），再用 batch 清单一次生成多条草稿。当用户要"做一批同类型短视频/批量复制爆款结构/整理剪辑案例库"时使用。
license: Apache-2.0
---
> [中文示例 · 抖音竖屏口播，右侧互动图标挡住产品要点。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 同一条带货剪法换商品，哪些内容不能照搬？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　检查抖音口播片的独立时间线时，先核对剪辑工程标识与目标轨道。在飞书表格中只填脱敏后的复核结论。
> **问**　做 12 秒收纳盒开箱，只有开箱、装入、关盖三段素材。　**示例答复**　前 2 秒展示关盖效果，接着 3 秒开箱，5 秒装入，末 2 秒回看闭合。文案只写实拍物品。
> [查看检查过程](references/examples.md#完整示范)　若平台改成长教程，重新安排步骤时长。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露编辑会话、私有素材地址与出镜人信息。每个判断附依据，无法证实的内容标为待核，禁止编造。

# 抖音场景剪辑配方与批量复制（jianyingcraft-douyin-playbooks）

## 0. 两条工作流

```mermaid
flowchart LR
  A[搜索平台案例] --> B[抽取镜头结构/资源/检查点]
  B --> C[写入 playbooks.json]
  C --> D[按 briefs.json 填素材与文案]
  D --> E[batch-build.mjs 逐条 build+verify]
  E --> F[每条草稿 + SRT + 汇总 JSON]
```

## 1. 用搜索技能收集案例

每个场景至少找 **2 个来源**，只抽取可复现的步骤，不抄文案/不搬素材：

| 场景 | 搜索词示例 | 参考来源 |
|---|---|---|
| 卡点变装 | `抖音 卡点视频 剪辑 教程 步骤` | [zol 卡点步骤](https://xiazai.zol.com.cn/jiqiao/115706.html)、[php.cn 卡点节奏](https://www.php.cn/faq/1861506.html) |
| 口播知识 | `抖音 口播视频 剪辑 流程 字幕` | [剪映短视频全流程](https://book.qq.com/book-read/54060985/5)、[综艺感剪辑](https://www.tenlong.com.tw/products/9787122510839) |
| 美食探店 | `抖音 美食视频 剪辑 特写 节奏` | [php.cn 美食探店](https://www.php.cn/faq/1610918.html)、[火星时代 美食拍摄剪辑](https://www.hxsd.com/information/10083/) |
| 旅行 vlog | `抖音 旅行vlog 剪辑 结构 转场` | [周末短途可复制流程](https://www.toutiao.com/article/7617348948629438985/)、[剪映旅行Vlog](https://www.php.cn/faq/1689862.html) |

抽取模板：

```json
{"id":"scenario-id","duration_s":[15,30],"beats":[{"at":0.0,"purpose":"钩子"}],
 "shot_s":[1,2.5],"transition":["叠化"],"filter":["清晰明亮"],"effect":["光晕"],
 "text":"标题规则","subtitle":"字幕规则","audio":"BGM/拟音","check":"验收点"}
```

## 2. 已沉淀的配方

`playbooks.json`（本技能目录）包含 10 个场景：卡点变装、口播知识、美食探店、旅行 vlog、剧情反转、教程三步、产品测评、萌宠日常、毕业纪念、健身打卡。每条都有 **节拍位置 / 镜头时长 / 转场 / 滤镜 / 特效 / 文本 / 字幕 / 音频 / 检查点**。

## 3. 批量复制机制

`tools/batch-build.mjs` 读取批量清单，逐条生成 `plan.json` + `subs.srt`，调用
`jianying project build` 与 `project verify`，输出 `summary.json`：

```jsonc
// batch.json
{"schema":"jianyingcraft-batch/v1","playbook":"image-card",
 "canvas":{"width":1080,"height":1920,"fps":30},
 "defaults":{"bgm":"E:/.../bgm.wav","filter":"清晰明亮","effect":"光晕","transition":"叠化"},
 "briefs":[
   {"id":"case-01","title":"18岁的夏天","lines":["青春是什么","是操场上追风的少年"],
    "images":["E:/.../cut-01.jpg","E:/.../cut-03.jpg"],"duration_s":10},
   {"id":"case-02","title":"少年不散场","lines":["是窗外偷走的晚霞"],"images":["E:/.../cut-05.jpg"],"duration_s":5}
 ]}
```

```powershell
$env:JIANYING_CLI = "C:\Users\hnxyh\.cache\full-aigc\editors\jianyingcraft\1.6.31-win32-x64\jianying.exe"
node tools/batch-build.mjs batch.json --out E:\work\batch-demo
```

规则：

1. 每条 brief 的素材数量 × 单镜时长 = 视频时长；`duration_s` 与素材数不整除时按均分取整到帧；
2. 同一条素材不要重复用于同一 brief 的相邻镜头（避免“一眼假”）；复用时像示例那样做独立 cut 文件；
3. 字幕来自 `lines`，标题来自 `title`；滤镜/特效/转场来自 playbook 或 defaults；
4. **每条都必须 `project verify` 且 issues 为空**，否则整批标记失败，不静默跳过；
5. 贴纸/官方资源没有目录时不要写入，标 `planned`。

## 4. 质量门禁

- 每批至少抽 1 条做抽帧检查（画面、字幕安全区）；
- 声音：BGM 不盖人声，转场处 whoosh 不刺耳；
- 版权：素材/音乐/BGM 必须自有或已授权，平台案例只做结构参考；
- 批量 ≠ 复制粘贴：同一 playbook 的文案、镜头顺序、滤镜至少有一处变化，避免同质化。

## 5. 参考

本技能的 playbook 参数是**工程经验 + 平台公开教程的抽象**，不是抖音官方规则；平台算法/时长/审核规则会变，发布前按最新规则复核。
## 6. 模板批量（同风格、多故事）

批量复制不是复制文件，而是**同一模板 + N 个故事**：

- `templates/youth-memory.json`：风格（画幅、节奏、滤镜/特效/转场池、文字样式、音频）；
- `stories.json`：每个故事只给 `title / lines / images / variation_seed`；
- `tools/template-batch.mjs template.json stories.json --out <dir>`：逐条生成、build、verify；
- 同一模板下滤镜/特效/转场按 seed 轮换，保证「风格一致、细节不同」；
- 需要逐镜差异时，故事改用 `shots[]`（每镜可覆盖 filter/effect/transition/text/sticker_png），规则见 docs/template-batch.md。

- 模板可配 `audio.bgm_pool` 与 `sfx`（按转场自动放音效）；
- A/B：`tools/variant-batch.mjs a.json,b.json,c.json stories.json --out out`；
- 评分：summary 里每条草稿带 `score/checks`（时长、转场密度、字幕安全、风格覆盖、音频）；
- 自动调优：`tools/auto-tune.mjs a.json,b.json stories.json --threshold 95`，低分自动换模板/seed 重跑；
- 详见 `docs/template-batch.md` 与 `examples/template-batch/`。

## 快速开始与能力边界说明

什么时候使用？需要检查抖音口播模板里的互动遮挡时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查抖音口播模板里的互动遮挡，先只读检查。”
- “请对照两个版本，列出平台控件区、字幕位置和标题的差异。”
- “出现了‘把桌面预览当作手机显示’，先给修复建议，保留原件。”

- **擅长**　核对平台控件区、字幕位置和标题，比较版本差异，复查“把桌面预览当作手机显示”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对平台控件区、字幕位置和标题，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“把桌面预览当作手机显示”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先按目标画幅检查控件遮挡。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从平台控件区、字幕位置和标题开始。
3. **容易误判什么？**　把桌面预览当作手机显示。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　按目标画幅检查控件遮挡。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
